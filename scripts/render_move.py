"""Render micro-movement clips with Blender.

Usage:
  blender -b -P scripts/render_move.py -- --glb assets/avaturn.glb --tag avaturn --slug head_nod
  blender -b -P scripts/render_move.py -- --glb assets/facecap.glb --tag facecap --slug all
  blender -b -P scripts/render_move.py -- --glb assets/avaturn.glb --tag avaturn --slug head_nod --combo facs_AU6+12
"""

import bpy
import json
import math
import os
import sys

from mathutils import Vector, Quaternion

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import movements_data as MD

ARGV = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def arg(name, default=None):
    if name in ARGV:
        i = ARGV.index(name)
        if i + 1 < len(ARGV):
            return ARGV[i + 1]
    return default


SRC = arg("--glb")
TAG = arg("--tag")
WANT = arg("--slug", "all")
COMBO = arg("--combo")
FORCE = "--force" in ARGV
if not SRC or not TAG:
    raise SystemExit("usage: -- --glb <path> --tag <facecap|avaturn|avatarsdk> [--slug <slug|all>] [--combo <combo_slug>] [--force]")
if not os.path.isabs(SRC):
    SRC = os.path.join(ROOT, SRC)
RIG = MD.MODEL_RIGS[TAG]
OUT = os.path.join(ROOT, "media/_raw_combo" if COMBO else "media/_raw_move", TAG)
N = 24
AU = None
INTENSITY = 0.70
if COMBO:
    if WANT == "all":
        raise SystemExit("--combo needs a single --slug")
    rows = json.load(open(os.path.join(ROOT, "data/combos.json")))["combos"]
    row = next((c for c in rows if c["slug"] == COMBO), None)
    if not row or not row.get("rendered") or not row.get("auKeys"):
        raise SystemExit(f"unknown or non-renderable combo: {COMBO}")
    AU = row["auKeys"]

AX = {"x": Vector((1, 0, 0)), "y": Vector((0, 1, 0)), "z": Vector((0, 0, 1))}


def wq(axis, deg):
    if abs(deg) < 1e-6:
        return Quaternion((1, 0, 0, 0))
    return Quaternion(AX[axis], math.radians(deg))


def wcompose(*qs):
    q = Quaternion((1, 0, 0, 0))
    for x in qs:
        q = q @ x
    return q


# ---------- scene ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=SRC)
for o in bpy.data.objects:
    o.animation_data_clear()
    if o.type == "MESH" and o.data.shape_keys:
        o.data.shape_keys.animation_data_clear()

meshes = [o for o in bpy.data.objects if o.type == "MESH"]

