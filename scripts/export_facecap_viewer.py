"""Re-export facecap.glb as an uncompressed GLB for the browser viewer."""
import bpy, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.join(ROOT, "assets/facecap.glb"))
png = bpy.data.images.load(os.path.join(ROOT, "assets/facecap_basecolor.png"))
png.colorspace_settings.name = 'sRGB'
for mat in bpy.data.materials:
    if not mat.use_nodes: continue
    for n in mat.node_tree.nodes:
        if n.type == 'TEX_IMAGE': n.image = png
bpy.ops.export_scene.gltf(filepath=os.path.join(ROOT, "assets/facecap_viewer.glb"),
    export_format='GLB', export_yup=True, export_apply=False,
    export_morph=True, export_animations=False, export_image_format='AUTO')
print("WROTE assets/facecap_viewer.glb")
