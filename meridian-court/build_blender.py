"""Blender --background --factory-startup --disable-autoexec --python build_blender.py"""
import bpy, sys, json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from geometry import geo,palette
bpy.context.preferences.filepaths.save_version=0
dest=ROOT/'blender'
source=ROOT/'replay'
dest.mkdir(exist_ok=True)
for f in [source/'target.json',*sorted(source.glob('court0?.json'))]:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    scene.unit_settings.system='METRIC'
    models=json.loads(f.read_text())
    for m,hexcolor in palette.items():
        verts=[];faces=[]
        for row in models:
            if row[6]!=m:continue
            v,ff=geo(row)
            faces.extend([tuple(idx+len(verts) for idx in face) for face in ff])
            verts.extend(v.tolist())
        if not verts:continue
        mesh=bpy.data.meshes.new(m)
        mesh.from_pydata(verts,[],faces)
        assert not mesh.validate()
        mesh.update()
        obj=bpy.data.objects.new(m,mesh)
        scene.collection.objects.link(obj)
        mat=bpy.data.materials.new(m)
        mat.use_nodes=True
        rgba=tuple((c/255)**2.2 for c in bytes.fromhex(hexcolor))+(1.,)
        mat.diffuse_color=rgba
        bsdf=mat.node_tree.nodes.get('Principled BSDF')
        bsdf.inputs['Base Color'].default_value=rgba
        bsdf.inputs['Roughness'].default_value=.55
        mesh.materials.append(mat)
    from mathutils import Vector
    for a in bpy.context.screen.areas:
        if a.type=='VIEW_3D':
            sp=a.spaces.active
            sp.overlay.show_overlays=False
            sp.shading.color_type='MATERIAL'
            sp.shading.show_cavity=True
            sp.region_3d.view_location=(0,0,12)
            sp.region_3d.view_rotation=Vector((-14,22,-10)).to_track_quat('-Z','Y')
            sp.region_3d.view_distance=61
    out=dest/(f.stem+'.blend')
    bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True)
    bpy.ops.wm.open_mainfile(filepath=str(out),load_ui=False,use_scripts=False)
    objs=list(bpy.context.scene.objects)
    assert sum(len(o.data.polygons) for o in objs)==sum(len(geo(r)[1]) for r in models)
    assert all(o.type=='MESH' and len(o.data.materials)==1 for o in objs)
    print('VERIFIED',f.stem,len(models),len(objs))

