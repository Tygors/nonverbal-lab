"""Retarget Mixamo FBX clips onto an avatar GLB and render a fixed excerpt.

Raw Mixamo FBX files are not redistributed. Download your own from Mixamo (or
the sample repos listed in local/experiments/mixamo/SOURCES.md) and keep them
in the gitignored ``local/experiments/mixamo/`` folder.

Usage:
  blender -b -P scripts/render_mixamo.py -- --glb assets/avaturn.glb --tag avaturn --slug thinking
  blender -b -P scripts/render_mixamo.py -- --glb assets/avatarsdk.glb --tag avatarsdk --slug all

Output: media/_raw_mixamo/<tag>/<slug>/f_0001.png ... (90 frames at 30 fps).
"""

import os
import sys

import bpy
from mathutils import Quaternion, Vector

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mixamo_data as MX

ARGV = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def opt(name, default=None):
    if name in ARGV:
        return ARGV[ARGV.index(name) + 1]
    return default


GLB = os.path.join(ROOT, opt("--glb", "assets/avaturn.glb"))
TAG = opt("--tag", "avaturn")
SLUG = opt("--slug", "all")
FRAMES = int(opt("--frames", MX.FRAMES))
FBX_DIR = os.path.join(ROOT, "local/experiments/mixamo")
OUT_ROOT = os.path.join(ROOT, "media/_raw_mixamo", TAG)


def selected_moves():
    if SLUG == "all":
        return MX.MOVES
    matches = [m for m in MX.MOVES if m["slug"] == SLUG]
    if not matches:
        raise SystemExit(f"unknown slug: {SLUG}")
    return matches


def import_avatar():
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=GLB)
    arms = [o for o in bpy.data.objects if o.type == "ARMATURE" and o not in before]
    if not arms:
        raise SystemExit("no armature in avatar GLB")
    meshes = [o for o in bpy.data.objects if o.type == "MESH" and o not in before]
    return arms[0], meshes


def import_anim(fbx):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=fbx)
    new = [o for o in bpy.data.objects if o not in before]
    arms = [o for o in new if o.type == "ARMATURE"]
    if not arms:
        raise SystemExit(f"no armature in {fbx}")
    for o in new:
        if o.type == "MESH":
            o.hide_render = True
    return arms[0]


def an_name(an_arm, name):
    for cand in ("mixamorig:" + name, "mixamorig" + name, name):
        if cand in an_arm.pose.bones:
            return cand
    return None


def setup_camera_lights(av_arm):
    body = bpy.data.objects.get("Body_Mesh") or bpy.data.objects.get("AvatarBody")
    if body is None:
        body = av_arm
    pts = [body.matrix_world @ Vector(c) for c in body.bound_box]
    xs = [p.x for p in pts]
    ys = [p.y for p in pts]
    cx = (min(xs) + max(xs)) / 2
    min_y = min(ys)
    target = Vector((cx, min_y + 0.02, 1.12))

    cam_data = bpy.data.cameras.new("Cam")
    cam_data.lens = 70
    cam = bpy.data.objects.new("Cam", cam_data)
    bpy.context.scene.collection.objects.link(cam)
    bpy.context.scene.camera = cam
    cam.location = (cx - 0.9, min_y - 3.2, 1.15)
    d = target - cam.location
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()

    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = 600
    scene.render.resolution_y = 734
    scene.render.fps = MX.FPS
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"

    world = bpy.data.worlds.new("W")
    scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.010, 0.011, 0.013, 1)

    def area(name, loc, energy, size, color):
        ld = bpy.data.lights.new(name, "AREA")
        ld.shape = "DISK"
        ld.energy = energy
        ld.size = size
        ld.color = color
        ob = bpy.data.objects.new(name, ld)
        ob.location = loc
        scene.collection.objects.link(ob)
        dd = target - Vector(loc)
        ob.rotation_euler = dd.to_track_quat("-Z", "Y").to_euler()

    s = 0.95
    area("Key", (cx - 1.3 * s, min_y - 1.3 * s, 2.0 * s), 55 * s * s, 1.2 * s, (1.0, 0.96, 0.92))
    area("Fill", (cx + 1.4 * s, min_y - 0.9 * s, 1.1 * s), 13 * s * s, 1.7 * s, (0.9, 0.95, 1.0))
    area("Rim", (cx + 0.8 * s, min_y + 0.9 * s, 1.8 * s), 38 * s * s, 0.9 * s, (1.0, 1.0, 1.0))
    scene.render.image_settings.file_format = "PNG"


def apply_pose(scene, av_arm, an_arm, mapping, order, an_rest, av_rest, frame):
    scene.frame_set(frame)
    bpy.context.view_layer.update()
    for pb in av_arm.pose.bones:
        pb.rotation_mode = "QUATERNION"
        pb.rotation_quaternion = Quaternion((1, 0, 0, 0))
        pb.location = (0, 0, 0)
        pb.scale = (1, 1, 1)
    bpy.context.view_layer.update()
    for pb in order:
        n = pb.name
        an = an_arm.pose.bones[mapping[n]]
        q_cur = (an_arm.matrix_world @ an.matrix).to_quaternion()
        q = q_cur @ an_rest[n].inverted() @ av_rest[n]
        m = pb.matrix.copy()
        loc = m.translation.copy()
        nm = q.to_matrix().to_4x4()
        nm.translation = loc
        pb.matrix = nm
        bpy.context.view_layer.update()


def avatar_min_z(meshes):
    deps = bpy.context.evaluated_depsgraph_get()
    z = 1e9
    for o in meshes:
        if o.name == "Icosphere" or o.hide_render:
            continue
        ev = o.evaluated_get(deps)
        me = ev.to_mesh()
        for v in me.vertices:
            z = min(z, (ev.matrix_world @ v.co).z)
        ev.to_mesh_clear()
    return z


