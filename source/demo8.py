import bpy,math,sys
from mathutils import Vector,Matrix
W,H,S,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(n,c,r=.8,vary=0):
    M=bpy.data.materials.new(n);M.use_nodes=True;N=M.node_tree;b=N.nodes['Principled BSDF'];l=[((x/255+.055)/1.055)**2.4 for x in c]
    b.inputs['Base Color'].default_value=(*l,1);b.inputs['Roughness'].default_value=r;b.inputs['Specular IOR Level'].default_value=.25;return M
tan=mat('tan',(196,160,116));rock=mat('rock',(150,143,134));wood=mat('wood',(122,82,52));navy=mat('navy',(24,48,74),.5);green=mat('g',(88,150,30),.35);blk=mat('b',(26,26,28),.6);glass=mat('gl',(20,26,32),.1);steel=mat('s',(170,172,176),.3);tbl=mat('t',(176,180,184),.9)
cache={}
def put(n,m,x,y,rot=0,z=0,tilt=(0,0)):
    if n not in cache:
        bpy.ops.wm.stl_import(filepath=f'{n}');o=bpy.context.object;bpy.ops.object.shade_auto_smooth(angle=math.radians(18));cache[n]=o;q=o
    else:
        q=cache[n].copy();sc.collection.objects.link(q)
    q.data.materials.clear();q.data.materials.append(m);q.location=(x,y,z);q.rotation_euler=(*tilt,math.radians(rot));return q

G_="/tmp/g/STL/";V8="/tmp/v8/STLs/"
import glob
def f(k):return glob.glob(V8+k)[0]
def tile(p,m,cx,cy,rot=0,z=0):
    r=math.radians(rot);ox,oy=-83.75,-83.75
    return put(p,m,cx+ox*math.cos(r)-oy*math.sin(r),cy+ox*math.sin(r)+oy*math.cos(r),rot,z)
X_=[-252,-84,84,252]
for x in X_:
    for y in(-168,0,168):put(G_+"Base_4x4.stl",navy,x,y)
dark=mat("printed",(52,52,56),.6)
for k,x in zip(("V7_B1*","V7_B2*","V7_B3*","V7_B4*"),X_):tile(f(k),rock,x,0)
for k,x in zip(("V8_A1*","V7_A2_T*","V7_A3_Bridge*","V8_A4*"),X_):tile(f(k),rock,x,168)
tile(f("V7_A2_Rem*"),rock,-84,168,0,95)
for q in((16,16),(151.5,16),(16,151.5),(151.5,151.5)):put(f("V8_A2*"),rock,-167.75+q[0],84.25+q[1],0,10)
tile_b=put(f("V7_A3_Rigid*"),wood,-336+.25+314.5,168-52.25,0,99)
tile("/tmp/v8/V5.stl",dark,-84,-168)
tile(f("V7_B1*"),rock,84,-168,90)
put(G_+"Boulder_Hill_4x4.stl",rock,-252,-168);put(G_+"Log_Crossing_2x4.stl",wood,210,-168);put(G_+"Rock_Garden_2x4.stl",rock,294,-168)
R=[]
white=mat('w',(226,226,222),.35)
def box(x0,x1,y0,y1,z0,z1,m,bv=1.2):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));o=bpy.context.object;o.scale=(x1-x0,y1-y0,z1-z0);bpy.ops.object.transform_apply(location=False,rotation=False)
    b=o.modifiers.new('b','BEVEL');b.width=bv;b.segments=3;o.data.materials.append(m);R.append(o)
def cyl(x,y0,y1,z,r,m):
    bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=r,depth=abs(y1-y0),location=(x,(y0+y1)/2,z),rotation=(math.pi/2,0,0));o=bpy.context.object;b=o.modifiers.new('b','BEVEL');b.width=1.5;b.segments=2;o.data.materials.append(m);R.append(o)
def truck(cx,cy,cz,yaw,pitch=0,roll=0):
 R.clear()
 for x in(-45,45):
     for s in(-1,1):cyl(x,s*22,s*35,15,15,blk);cyl(x,s*34.5,s*35.6,15,8,steel)
     box(x-4,x+4,-24,24,12,18,blk)
 box(-68,70,-20,20,16,24,blk);box(-70,74,-26,26,25,43,white,2);box(-70,20,-25,25,42,66,glass);box(-70,18,-26.5,26.5,65,69,blk)
 for x in(-71,-40,-12,16):
     for s in(-26,22.5):box(x,x+4.5,s,s+3.5,42,66,white,.5)
 box(75,81,-31,31,20,27,blk);cyl(-76,-14,14,42,1,blk);box(-82,-70,-14,14,30,56,blk,4);box(74,75.5,-9,9,30,39,blk,.3)
 for s in(-18,18):box(74,76,s-4,s+4,31,39,steel,1.5)
 
 bpy.context.view_layer.update()
 M_=Matrix.Translation((cx,cy,cz))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(-math.radians(pitch),4,'Y')@Matrix.Rotation(math.radians(roll),4,'X')
 for o in R:o.matrix_world=M_@o.matrix_world
truck(84,168,109,0)
truck(-64,132,12,222)
bpy.ops.mesh.primitive_plane_add(size=9000,location=(0,0,-.1));bpy.context.object.data.materials.append(tbl)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.85,.9,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.4
def area(loc,size,e):
    L=bpy.data.lights.new('a','AREA');L.size=size;L.energy=e;o=bpy.data.objects.new('a',L);o.location=loc;o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
area((-800,-500,900),320,2.3e7);area((900,-300,900),700,7e6)
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co;co.location=(-330,-900,760);co.rotation_euler=(Vector((0,-12,10))-co.location).to_track_quat('-Z','Y').to_euler();c.lens=47;c.clip_end=20000
sc.render.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.max_bounces=4;sc.render.resolution_x=W;sc.render.resolution_y=H;sc.view_settings.view_transform='Standard';sc.render.filepath=out;bpy.ops.render.render(write_still=True)
