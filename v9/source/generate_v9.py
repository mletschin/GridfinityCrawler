"""V9 concept/prototype only. Run Blender -b -P v9/source/generate_v9.py.
Geometry in millimetres. Uses existing V7 Gridfinity profile; no prior STL changed."""
import sys, os, math, random
from pathlib import Path
P=Path(__file__).resolve().parent
for q in (P.parent.parent/'v7'/'source',P.parent/'output'/'MAT_V7_Technical_Course'/'Source'):
 if (q/'grid_tools.py').exists():sys.path.insert(0,str(q));break
from grid_tools import *
OUT=Path(os.environ.get('V9_OUT',str(P.parent/'STLs' if P.name=='source' else P/'STLs')))
OUT.mkdir(exist_ok=True,parents=True)
S=167.5
def box(name,x,y,z,w,d,h):
 bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z))
 o=bpy.context.object;o.name=name;o.dimensions=(w,d,h);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return o
def roundbox(name,x,y,z0,z1,w,d,r=1):
 return loft(name,[(w,d,r,z0),(w,d,r,z1)],x,y)
def save(o,name):
 r=check(o);assert r[0]==0 and r[1]==1 and r[2]>0,(name,r)
 print(name,r,flush=True);export(o,OUT/(name+'.stl'))
def subtract(o,c):applybool(o,c,'DIFFERENCE')
def add(o,c):applybool(o,c,'UNION')
def mix(a,b,t):return a+(b-a)*t
def flat_weight(x,y,cx,cy,half,blend=6):
 return 1-smooth((max(abs(x-cx),abs(y-cy))-half)/blend)
def socket(cx,cy,z):
 # Open pocket accepts standard V7/V8 foot; bottom at z, 0.35mm nominal clearance per side at bottom.
 return loft('GF receiving socket',[(36.3,36.3,1.15,z),(37.7,37.7,1.85,z+.7),(37.7,37.7,1.85,z+2.5),(41.8,41.8,3.9,z+4.65),(41.8,41.8,3.9,z+100)],cx,cy)
def terrain():
 clean();b=mkbase(4,4)
 rock=[(63,41,14,10,6,.25),(103,90,16,11,7,-.3),(68,116,10,13,8,.6),(139,34,18,12,15,-.3),(139,130,16,13,15,.4),(22,85,13,21,11,.5),(110,43,12,10,4,.2)]
 def surf(x,y):
  z=10+edgefade(x,y)*(1+1.6*fb(x,y,53)+max(stone_profile(x,y,r) for r in rock))
  # Two corner accent areas deliberately outside the central driving line.
  z=mix(z,15,flat_weight(x,y,26,26,22,6))
  z=mix(z,16,flat_weight(x,y,26,S-26,17,6))
  # Exact low port heights (center 100mm), shoulders may be higher.
  f=smooth(min(y,S-y)/10)
  if abs(x-S/2)<=50:z=mix(10,z,f)
  return z
 add(b,hf('V9 low trail',S,S,surf,step=1.6))
 subtract(b,socket(26,26,10.35))  # rim at z15, lower surface seat z10.35
 for x in (19,33):subtract(b,cyl('pin socket',x,S-26,13.5,2.15,5.4))
 save(b,'V9_T01_Low_Rock_Trail_NS10_4x4')
def deck():
 clean();b=mkbase(3,3)
 add(b,roundbox('raised receiving deck',62.75,62.75,6.1,20,125.5,125.5,3.75))
 for x in (41.75,83.75):
  for y in (41.75,83.75):
   subtract(b,socket(x,y,15.3))
 save(b,'V9_D01_Raised_Deck_3x3_Top_2x2')
def accent(name,w,d,height,seed,grid):
 clean();rng=random.Random(seed)
 rs=[(rng.uniform(w*.25,w*.75),rng.uniform(d*.25,d*.75),rng.uniform(w*.22,w*.37),rng.uniform(d*.20,d*.35),rng.uniform(height*.7,height),rng.uniform(-1,1)) for _ in range(4)]
 def surface(x,y):
  h=max(stone_profile(x,y,r) for r in rs)
  return (10 if grid else 4.5)+smooth(min(x,y,w-x,d-y)/5)*(h+.7+fb(x,y,seed))
 if grid:
  b=mkbase(1,1);add(b,hf(name,w,d,surface,step=1.35))
 else:
  b=hf(name,w,d,surface,bot=0,step=1.1)
  for x in (w/2-7,w/2+7):subtract(b,cyl('pin recess',x,d/2,1.7,2.15,3.8))
 save(b,name)
def coupon():
 clean();b=roundbox('fit coupon',30,12,0,7,60,24,2)
 for x,d in zip((10,30,50),(4.15,4.30,4.45)):
  subtract(b,cyl('fit',x,12,5,d/2,4.4))
 save(b,'V9_P01_Pin_Fit_Coupon_4p15_4p30_4p45')
 clean();b=cyl('double-ended pin',0,0,4,2,8)
 # Flat bottom, tapered tips for insertion, print upright.
 # The central 6 mm is 4 mm nominal diameter; 0.5 mm bevels.
 bpy.data.objects.remove(b,do_unlink=True)
 bpy.ops.mesh.primitive_cone_add(vertices=48,radius1=1.75,radius2=2,depth=.5,location=(0,0,.25));b=bpy.context.object
 add(b,cyl('pin shank',0,0,4,2,7.02))
 bpy.ops.mesh.primitive_cone_add(vertices=48,radius1=2,radius2=1.75,depth=.5,location=(0,0,7.75));add(b,bpy.context.object)
 save(b,'V9_P02_Locating_Pin_4x8_Print2')
def carrier():
 clean()
 b=roundbox('anchor carrier',0,0,0,6.5,168,168,4)
 # Lightweight web, aligned with 42 mm rails. 12mm nominal web width; solid corner cells.
 holes=[roundbox('open window',x,y,-1,7.5,30,30,2)
        for x in (-63,-21,21,63) for y in (-63,-21,21,63)
        if not (abs(x)==63 and abs(y)==63)]
 subtract(b,joined(holes))
 # 7.4 mm across-flats nut capture, underside open, board retains nuts.
 for x in (-67.75,67.75):
  for y in (-67.75,67.75):
   bpy.ops.mesh.primitive_cylinder_add(vertices=6,radius=7.4/math.sqrt(3),depth=4.2,location=(x,y,1.4),rotation=(0,0,math.pi/6))
   subtract(b,bpy.context.object)
   subtract(b,cyl('M4 through',x,y,4.6,2.25,5))
 for x in (-42,42):
  for y in (-42,42):subtract(b,cyl('wood screw clearance',x,y,3.25,1.85,9))
 save(b,'V9_A01_Anchor_Subplate_4x4_M4')
def socket_coupon():
 clean()
 b=roundbox('small fit coupon',26,26,0,15,52,52,3)
 subtract(b,socket(26,26,10.35))
 save(b,'V9_P03_Gridfinity_Pocket_Fit_Coupon')
if os.environ.get('V9_SOCKET_ONLY')=='1':socket_coupon()
elif os.environ.get('V9_CARRIER_ONLY')=='1':carrier()
else:
 terrain();deck();accent('V9_F01_Gridfinity_Shale_1x1',41.5,41.5,12,33,True)
 accent('V9_F02_Pin_Rock_Cluster',30,28,10,84,False)
 coupon();carrier();socket_coupon()