if TAG == "facecap":
    png = bpy.data.images.load(os.path.join(ROOT, "assets/facecap_basecolor.png"))
    png.colorspace_settings.name = "sRGB"
    for mat in bpy.data.materials:
        if not mat.use_nodes:
            continue
        for n in mat.node_tree.nodes:
            if n.type == "TEX_IMAGE":
                n.image = png
        bsdf = next((n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
        if bsdf:
            bsdf.inputs["Roughness"].default_value = 0.60
            bsdf.inputs["Metallic"].default_value = 0.0

head_mesh = bpy.data.objects.get("Mesh_2") or bpy.data.objects.get("Head_Mesh") or bpy.data.objects.get("AvatarHead")
if head_mesh is None:
    head_mesh = max([o for o in meshes if len(o.data.vertices) > 0], key=lambda o: len(o.data.vertices))
body_mesh = bpy.data.objects.get("Body_Mesh") or bpy.data.objects.get("AvatarBody")

# rig handles
armature = next((o for o in bpy.data.objects if o.type == "ARMATURE"), None)
pose_bones = set()
obj_rest = {}
head_obj = None
eye_objs = []
if RIG.get("head") and TAG == "facecap":
    head_obj = bpy.data.objects[RIG["head"]]
    eye_objs = [bpy.data.objects[n] for n in RIG["eyes"] if n in bpy.data.objects]
    for o in [head_obj] + eye_objs:
        o.rotation_mode = "QUATERNION"
        obj_rest[o.name] = o.rotation_quaternion.copy()
elif armature:
    for n in [RIG.get("head"), RIG.get("neck")] + RIG.get("eyes", []):
        if n and n in armature.pose.bones:
            pose_bones.add(armature.pose.bones[n])
    if RIG.get("arm"):
        for side in ("Left", "Right"):
            for base in ("Arm", "ForeArm", "Hand"):
                pb = armature.pose.bones.get(side + base)
                if pb:
                    pose_bones.add(pb)
        for pb in armature.pose.bones:
            if any(k in pb.name for k in ("Index", "Middle", "Ring", "Pinky", "Thumb")):
                pose_bones.add(pb)

def reset_pose():
    for pb in armature.pose.bones if armature else []:
        pb.rotation_mode = "QUATERNION"
        pb.rotation_quaternion = Quaternion((1, 0, 0, 0))
        pb.location = (0, 0, 0)
        pb.scale = (1, 1, 1)
    for o in [head_obj] + eye_objs if head_obj else []:
        o.rotation_quaternion = obj_rest[o.name]
    for m in meshes:
        ks = m.data.shape_keys
        if ks:
            for kb in ks.key_blocks:
                if kb.name != "Basis":
                    kb.value = 0.0
    bpy.context.view_layer.update()


def apply_bone_world(pb, q_world):
    if q_world == Quaternion((1, 0, 0, 0)):
        return
    bpy.context.view_layer.update()
    M = pb.matrix.to_quaternion()
    pb.rotation_quaternion = M.inverted() @ q_world @ M
    bpy.context.view_layer.update()


def apply_object_world(obj, q_world):
    if q_world == Quaternion((1, 0, 0, 0)):
        return
    bpy.context.view_layer.update()
    M = obj.matrix_world.to_quaternion()
    obj.rotation_quaternion = obj_rest[obj.name] @ (M.inverted() @ q_world @ M)
    bpy.context.view_layer.update()


def apply_head(pitch, yaw, roll, share):
    """Positive pitch = look down; positive yaw = look to +X (character's left)."""
    if head_obj:
        apply_object_world(head_obj, wcompose(wq("z", yaw), wq("x", pitch), wq("y", roll)))
        return
    neck = RIG.get("neck")
    for name, scale in ((neck, share), (RIG["head"], 1.0 - share)):
        if not name:
            continue
        pb = armature.pose.bones.get(name)
        if not pb:
            continue
        apply_bone_world(pb, wcompose(wq("z", yaw * scale), wq("x", pitch * scale), wq("y", roll * scale)))


def set_morph(name, val):
    val = max(0.0, min(1.0, val))
    for m in meshes:
        ks = m.data.shape_keys
        if ks and name in ks.key_blocks:
            ks.key_blocks[name].value = val


def morph_key(k):
    if TAG == "facecap":
        return k
    if k.endswith("_L"):
        return k[:-2] + "Left"
    if k.endswith("_R"):
        return k[:-2] + "Right"
    return k


def au_factor(f):
    if f <= 4:
        return 0.0
    if f <= 10:
        t = (f - 4) / 6.0
        return t * t * (3 - 2 * t)
    if f <= 18:
        return 1.0
    if f <= 22:
        t = (f - 18) / 4.0
        return 1 - t * t * (3 - 2 * t)
    return 0.0


def apply_gaze(yaw, pitch):
    if TAG != "facecap":
        # Avatar eye bones pivot above/behind the eyeball; use look morphs instead.
        down = max(pitch, 0) / 20.0
        up = max(-pitch, 0) / 20.0
        out = max(yaw, 0) / 22.0
        inw = max(-yaw, 0) / 22.0
        for side in ("Left", "Right"):
            inward = inw if side == "Left" else out
            outward = out if side == "Left" else inw
            set_morph("eyeLookDown" + side, down)
            set_morph("eyeLookUp" + side, up)
            set_morph("eyeLookIn" + side, inward)
            set_morph("eyeLookOut" + side, outward)
        return
    q = wcompose(wq("z", yaw), wq("x", pitch))
    for name in RIG.get("eyes", []):
        apply_object_world(bpy.data.objects[name], q)


def apply_blink(val):
    if val <= 0:
        return
    for key in RIG.get("blink", []):
        for m in meshes:
            ks = m.data.shape_keys
            if ks and key in ks.key_blocks:
                ks.key_blocks[key].value = val


def apply_local(pb, axis, deg):
    v = {"x": Vector((1, 0, 0)), "y": Vector((0, 1, 0)), "z": Vector((0, 0, 1))}[axis]
    pb.rotation_mode = "QUATERNION"
    pb.rotation_quaternion = Quaternion(v, math.radians(deg))
    bpy.context.view_layer.update()


def apply_arm(side, lower, raise_, abduct, twist, elbow, wrist, finger, thumb, index):
    if not armature or not RIG.get("arm"):
        return
    sign = RIG["side_sign"][side]
    S = side.capitalize()
    up = armature.pose.bones.get(S + "Arm")
    fore = armature.pose.bones.get(S + "ForeArm")
    hand = armature.pose.bones.get(S + "Hand")
    if not up:
        return
    bpy.context.view_layer.update()
    M = up.matrix.to_quaternion()
    q = wcompose(wq("x", -raise_), wq("y", sign * (lower - abduct)))
    local = M.inverted() @ q @ M
    if abs(twist) > 1e-6:
        local = local @ Quaternion(Vector((0, 1, 0)), math.radians(twist))
    up.rotation_quaternion = local
    bpy.context.view_layer.update()
    if fore:
        # elbow hinge = forearm local Z; the natural flexion sign mirrors per side
        apply_local(fore, "z", sign * elbow)
    if hand and abs(wrist) > 1e-6:
        # hand local Y is the forearm axis: use it as a wrist/roll twist
        apply_local(hand, "y", -sign * wrist)
    if finger or thumb or index:
        for pb in armature.pose.bones:
            if not pb.name.startswith(S + "Hand"):
                continue
            if "Thumb" in pb.name:
                amt = thumb
            elif "Index" in pb.name:
                amt = max(finger, index)
            else:
                amt = finger
            if amt <= 0:
                continue
            apply_local(pb, "x", -sign * 60.0 * amt)


def apply_frame(move, t):
    reset_pose()
    ch = move["spec"]["channels"]
    base = move["spec"].get("base", {})
    headPitch = MD.sample(ch.get("headPitch", 0), t)
    headYaw = MD.sample(ch.get("headYaw", 0), t)
    headRoll = MD.sample(ch.get("headRoll", 0), t)
    share = float(ch.get("neckShare", 0.0))
    apply_head(headPitch, headYaw, headRoll, share)
    apply_gaze(MD.sample(ch.get("gazeYaw", 0), t), MD.sample(ch.get("gazePitch", 0), t))
    apply_blink(MD.sample(ch.get("blink", 0), t))
    side = base.get("side")
    if side:
        lower = float(base.get("armLower", 0))
        apply_arm(
            side, lower,
            MD.sample(ch.get("armRaise", 0), t),
            MD.sample(ch.get("armAbduct", 0), t),
            MD.sample(ch.get("armTwist", 0), t),
            MD.sample(ch.get("elbowBend", 0), t),
            MD.sample(ch.get("wristRoll", 0), t),
            MD.sample(ch.get("fingerCurl", 0), t),
            MD.sample(ch.get("thumbCurl", 0), t),
            MD.sample(ch.get("indexCurl", 0), t),
        )
        # keep the idle arm out of T-pose
        other = "left" if side == "right" else "right"
        ssign = RIG["side_sign"][other]
        pb = armature.pose.bones.get(other.capitalize() + "Arm")
        if pb:
            bpy.context.view_layer.update()
            M = pb.matrix.to_quaternion()
            q = wq("y", ssign * lower)
            pb.rotation_quaternion = M.inverted() @ q @ M
            bpy.context.view_layer.update()


# ---------- camera + lights ----------
def bounds_world(obj, percentile=False):
    pts = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    xs = sorted(p.x for p in pts)
    ys = sorted(p.y for p in pts)
    zs = sorted(p.z for p in pts)

    def q(a, f):
        return a[min(len(a) - 1, max(0, int(f * (len(a) - 1))))]

    return xs, ys, zs, q


xs, ys, zs, _ = bounds_world(head_mesh)
hcx, hcy, hcz = (xs[0] + xs[-1]) / 2, (ys[0] + ys[-1]) / 2, (zs[0] + zs[-1]) / 2
H = zs[-1] - zs[0]

bxs, bys, bzs, _ = bounds_world(body_mesh) if body_mesh else (xs, ys, zs, _)
body_cx = (bxs[0] + bxs[-1]) / 2
body_min_y = bys[0]

scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x = 600
scene.render.resolution_y = 733
scene.render.fps = 24
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
world = bpy.data.worlds.new("W")
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.010, 0.011, 0.013, 1)
cam_data = bpy.data.cameras.new("Cam")
cam_data.lens = 85
cam = bpy.data.objects.new("Cam", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam


def make_area(name):
    ld = bpy.data.lights.new(name, "AREA")
    ld.shape = "DISK"
    ob = bpy.data.objects.new(name, ld)
    scene.collection.objects.link(ob)
    return ob


lights = [make_area("Key"), make_area("Fill"), make_area("Rim")]


def place_view(framing):
    if framing in ("waist", "bust"):
        bcx = body_cx
        aim_y = (bys[0] + bys[-1]) / 2
        side = -1.0
        if framing == "bust":
            target = hcz - 0.25
            cam_loc = (bcx + side * 1.55, body_min_y - 1.55, target)
            S = 0.75
        else:
            target = hcz - 0.05
            cam_loc = (bcx + side * 2.25, body_min_y - 2.2, target)
            S = 1.0
        cam.location = cam_loc
        cam_y = cam_loc[1]
        d = Vector((bcx, aim_y, target)) - Vector(cam_loc)
        cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    else:
        bcx = hcx
        target = hcz
        cam_y = ys[0] - H * 1.9
        aim_y = hcy
        S = H
        cam.location = (bcx, cam_y, target)
        cam.rotation_euler = (math.pi / 2, 0, 0)
    specs = [
        ((bcx - 1.2 * S, cam_y + 0.6 * S, target + 1.0 * S), 50 * S * S, 1.2 * S, (1.0, 0.96, 0.92)),
        ((bcx + 1.4 * S, cam_y + 1.0 * S, target + 0.1 * S), 12 * S * S, 1.8 * S, (0.9, 0.95, 1.0)),
        ((bcx + 0.8 * S, cam_y + 2.2 * S, target + 0.8 * S), 35 * S * S, 0.9 * S, (1.0, 1.0, 1.0)),
    ]
    for ob, (loc, energy, size, color) in zip(lights, specs):
        ob.location = loc
        ob.data.energy = energy
        ob.data.size = size
        ob.data.color = color
        d = Vector((bcx, aim_y, target)) - Vector(loc)
        ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


scene.render.image_settings.file_format = "PNG"

# ---------- render loop ----------
selected = [m for m in MD.MOVES if WANT in ("all", m["slug"]) and m["support"].get(TAG)]
for move in selected:
    if COMBO:
        d = os.path.join(OUT, move["slug"], COMBO)
    else:
        d = os.path.join(OUT, move["group"], move["slug"])
    os.makedirs(d, exist_ok=True)
    done = all(os.path.exists(os.path.join(d, f"f_{f:04d}.png")) for f in range(1, N + 1))
    if done and not FORCE:
        print("SKIP", TAG, move["slug"], flush=True)
        continue
    place_view(move.get("framing", "close"))
    for f in range(1, N + 1):
        t = (f - 1) / (N - 1)
        apply_frame(move, t)
        if AU:
            k = au_factor(f) * INTENSITY
            for key, val in AU.items():
                set_morph(morph_key(key), val * k)
        scene.render.filepath = os.path.join(d, f"f_{f:04d}.png")
        bpy.ops.render.render(write_still=True)
    print("SEQ", TAG, move["group"], move["slug"], COMBO or "", flush=True)
print("DONE")
