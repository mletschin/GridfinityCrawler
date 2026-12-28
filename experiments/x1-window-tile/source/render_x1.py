"""Picture of the X1 parts. Run: python render_x1.py SAMPLES WIDTH OUT.png  (needs the bpy module)"""
import bpy,math,sys
from mathutils import Vector
from pathlib import Path
R=str(Path(__file__).resolve().parents[3])+'/';X=R+'experiments/x1-window-tile/STLs/X1_'
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete()
def mat(c,r=.8):
    m=bpy.data.materials.new('m');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;return m
stone=mat((.42,.39,.34));green=mat((.17,.23,.14));black=mat((.03,.032,.036),.5);steel=mat((.6,.6,.62),.3);steel.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1;floor=mat((.62,.65,.69))
def add(p,x,y,z,m,ctr=False,rot=0):
    bpy.ops.wm.stl_import(filepath=p);o=bpy.context.object
    if ctr: 
        xs=[v.co.x for v in o.data.vertices];ys=[v.co.y for v in o.data.vertices];cx,cy=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2
        for v in o.data.vertices:v.co.x-=cx;v.co.y-=cy
    o.location=(x,y,z);o.rotation_euler.z=rot;o.data.materials.clear();o.data.materials.append(m);return o
add(X+'Base_4x4_Anchor_M3.stl',0,0,0,black);add(X+'Window_Tile_4x4_NESW10.stl',0,0,0,stone);add(X+'Core_2x2_Boulders.stl',0,0,0,green)
add(X+'Base_4x4_Anchor_M3.stl',205,0,0,black);add(X+'Window_Tile_4x4_NESW10.stl',205,0,0,stone);add(X+'Core_2x2_Ledges.stl',205,0,62,green)
f=add(X+'Base_4x4_Anchor_M3.stl',410,0,0,black)
for x,y in((0,0),(42,0),(-42,0),(0,42),(0,-42)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=6,radius=3.17,depth=2.4,location=(410+x,y,1.3));bpy.context.object.data.materials.append(steel)
add(R+'addons/Trail_2x2.stl',362,-138,0,green,True);add(R+'addons/fillers/Filler_Broken_Rock_2x2.stl',462,-138,0,green,True)
bpy.ops.mesh.primitive_plane_add(size=6000,location=(0,0,-.1));bpy.context.object.data.materials.append(floor)
def area(l,s,e,t=(205,0,0)):
    bpy.ops.object.light_add(type='AREA',location=l);o=bpy.context.object;o.data.size=s;o.data.energy=e;o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
area((-400,300,500),180,2.6e7);area((800,-500,700),500,1.0e7)
S=bpy.context.scene;S.world=S.world or bpy.data.worlds.new('w');S.world.use_nodes=True;S.world.node_tree.nodes['Background'].inputs[0].default_value=(.8,.87,1,1);S.world.node_tree.nodes['Background'].inputs[1].default_value=.35
bpy.ops.object.camera_add(location=(210,-760,640));c=bpy.context.object;c.rotation_euler=(Vector((210,-30,8))-c.location).to_track_quat('-Z','Y').to_euler();c.data.lens=47;c.data.clip_end=9000;S.camera=c
S.render.engine='CYCLES';S.cycles.samples=int(sys.argv[1]);S.cycles.use_denoising=True;S.render.resolution_x=int(sys.argv[2]);S.render.resolution_y=int(sys.argv[2])*9//18;S.view_settings.view_transform='AgX';S.render.filepath=sys.argv[3];bpy.ops.render.render(write_still=True)
