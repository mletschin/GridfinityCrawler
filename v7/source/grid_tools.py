import bpy,bmesh,math,os
from mathutils import Vector
from pathlib import Path
SRC=Path(__file__).resolve().parent
OUT=Path('/mnt/data')
W,D=209.5,167.5
def mesh_obj(name,verts,faces):
 me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.update()
 ob=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(ob);return ob
def rounded(w,d,r,z,cx=0,cy=0):
 pts=[]
 for sx,sy,start in [(1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)]:
  for j in range(9):
   a=math.radians(start+j*90/8)
   pts.append((cx+sx*(w/2-r)+r*math.cos(a),cy+sy*(d/2-r)+r*math.sin(a),z))
 return pts
def loft(name,profiles,cx=0,cy=0):
 vs=[];fs=[]
 for w,d,r,z in profiles:vs+=rounded(w,d,r,z,cx,cy)
 n=len(vs)//len(profiles)
 fs.append(tuple(reversed(range(n))))
 for i in range(len(profiles)-1):
  for j in range(n):
   k=(j+1)%n;fs.append((i*n+j,i*n+k,(i+1)*n+k,(i+1)*n+j))
 fs.append(tuple(range(len(vs)-n,len(vs))))
 return mesh_obj(name,vs,fs)
def applybool(a,b,op):
 bpy.context.view_layer.objects.active=a
 mod=a.modifiers.new('Boolean', 'BOOLEAN');mod.operation=op;mod.solver='EXACT';mod.object=b
 bpy.ops.object.modifier_apply(modifier=mod.name)
 bpy.data.objects.remove(b,do_unlink=True)
def joined(obs):
 bpy.ops.object.select_all(action='DESELECT')
 for o in obs:o.select_set(True)
 bpy.context.view_layer.objects.active=obs[0];bpy.ops.object.join();return obs[0]
def check(o):
 bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
 non=sum(not e.is_manifold for e in bm.edges);vol=bm.calc_volume(signed=True)
 todo=set(bm.verts);n=0
 while todo:
  q=[todo.pop()];n+=1
  for v in q:
   for e in v.link_edges:
    w=e.other_vert(v)
    if w in todo:todo.remove(w);q.append(w)
 bm.to_mesh(o.data);bm.free()
 return non,n,vol
def export(o,path):
 bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
 bpy.ops.wm.stl_export(filepath=str(path),export_selected_objects=True,ascii_format=False)
from math import sin,cos,pi,exp,sqrt
OUT=Path('/mnt/data')
S=167.5
def clean():
 bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def smooth(t):
 t=max(0,min(1,t));return t*t*(3-2*t)
def mkbase(nx,ny):
 w,d=42*nx-.5,42*ny-.5
 slab=loft('slab',[(w,d,3.75,4.65),(w,d,3.75,6.35)],w/2,d/2)
 feet=[]
 for i in range(nx):
  for j in range(ny):
   feet.append(loft('foot',[(35.6,35.6,.8,0),(37.2,37.2,1.6,.8),(37.2,37.2,1.6,2.6),(41.5,41.5,3.75,4.75),(41.5,41.5,3.75,4.95)],20.75+42*i,20.75+42*j))
 applybool(slab,joined(feet),'UNION')
 holes=[]
 for i,j in sorted(set([(0,0),(0,ny-1),(nx-1,0),(nx-1,ny-1)])):
  x=20.75+42*i+(13 if i==0 else -13);y=20.75+42*j+(13 if j==0 else -13)
  bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=3.1,depth=2.6,location=(x,y,1.1))
  holes.append(bpy.context.object)
 applybool(slab,joined(holes),'DIFFERENCE')
 return slab