def setup_seated_scene(av_arm, meshes):
    scene = bpy.context.scene
    hips = av_arm.pose.bones.get("Hips")
    hips_pos = (av_arm.matrix_world @ hips.matrix).translation if hips else Vector((0, 0, 0.9))
    floor = avatar_min_z(meshes) - 0.003
    seat_top = hips_pos.z - 0.11
    cx, cy = hips_pos.x, hips_pos.y - 0.15

    bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, floor))
    ground = bpy.context.object
    ground.name = "Floor"
    floor_mat = bpy.data.materials.new("FloorMat")
    floor_mat.use_nodes = True
    fb = floor_mat.node_tree.nodes["Principled BSDF"]
    fb.inputs["Base Color"].default_value = (0.013, 0.013, 0.016, 1)
    fb.inputs["Roughness"].default_value = 0.92
    ground.data.materials.append(floor_mat)

    stool_mat = bpy.data.materials.new("StoolMat")
    stool_mat.use_nodes = True
    sb = stool_mat.node_tree.nodes["Principled BSDF"]
    sb.inputs["Base Color"].default_value = (0.035, 0.032, 0.03, 1)
    sb.inputs["Roughness"].default_value = 0.5

    def box(name, loc, scale):
        bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
        o = bpy.context.object
        o.name = name
        o.scale = scale
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        o.data.materials.append(stool_mat)
        bev = o.modifiers.new("bev", "BEVEL")
        bev.width = 0.008
        bev.segments = 2
        return o

    seat_h = 0.045
    box("Seat", (cx, cy, seat_top - seat_h / 2), (0.46, 0.44, seat_h))
    leg_top = seat_top - seat_h
    for i, x in enumerate((cx - 0.19, cx + 0.19)):
        for j, y in enumerate((cy - 0.17, cy + 0.17)):
            h = leg_top - floor
            box(f"Leg{i}{j}", (x, y, floor + h / 2), (0.035, 0.035, h))

    target = Vector((cx, cy + 0.03, floor + 0.65))
    cam_data = bpy.data.cameras.new("Cam")
    cam_data.lens = 70
    cam = bpy.data.objects.new("Cam", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    cam.location = (cx - 0.85, cy - 2.85, floor + 0.68)
    d = target - cam.location
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()

    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = 600
    scene.render.resolution_y = 734
    scene.render.fps = MX.FPS
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"

    world = bpy.data.worlds.new("W")
    scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.010, 0.011, 0.013, 1)

    def area(name, loc, energy, size, color):
        ld = bpy.data.lights.new(name, "AREA")
        ld.shape = "DISK"
        ld.energy = energy
        ld.size = size
        ld.color = color
        ob = bpy.data.objects.new(name, ld)
        ob.location = loc
        scene.collection.objects.link(ob)
        dd = target - Vector(loc)
        ob.rotation_euler = dd.to_track_quat("-Z", "Y").to_euler()

    s = 0.95
    area("Key", (cx - 1.3 * s, cy - 1.6 * s, floor + 2.0 * s), 55 * s * s, 1.2 * s, (1.0, 0.96, 0.92))
    area("Fill", (cx + 1.4 * s, cy - 0.7 * s, floor + 1.1 * s), 13 * s * s, 1.7 * s, (0.9, 0.95, 1.0))
    area("Rim", (cx + 0.8 * s, cy + 1.2 * s, floor + 1.8 * s), 38 * s * s, 0.9 * s, (1.0, 1.0, 1.0))
    scene.render.image_settings.file_format = "PNG"


def render_one(move):
    fbx = os.path.join(FBX_DIR, move["file"])
    if not os.path.exists(fbx):
        raise SystemExit(f"missing FBX: {fbx}\nSee local/experiments/mixamo/SOURCES.md")

    bpy.ops.wm.read_factory_settings(use_empty=True)
    av_arm, avatar_meshes = import_avatar()
    an_arm = import_anim(fbx)

    for o in bpy.data.objects:
        if o.type == "MESH" and o.data.shape_keys:
            o.data.shape_keys.animation_data_clear()

    mapping = {b.name: an_name(an_arm, b.name) for b in av_arm.data.bones if an_name(an_arm, b.name)}
    order = sorted(
        [b for b in av_arm.pose.bones if b.name in mapping],
        key=lambda pb: len(pb.parent_recursive),
    )
    an_rest, av_rest = {}, {}
    for n, an in mapping.items():
        an_rest[n] = (an_arm.matrix_world @ an_arm.data.bones[an].matrix_local).to_quaternion()
        av_rest[n] = (av_arm.matrix_world @ av_arm.data.bones[n].matrix_local).to_quaternion()

    scene = bpy.context.scene
    if move.get("seated"):
        apply_pose(scene, av_arm, an_arm, mapping, order, an_rest, av_rest, 1)
        setup_seated_scene(av_arm, avatar_meshes)
    else:
        setup_camera_lights(av_arm)

    out = os.path.join(OUT_ROOT, move["slug"])
    os.makedirs(out, exist_ok=True)
    scene.frame_start = 1
    scene.frame_end = FRAMES

    for f in range(1, FRAMES + 1):
        apply_pose(scene, av_arm, an_arm, mapping, order, an_rest, av_rest, f)
        scene.render.filepath = os.path.join(out, f"f_{f:04d}.png")
        bpy.ops.render.render(write_still=True)
        if f % 15 == 0:
            print("RENDERED", TAG, move["slug"], f, flush=True)


def main():
    for move in selected_moves():
        print("ACTION", TAG, move["slug"], flush=True)
        render_one(move)
    print("DONE", TAG, SLUG, flush=True)


if __name__ == "__main__":
    main()
