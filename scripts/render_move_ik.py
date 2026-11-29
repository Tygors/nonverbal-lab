"""Render single-hand self-touch movements with Blender IK.

Usage:
  blender -b -P scripts/render_move_ik.py -- --glb assets/avaturn.glb --tag avaturn --slug self_touch_nose
  blender -b -P scripts/render_move_ik.py -- --glb assets/avaturn.glb --tag avaturn --slug all
"""

import bpy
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
FORCE = "--force" in ARGV
if not SRC or not TAG:
    raise SystemExit("usage: -- --glb <path> --tag <avaturn|avatarsdk> [--slug <slug|all>] [--force]")
if not os.path.isabs(SRC):
    SRC = os.path.join(ROOT, SRC)
OUT = os.path.join(ROOT, "media/_raw_move", TAG)
N = 24
RIG = MD.MODEL_RIGS[TAG]
if not RIG.get("arm"):
    raise SystemExit(f"{TAG} has no body rig")

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=SRC)
for o in bpy.data.objects:
    o.animation_data_clear()
    if o.type == "MESH" and o.data.shape_keys:
        o.data.shape_keys.animation_data_clear()

meshes = [o for o in bpy.data.objects if o.type == "MESH"]
arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
head_mesh = bpy.data.objects.get("Head_Mesh") or bpy.data.objects.get("AvatarHead")
body_mesh = bpy.data.objects.get("Body_Mesh") or bpy.data.objects.get("AvatarBody")
scene = bpy.context.scene
AX = {"x": Vector((1, 0, 0)), "y": Vector((0, 1, 0)), "z": Vector((0, 0, 1))}


def wq(axis, deg):
    return Quaternion(AX[axis], math.radians(deg))


def smooth(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def ramp(t):
    if t < 0.15:
        return 0.0
    if t < 0.4:
        return smooth((t - 0.15) / 0.25)
    if t < 0.7:
        return 1.0
    if t < 0.95:
        return 1.0 - smooth((t - 0.7) / 0.25)
    return 0.0


def world_pos(name):
    pb = arm.pose.bones[name]
    return arm.matrix_world @ pb.matrix @ Vector((0, 0, 0))


def reset():
    for pb in arm.pose.bones:
        pb.rotation_mode = "QUATERNION"
        pb.rotation_quaternion = Quaternion((1, 0, 0, 0))
        pb.location = (0, 0, 0)
        pb.scale = (1, 1, 1)
    for m in meshes:
        ks = m.data.shape_keys
        if ks:
            for kb in ks.key_blocks:
                if kb.name != "Basis":
                    kb.value = 0.0
    bpy.context.view_layer.update()


def rotate_world_bone(name, axis, deg):
    pb = arm.pose.bones[name]
    bpy.context.view_layer.update()
    M = pb.matrix.to_quaternion()
    pb.rotation_quaternion = M.inverted() @ wq(axis, deg) @ M
    bpy.context.view_layer.update()


def rotate_local_bone(name, axis, deg):
    pb = arm.pose.bones[name]
    pb.rotation_mode = "QUATERNION"
    pb.rotation_quaternion = Quaternion(AX[axis], math.radians(deg))
    bpy.context.view_layer.update()


# head landmarks
pts = [head_mesh.matrix_world @ Vector(c) for c in head_mesh.bound_box]
xs = [p.x for p in pts]; ys = [p.y for p in pts]; zs = [p.z for p in pts]
cx = (min(xs) + max(xs)) / 2
min_y = min(ys)
eye = arm.pose.bones.get("LeftEye")
eye_z = (arm.matrix_world @ eye.matrix @ Vector((0, 0, 0))).z if eye else (min(zs) + max(zs)) / 2
LANDMARKS = {
    "nose": Vector((cx, min_y - 0.015, eye_z - 0.055)),
    "mouth": Vector((cx, min_y - 0.015, eye_z - 0.115)),
    "chin": Vector((cx, min_y - 0.015, eye_z - 0.175)),
}

# camera / lights (bust, 3/4)
hcz = (min(zs) + max(zs)) / 2
target = Vector((cx, min_y + 0.05, hcz - 0.12))
cam_data = bpy.data.cameras.new("Cam"); cam_data.lens = 70
cam = bpy.data.objects.new("Cam", cam_data); scene.collection.objects.link(cam); scene.camera = cam
cam.location = (cx - 0.55, min_y - 1.65, hcz - 0.08)
d = target - cam.location
cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()

scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x = 600; scene.render.resolution_y = 733; scene.render.fps = 24
scene.view_settings.view_transform = "AgX"; scene.view_settings.look = "AgX - Medium High Contrast"
world = bpy.data.worlds.new("W"); scene.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.010, 0.011, 0.013, 1)