def hf(name,w,d,func,bot=5.9,step=1.6,sculpt=False):
 nx,ny=math.ceil(w/step),math.ceil(d/step)
 verts=[]
 for j in range(ny+1):
  for i in range(nx+1):
   x=w*i/nx;y=d*j/ny;verts.append((x,y,func(x,y)))
 faces=[]
 for j in range(ny):
  for i in range(nx):
   a=j*(nx+1)+i;b=a+1;c=b+nx+1;dd=a+nx+1
   if (i+j)%2:faces.extend([(a,b,dd),(b,c,dd)])
   else:faces.extend([(a,b,c),(a,c,dd)])
 ring=list(range(nx+1))+[j*(nx+1)+nx for j in range(1,ny+1)]+[ny*(nx+1)+i for i in range(nx-1,-1,-1)]+[j*(nx+1) for j in range(ny-1,0,-1)]
 n=len(verts);N=len(ring)
 levels=[.82,.65,.49,.34,.17,0] if sculpt else [0]
 last=ring
 for f in levels:
  curr=[]
  for k in ring:
   x,y,top=verts[k];z=bot+(top-bot)*f
   if sculpt and f>0:
    # rock ledges on portal-facing sides; preserve grid ends and flat print footprint
    amt=(2.0+1.25*sin(z*.9+y*.16)+1.2*fb(y,z,42))*sin(pi*f)
    x+=amt*(smooth((14-x)/14)-smooth((x-(w-14))/14))
    amt_y=(1.4+1.0*sin(z*.81+x*.15)+1.2*fb(x,z,63))*sin(pi*f)*smooth((17-z)/5)
    y+=amt_y*(smooth((14-y)/14)-smooth((y-(d-14))/14))
   curr.append(len(verts));verts.append((x,y,z))
  for i in range(N):
   ii=(i+1)%N;faces.append((last[ii],last[i],curr[i],curr[ii]))
  last=curr
 faces.append(tuple(reversed(last)))
 return mesh_obj(name,verts,faces)
from mathutils import noise
from mathutils.bvhtree import BVHTree
import random,sys
OUT=Path(__file__).resolve().parent
OUT.mkdir(parents=True,exist_ok=True)
# Use measured microrelief from the user's supplied rock model, when available.
scan_path=SRC/'Roca 1.stl'
scan=None
if scan_path.exists():
 bpy.ops.wm.stl_import(filepath=str(scan_path))
 o=bpy.context.object
 scan=BVHTree.FromPolygons([v.co.copy() for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons],all_triangles=True)
 bpy.data.objects.remove(o,do_unlink=True)
def n(x,y,z=0,s=1):
 return noise.noise(Vector((x*s,y*s,z*s)),noise_basis='PERLIN_ORIGINAL')
def fb(x,y,z=0):
 return .57*n(x,y,z,.055)+.27*n(x+27,y-11,z+8,.13)+.11*n(x-3,y+12,z,.31)+.05*n(x,y,z,.78)
def scanrel(x,y):
 if not scan:return 1.8*n(x,y,1,.23)+.8*n(x,y,2,.59)
 X=35+(x*.79)%170;Y=18+(y*.62)%100
 def sample(xx,yy):
  loc,_,_,_=scan.ray_cast(Vector((xx,yy,140)),Vector((0,0,-1)))
  return loc.z if loc else 0
 h=sample(X,Y);mean=(sample(X+3,Y)+sample(X-3,Y)+sample(X,Y+3)+sample(X,Y-3))/4
 return max(-2.2,min(2.2,(h-mean)*.9))
def soil(x,y):
 return 1.5+2.0*fb(x,y,12)+.35*n(x,y,40,.55)
def edgefade(x,y,w=S,d=S,margin=12):
 return smooth(min(x,w-x,y,d-y)/margin)
