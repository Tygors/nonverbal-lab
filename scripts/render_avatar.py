import bpy, math, os, sys
from mathutils import Vector

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combos_data as CD

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
src, tag = argv[0], argv[1]
if not os.path.isabs(src): src = os.path.join(ROOT, src)
OUT = os.path.join(ROOT, "media/_raw", tag)
os.makedirs(OUT, exist_ok=True)
INTENSITY = 0.70
N = 24
NEEDED = {1, 5, 6, 7, 8, 9, 10, 11, 19, 20, 21, 22, 23}

def factor(f):
    if f <= 4: return 0.0
    if f <= 10:
        t=(f-4)/6.0; return t*t*(3-2*t)
    if f <= 18: return 1.0
    if f <= 22:
        t=(f-18)/4.0; return 1-t*t*(3-2*t)
    return 0.0

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
for o in bpy.data.objects:
    o.animation_data_clear()
    if o.type == 'MESH' and o.data.shape_keys:
        o.data.shape_keys.animation_data_clear()

meshes = [o for o in bpy.data.objects if o.type == 'MESH' and o.data.shape_keys]
head = bpy.data.objects.get("Head_Mesh") or bpy.data.objects.get("AvatarHead") or max(meshes, key=lambda o: len(o.data.vertices))

def avatar_key(k):
    if k.endswith("_L"): return k[:-2] + "Left"
    if k.endswith("_R"): return k[:-2] + "Right"
    return k

def reset():
    for m in meshes:
        for kb in m.data.shape_keys.key_blocks:
            if kb.name != 'Basis': kb.value = 0.0

def set_key(name, val):
    for m in meshes:
        kb = m.data.shape_keys.key_blocks.get(name)
        if kb: kb.value = val

pts = [head.matrix_world @ Vector(c) for c in head.bound_box]
xs=[p.x for p in pts]; ys=[p.y for p in pts]; zs=[p.z for p in pts]
cx=(min(xs)+max(xs))/2; cy=(min(ys)+max(ys))/2; cz=(min(zs)+max(zs))/2; H=max(zs)-min(zs)

scene = bpy.context.scene
scene.render.engine='BLENDER_EEVEE'; scene.render.resolution_x=600; scene.render.resolution_y=733
scene.render.fps=24
scene.view_settings.view_transform='AgX'; scene.view_settings.look='AgX - Medium High Contrast'
world=bpy.data.worlds.new("W"); scene.world=world; world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(0.010,0.011,0.013,1)
cam_data=bpy.data.cameras.new("Cam"); cam_data.lens=85
cam=bpy.data.objects.new("Cam",cam_data); scene.collection.objects.link(cam); scene.camera=cam
cam.location=(cx,cy-H*2.0,cz); cam.rotation_euler=(math.pi/2,0,0)

def area(name,loc,energy,size,color):
    ld=bpy.data.lights.new(name,'AREA'); ld.energy=energy; ld.shape='DISK'; ld.size=size; ld.color=color
    ob=bpy.data.objects.new(name,ld); ob.location=loc; scene.collection.objects.link(ob)
    d=Vector((cx,cy,cz))-Vector(loc); ob.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
S=H
area("Key",(cx-1.2*S,cy-1.6*S,cz+1.0*S),50*S*S,1.2*S,(1.0,0.96,0.92))
area("Fill",(cx+1.4*S,cy-1.2*S,cz+0.1*S),12*S*S,1.8*S,(0.9,0.95,1.0))
area("Rim",(cx+0.8*S,cy+1.2*S,cz+0.8*S),35*S*S,0.9*S,(1.0,1.0,1.0))
scene.render.image_settings.file_format='PNG'

for c in CD.COMBOS:
    w = CD.resolve(c["combo"])
    if w is None: continue
    d = os.path.join(OUT, c["emotion"], CD.slug(c)); os.makedirs(d, exist_ok=True)
    for f in range(1, N + 1):
        if f not in NEEDED: continue
        k = factor(f); reset()
        for key, v in w.items():
            set_key(avatar_key(key), v * INTENSITY * k)
        scene.render.filepath = os.path.join(d, f"f_{f:04d}.png")
        bpy.ops.render.render(write_still=True)
    print("SEQ", tag, c["emotion"], CD.slug(c), flush=True)
print("DONE")
