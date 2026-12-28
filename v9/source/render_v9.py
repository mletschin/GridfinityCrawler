"""Preview actual V9 meshes; green is an approximate Alpine accent color."""
import bpy,math,os
from mathutils import Vector
from pathlib import Path
P=Path(__file__).resolve().parent
S=Path(os.environ.get('V9_STLS',str(P.parent/'STLs' if P.name=='source' else P/'STLs')))
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def obj(prefix,xyz,c):
 p=next(S.glob(prefix+'*.stl'));bpy.ops.wm.stl_import(filepath=str(p));o=bpy.context.object;o.name=p.stem;o.location=xyz;o.color=(*c,1);return o
gray=(.72,.70,.65);green=(.24,.34,.22);black=(.12,.13,.14);gold=(.65,.47,.20)
# assembled trail and one exposed socket/insert raised above the deck for clarity
obj('V9_T01',(0,0,0),gray)
obj('V9_F01',(5.25,5.25,10.35),green)
obj('V9_F02',(11,127.5,16.25),green)
# 3x3 deck with 1x1 accent attached + second floating to show attachment
obj('V9_D01',(194,0,0),gray)
obj('V9_F01',(215,21,15.3),green)
obj('V9_F01',(257,63,43),green)
# independent structural layer, one 4x4 frame on top lifted so nut ports visible
obj('V9_A01',(418,83.75,0),black)
# show fit pieces separately in front of deck
obj('V9_F02',(214,-45,0),green)
obj('V9_P01',(257,-45,0),gray)
obj('V9_P02',(253,-32,0),gold)
obj('V9_P02',(250,-32,0),gold)
scene=bpy.context.scene;scene.render.engine='BLENDER_WORKBENCH'
sh=scene.display.shading;sh.light='STUDIO';sh.studio_light='paint.sl';sh.color_type='OBJECT';sh.show_shadows=True;sh.show_cavity=True;sh.cavity_type='BOTH';sh.curvature_ridge_factor=1.5;sh.curvature_valley_factor=1.35
sh.background_type='WORLD';scene.world.color=(.12,.12,.12)
bpy.ops.object.camera_add(location=(440,-550,730));cam=bpy.context.object;cam.rotation_euler=(Vector((249,63,5))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=575;cam.data.clip_end=5000;scene.camera=cam
scene.render.resolution_x=1800;scene.render.resolution_y=900;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.render.filepath=str(S.parent/'V9_Actual_Mesh_Preview.png');bpy.ops.render.render(write_still=True)