# Irregular broad tabular Appalachian stone shelves rather than cones.
rocks=[
(25,29,21,17,20,.45),(36,37,21,19,32,-.18),(22,49,15,10,14,.8),
(128,31,24,15,23,-.5),(143,42,17,20,27,.1),(120,51,13,12,13,.7),
(30,135,23,18,29,.45),(43,140,20,13,22,.2),(23,113,13,11,16,-.5),
(133,133,24,19,32,-.2),(146,111,15,19,19,.7),(114,143,15,12,18,.2),
(60,69,14,9,9,.62),(105,99,13,11,11,-.5),(62,111,13,9,8,.7),
(110,62,14,8,7,-.4),(85,87,12,10,5,.2),(83,37,12,7,5,.9),
(85,137,11,9,6,-.2),(132,83,10,8,5,.1),(35,85,10,7,6,-.3)]
def stone_profile(x,y,r):
 cx,cy,rx,ry,h,a=r
 u=(x-cx)*cos(a)+(y-cy)*sin(a);v=-(x-cx)*sin(a)+(y-cy)*cos(a)
 # Rounded angular footprints with noise-induced breaks in the sedimentary ledges.
 d=(abs(u/rx)**2.9+abs(v/ry)**2.9)**(1/2.9)+.11*n(x,y,h,.12)+.05*n(x,y,h,.31)
 if d>1.3:return 0
 shape=smooth((1.20-d)/.60)
 height=h*shape
 layers=height/3.8
 stepped=3.8*(math.floor(layers)+smooth((layers%1-.26)/.5))
 relief=(.8*fb(x,y,h)*3+scanrel(x+cx,y+cy))*smooth(height/4.5)
 return max(0,.40*height+.60*stepped+relief)
def garden(x,y):
 h=max(stone_profile(x,y,r) for r in rocks)
 z=10+edgefade(x,y)*(soil(x,y)+h)
 return z
def road(x,y,w=S,d=S):
 return 10+edgefade(x,y,w,d)*(1.3+1.8*fb(x,y,25)+.45*scanrel(x,y))
def validate(o,name):
 result=check(o);print(name,result,flush=True)
 assert result[0]==0 and result[1]==1 and result[2]>0
 export(o,OUT/name)
def cyl(name,x,y,z,r,depth,axis='Z'):
 bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=r,depth=depth,location=(x,y,z))
 o=bpy.context.object;o.name=name
 if axis=='Y':o.rotation_euler.x=pi/2
 return o
def cut(o,parts):
 if parts:applybool(o,joined(parts),'DIFFERENCE')
def sockets(nx,ny,z):
 return [loft('socket',[(36,36,1,z),(37.6,37.6,1.8,z+.8),(37.6,37.6,1.8,z+2.6),(41.9,41.9,3.95,z+4.6),(41.9,41.9,3.95,z+15)],20.75+42*i,20.75+42*j) for i in range(nx) for j in range(ny)]
def progress(t):
 q=max(0,min(1,(t-.035)/.93));m=.12
 if q<m:return q*q/(2*m)/(1-m)
 if q>1-m:return 1-(1-q)**2/(2*m)/(1-m)
 return (q-m/2)/(1-m)
def turn_fn(level):
 widths=[116,108,98];width=widths[level]
 # Stone shelves distributed near the inner and outer shoulders; trail obstacles offset to leave a choice of line.
 edge_rocks=[(23,87,20,16,12,.6),(32,116,21,18,15,-.3),(55,139,24,15,18,-.4),(87,149,23,15,15,.6),(121,153,21,12,12,.6),(151,18,13,13,19,.5),(142,38,15,15,13,-.6),(123,21,16,12,10,.4)]
 trail_rocks=[(91,28,20,11,5,.6),(76,58,17,11,7,-.3),(102,83,19,13,8,.3),(135,77,11,19,6,-.4),(66,77,15,13,7,-.6)]
 def f(x,y):
  r=math.hypot(S-x,y); t=math.atan2(y,S-x)/(pi/2)
  p=progress(t);z=10+42*p
  z=31+(z-31)*smooth(r/20)
  fade=smooth(min(y,S-x)/11)
  deviation=abs(r-S/2)
  shoulder=smooth((deviation-width/2)/16)
  side=smooth(max((18-x)/18,(y-(S-18))/18))
  rugged=max(stone_profile(x,y,v) for v in edge_rocks)
  terrain=(2+4*fb(x,y,8)+.9*scanrel(x,y))
  trail=max(stone_profile(x,y,v) for v in trail_rocks) if level else 0
  rough=[.55,1.0,1.5][level]*terrain
  camber=[0,4,8][level]*max(-1,min(1,(r-S/2)/(width/2)))*sin(pi*t)
  features=rough+camber+trail*[0,.75,1.55][level]+shoulder*(7+rugged)+side*(5+.5*rugged)
  return max(8.5,z+fade*features)
 return f