def area(name, loc, energy, size, color):
    ld = bpy.data.lights.new(name, "AREA"); ld.shape = "DISK"; ld.energy = energy; ld.size = size; ld.color = color
    ob = bpy.data.objects.new(name, ld); ob.location = loc; scene.collection.objects.link(ob)
    dd = target - Vector(loc); ob.rotation_euler = dd.to_track_quat("-Z", "Y").to_euler()


S = 0.8
area("Key", (cx - 1.0 * S, min_y - 1.1 * S, hcz + 0.9 * S), 50 * S * S, 1.0 * S, (1.0, 0.96, 0.92))
area("Fill", (cx + 1.2 * S, min_y - 0.8 * S, hcz + 0.1 * S), 12 * S * S, 1.5 * S, (0.9, 0.95, 1.0))
area("Rim", (cx + 0.7 * S, min_y + 0.8 * S, hcz + 0.7 * S), 35 * S * S, 0.8 * S, (1.0, 1.0, 1.0))

selected = [m for m in MD.MOVES if m.get("ik") and WANT in ("all", m["slug"]) and m["support"].get(TAG)]
for move in selected:
    d = os.path.join(OUT, move["group"], move["slug"])
    os.makedirs(d, exist_ok=True)
    done = all(os.path.exists(os.path.join(d, f"f_{f:04d}.png")) for f in range(1, N + 1))
    if done and not FORCE:
        print("SKIP", TAG, move["slug"], flush=True)
        continue
    ik = move["ik"]
    side = ik.get("hand", "right").capitalize()
    landmark = LANDMARKS[ik["target"]]
    face_target = landmark + Vector((-0.07, -0.020, -0.085))

    reset()
    other = "Left" if side == "Right" else "Right"
    rotate_world_bone(other + "Arm", "y", 62 if other == "Left" else -62)
    rotate_world_bone(side + "Arm", "y", 62 if side == "Left" else -62)
    bpy.context.view_layer.update()
    rest_hand = world_pos(side + "Hand")

    tgt = bpy.data.objects.new("IK_target", None); tgt.empty_display_size = 0.03
    tgt.location = rest_hand; scene.collection.objects.link(tgt)
    pole = bpy.data.objects.new("IK_pole", None); pole.empty_display_size = 0.03
    shoulder = world_pos(side + "Arm")
    sign = RIG["side_sign"][ik.get("hand", "right")]
    pole.location = shoulder + Vector((sign * 0.10, -0.40, -0.45))
    scene.collection.objects.link(pole)
    fore = arm.pose.bones[side + "ForeArm"]
    c = fore.constraints.new("IK")
    c.target = tgt
    c.pole_target = pole
    c.pole_angle = math.radians(ik.get("poleAngle", 180))
    c.chain_count = 2
    bpy.context.view_layer.update()

    rots = [tuple(x) for x in ik.get("handRot", [])]
    for f in range(1, N + 1):
        t = (f - 1) / (N - 1)
        reset()
        rotate_world_bone(other + "Arm", "y", 62 if other == "Left" else -62)
        k = ramp(t)
        tgt.location = rest_hand.lerp(face_target, k)
        bpy.context.view_layer.update()
        for ax, deg in rots:
            rotate_local_bone(side + "Hand", ax, deg * k)
        curls = ik.get("curl", {})
        if curls:
            sgn = RIG["side_sign"][ik.get("hand", "right")]
            for pb in arm.pose.bones:
                if not pb.name.startswith(side + "Hand"):
                    continue
                amt = None
                for key, val in curls.items():
                    if key.capitalize() in pb.name:
                        amt = val
                        break
                if amt:
                    rotate_local_bone(pb.name, "x", -sgn * 60.0 * amt * k)
        scene.render.filepath = os.path.join(d, f"f_{f:04d}.png")
        bpy.ops.render.render(write_still=True)
    # report contact at hold
    hand = world_pos(side + "Hand")
    print("SEQ", TAG, move["slug"], "target", tuple(round(v, 3) for v in face_target),
          "hand", tuple(round(v, 3) for v in hand), "dist", round((hand - face_target).length, 3), flush=True)
    arm.pose.bones[side + "ForeArm"].constraints.remove(c)
    bpy.data.objects.remove(tgt, do_unlink=True)
    bpy.data.objects.remove(pole, do_unlink=True)
print("DONE")
