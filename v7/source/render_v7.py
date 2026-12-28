import bpy,math
from mathutils import Vector
from pathlib import Path
P=Path(__file__).resolve().parent.parent
S=P/'STLs'
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def obj(prefix,x,y,z,color,rot=0):
 f=next(S.glob(prefix+'*.stl'))
 bpy.ops.wm.stl_import(filepath=str(f));o=bpy.context.object
 o.name=f.stem;o.location=(x,y,z);o.rotation_euler.z=rot;o.color=(*color,1)
 return o
rock=(.44,.43,.38);light=(.55,.54,.48);dark=(.31,.32,.28)
for prefix,x,y,c in [('V7_B1_',0,0,rock),('V7_B2_',168,0,light),('V7_B3_Deep',336,0,dark),('V7_B4_',504,0,rock),('V7_A1_',0,168,light),('V7_A2_Tunnel',168,168,dark),('V7_A3_Bridge_Ravine',336,168,rock),('V7_A4_',504,168,light)]:
 obj(prefix,x,y,0,c)
for x in [16,151.5]:
 for y in [16,151.5]:obj('V7_A2_Roof_Post',168+x,168+y,10,dark)
obj('V7_A2_Removable',168,168,80,light)
# bridge start X314.5, center Y251.75; actual left and right holes =323.5,516
obj('V7_A3_Rigid',314.5,251.75-52.25,84,(.34,.23,.13))
def block(x,y,z,dx,dy,dz,c):
 bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.dimensions=(dx,dy,dz);o.color=(*c,1);return o
block(335.75,167.75,-5,680,344,8,(.18,.23,.15))
# scale proxy, dimensions only (no proprietary model). omit from image to keep terrain visible.
scene=bpy.context.scene
scene.render.engine='BLENDER_WORKBENCH';sh=scene.display.shading
sh.light='STUDIO';sh.studio_light='paint.sl';sh.color_type='OBJECT';sh.show_shadows=True;sh.show_cavity=True;sh.cavity_type='BOTH';sh.curvature_ridge_factor=1.7;sh.curvature_valley_factor=1.35;sh.cavity_ridge_factor=1.25;sh.cavity_valley_factor=1.25
sh.background_type='WORLD';scene.world.color=(.12,.12,.12)
bpy.ops.object.camera_add(location=(780,-660,750));cam=bpy.context.object;cam.rotation_euler=(Vector((335,166,34))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=790;cam.data.clip_end=5000;scene.camera=cam
scene.render.resolution_x=1600;scene.render.resolution_y=1040;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.render.filepath=str(P/'V7_Actual_Mesh_Preview.png');bpy.ops.render.render(write_still=True)