# Low/low straight trail with one reversible high side exit.
# Shared positive elevation at center allows either route; all three ports
# have level, standardized edge segments, with no protrusion across seam.
def junction(x,y):
 c=S/2
 # Smooth 14 mm rolling crest on the through route, flat at the ends.
 py=max(0,min(1,(y-6)/(S-12)))
 bump=14*sin(pi*py)**2
 # Across the east side of the junction, climb to z=52. Centered
 # side port reaches full 100 mm road width, tapering at corners.
 side_weight=smooth((x-(c-5))/(S-(c-5)-7))
 # widen the high port only as we approach it, to keep the low
 # straight lane reasonably level across the width of a truck.
 flat_half=16+34*smooth((x-c)/(S-c))
 side_fade=smooth((c-abs(y-c))/(c-flat_half))
 if abs(y-c)<=flat_half:side_fade=1
 z=10+bump*(1-side_weight*side_fade)+42*side_weight*side_fade
 # Exact low/low north/south seam, exact high/52 east port.
 edge=smooth(min(x,y,S-x,S-y)/8)
 # Keep the three road corridors clear; decorate the outside corners.
 straight_clear=44
 side_clear=48
 straight_d=abs(x-c)
 side_d=abs(y-c) if x>=c else math.hypot(x-c,y-c)
 margin=min(straight_d-straight_clear,side_d-side_clear)
 shoulder=smooth(margin/18)
 features=0.65*max(0,soil(x,y)+scanrel(x,y)*.55)
 rocks_here=max(stone_profile(x,y,r) for r in [(17,39,13,16,12,.4),(19,85,15,20,15,-.4),(18,131,14,15,12,.6),(141,16,13,12,9,-.5),(141,151,13,12,9,.7)])
 # At most low roughness in the driving area. Guard shoulders are not
 # fall arrest; elevated use requires external retention.
 z+=edge*(features+shoulder*(4+rocks_here))
 return z
# Output paths and original terrain generators. All dimensions mm.
ROOT=Path(__file__).resolve().parent.parent
T='01_Terrain'; E='02_Elevation'; M='03_Moving_and_Anchors'; A='04_Adapters_and_Fit'; G='05_Sensor_Ready'
def save(o,folder,fn):
 r=check(o)
 if r[2]<0:
  bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.reverse_faces(bm,faces=list(bm.faces));vol=bm.calc_volume(signed=True);bm.to_mesh(o.data);bm.free();r=(r[0],r[1],vol)
 print(fn,r,flush=True);assert r[0]==0 and r[1]==1 and r[2]>0
 export(o,ROOT/folder/fn)
def dim(n):return 42*n-.5
def terrain(folder,fn,nx,ny,f,step=1.5):
 if (ROOT/folder/fn).exists():return
 clean();b=mkbase(nx,ny);h=hf(fn,dim(nx),dim(ny),f,step=step);applybool(b,h,'UNION');save(b,folder,fn)
def flatfade(x,y,w,d,k=12):return smooth(min(x,y,w-x,d-y)/k)
def routefade(y,d,k=12):return smooth(min(y,d-y)/k)
def texture(x,y,w,d):return max(0,0.8+1.4*fb(x,y,8)+.35*scanrel(x,y))
def variant(x,y,level):
 base=junction(x,y)
 fade=edgefade(x,y)
 rr=[(70,42,11,14,6,.6),(92,91,14,11,8,-.7),(120,65,14,10,9,.5),(66,123,12,16,6,-.3),(110,128,13,11,9,.4)]
 rocks1=max(stone_profile(x,y,r) for r in rr)
 return base+fade*(level*.75*rocks1+level*0.65*fb(x,y,48)+level*1.5*max(0,sin(y*.12))*sin(x*.07)**2)
