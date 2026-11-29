import bpy, math, os, sys
from mathutils import Vector

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combos_data as CD

OUT = os.path.join(ROOT, "media/_raw/facecap")
os.makedirs(OUT, exist_ok=True)
INTENSITY = 0.70
N = 24
NEEDED = {1, 5, 6, 7, 8, 9, 10, 11, 19, 20, 21, 22, 23}

def factor(f):
    if f <= 4: return 0.0
    if f <= 10:
        t = (f - 4) / 6.0; return t * t * (3 - 2 * t)
    if f <= 18: return 1.0
    if f <= 22:
        t = (f - 18) / 4.0; return 1 - t * t * (3 - 2 * t)
    return 0.0

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.join(ROOT, "assets/facecap.glb"))
png = bpy.data.images.load(os.path.join(ROOT, "assets/facecap_basecolor.png"))
png.colorspace_settings.name = 'sRGB'
for mat in bpy.data.materials:
    if not mat.use_nodes: continue
    nt = mat.node_tree
    for n in nt.nodes:
        if n.type == 'TEX_IMAGE': n.image = png
    bsdf = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if bsdf:
        bsdf.inputs['Roughness'].default_value = 0.60
        bsdf.inputs['Metallic'].default_value = 0.0
for o in bpy.data.objects: o.animation_data_clear()
head = bpy.data.objects['Mesh_2']; sk = head.data.shape_keys; sk.animation_data_clear()
pts = [head.matrix_world @ Vector(c) for c in head.bound_box]
xs=[p.x for p in pts]; ys=[p.y for p in pts]; zs=[p.z for p in pts]
cx=(min(xs)+max(xs))/2; cz=(min(zs)+max(zs))/2; H=max(zs)-min(zs); face_z=cz+H*0.02

scene = bpy.context.scene
scene.render.engine='BLENDER_EEVEE'; scene.render.resolution_x=600; scene.render.resolution_y=733
scene.render.fps=24
scene.view_settings.view_transform='AgX'; scene.view_settings.look='AgX - Medium High Contrast'
world=bpy.data.worlds.new("W"); scene.world=world; world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(0.010,0.011,0.013,1)
cam_data=bpy.data.cameras.new("Cam"); cam_data.lens=85
cam=bpy.data.objects.new("Cam",cam_data); scene.collection.objects.link(cam); scene.camera=cam
cam.location=(cx,min(ys)-H*1.9,face_z); cam.rotation_euler=(math.pi/2,0,0)

def area(name,loc,energy,size,color):
    ld=bpy.data.lights.new(name,'AREA'); ld.energy=energy; ld.shape='DISK'; ld.size=size; ld.color=color
    ob=bpy.data.objects.new(name,ld); ob.location=loc; scene.collection.objects.link(ob)
    d=Vector((cx,min(ys),face_z))-Vector(loc); ob.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
S=H
area("Key",(cx-0.9*S,min(ys)-1.3*S,face_z+0.9*S),70*S*S,1.1*S,(1.0,0.96,0.92))
area("Fill",(cx+1.1*S,min(ys)-0.9*S,face_z+0.1*S),14*S*S,1.6*S,(0.9,0.95,1.0))
area("Rim",(cx+0.7*S,min(ys)+0.8*S,face_z+0.7*S),50*S*S,0.8*S,(1.0,1.0,1.0))
scene.render.image_settings.file_format='PNG'

for c in CD.COMBOS:
    w = CD.resolve(c["combo"])
    if w is None: continue
    d = os.path.join(OUT, c["emotion"], CD.slug(c)); os.makedirs(d, exist_ok=True)
    for f in range(1, N + 1):
        if f not in NEEDED: continue
        k = factor(f)
        for kb in sk.key_blocks: kb.value = 0.0
        for key, v in w.items():
            if key in sk.key_blocks: sk.key_blocks[key].value = v * INTENSITY * k
        scene.render.filepath = os.path.join(d, f"f_{f:04d}.png")
        bpy.ops.render.render(write_still=True)
    print("SEQ", c["emotion"], CD.slug(c), flush=True)
print("DONE")
