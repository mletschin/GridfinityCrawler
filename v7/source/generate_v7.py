import os,sys,math,random
from pathlib import Path
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
from grid_tools import *
ROOT=P.parent
OUT=ROOT/'STLs'
S=167.5; C=S/2
def save7(o,name):
 r=check(o)
 print(name,r,flush=True)
 if r[2]<0:
  bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.reverse_faces(bm,faces=list(bm.faces));bm.to_mesh(o.data);bm.free();r=check(o)
 assert r[0]==0 and r[1]==1 and abs(r[2])>0
 export(o,OUT/(name+'.stl'))
def cube(name,x,y,z,dx,dy,dz):
 bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.name=name;o.dimensions=(dx,dy,dz);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return o
def fastcut(o,holes):
 if holes:applybool(o,joined(holes),'DIFFERENCE')
def schist(x,y,seed):
 # Angular asymmetrical broad shale shelves: rotated polygons with bevelled
 # tops, irregular stepped strata, plus displaced small scale surface grain.
 # Each ridge is individually placed rather than a repeated noise texture.
 h=0
 for cx,cy,rx,ry,z,a in seed:
  u=(x-cx)*cos(a)+(y-cy)*sin(a);v=-(x-cx)*sin(a)+(y-cy)*cos(a)
  d=max(abs(u)/rx,abs(v)/ry,abs(u*.77/rx+v*.65/ry),abs(u*.4/rx-v*.85/ry))
  d+=.10*n(x,y,z,.14)+.04*n(x,y,z,.35)
  q=max(0,min(1,(1.10-d)/.44))
  h0=z*q
  stair=3.2*(math.floor(h0/3.2)+smooth((h0/3.2%1-.19)/.52))
  h=max(h,.35*h0+.65*stair)
 return h
def seeds(code,scale=1):
 rng=random.Random(code)
 return [(rng.uniform(10,157),rng.uniform(10,157),rng.uniform(12,29),rng.uniform(8,23),rng.uniform(6,22)*scale,rng.uniform(-1.15,1.15)) for i in range(19)]
def fade_all(x,y,k=13):
 return smooth(min(x,y,S-x,S-y)/k)
def roll(t):
 # Mostly constant grade with short eased ends.
 return progress(t)
def corner(x,y,z0,z1,rockset,camber=0,rough=1):
 # south -> east. Keep all edge seams exact and 100mm wide.
 r=math.hypot(S-x,y); t=math.atan2(y,S-x)/(pi/2)
 base=z0+(z1-z0)*roll(t)
 base=(z0+z1)/2+(base-(z0+z1)/2)*smooth(r/22)
 f=fade_all(x,y)
 side=smooth((abs(r-C)-40)/20)
 slab=schist(x,y,rockset)
 # on-line ledges 5-18 mm, off-line formations taller
 cross=max(-1,min(1,(r-C)/47))
 z=base+f*(rough*(.74*slab+2.0*fb(x,y,code_salt))+side*(5+.45*slab)+camber*cross*sin(pi*t))
 # clear level 100 mm portal at south and east, exact height even over shoulder
 ps=smooth(y/10);pe=smooth((S-x)/10)
 z=z0+(z-z0)*ps
 z=z1+(z-z1)*pe if y>14 else z
 return max(8.5,z)
code_salt=76
postloc=[(16,16),(S-16,16),(16,S-16),(S-16,S-16)]
def terrain7(name,f,cutters=None):
 if (OUT/(name+'.stl')).exists():return
 clean();b=mkbase(4,4)
 h=hf(name,S,S,f,step=1.65);applybool(b,h,'UNION')
 if cutters:fastcut(b,cutters())
 save7(b,name)
def blend(a,b,t):return a+(b-a)*t
# actual coordinates for all files: +X east, +Y north, no rotation needed.
s1=seeds(101); s2=seeds(202); s3=seeds(303);s4=seeds(404)
# B1: east L -> north M. 42 rise. Off-camber slab and staggered shelves.
terrain7('V7_B1_OffCamber_Climb_E10_N52',lambda x,y:corner(y,S-x,10,52,s1,8,.85))
# A1: south M -> east H. 42 rise; stronger sharply broken ledges.
terrain7('V7_A1_Switchback_Rock_Climb_S52_E94',lambda x,y:corner(x,y,52,94,s2,5,.95))
# A4: west H -> south M. bridge seat for original mesh / rigid replacement.
def seat_w(x,y,z):
 # flat 84 mm seat; 10 mm rigid deck or 11.5 mesh meets nominal H94
 wgt=(1-smooth((x-23)/17))*smooth((62-abs(y-C))/7)
 return blend(z,84,wgt)
def a4(x,y):return seat_w(x,y,corner(S-x,y,52,94,s3,-4,1.05))
def bridge_pilot():
 return [cyl('insert pilot',12,C+i,80,2.55,12) for i in [-40,0,40]]
terrain7('V7_A4_Ledge_Descent_W94_S52',a4,bridge_pilot)
# B4: north M -> west L. 
terrain7('V7_B4_Staggered_Descent_N52_W10',lambda x,y:corner(y,x,10,52,s4,-6,1.0))
# B2 and B3: E-W low with an N low branch, robust challenging dual-line surfaces.
def three(x,y,code):
 r=sets[code];f=fade_all(x,y,11)
 dz=schist(x,y,r)
 # Interleaved wheel shelves and deep cuts: two visibly different lines.
 ridges=7.5*sin((x+5)/16)**2*(.3+.7*sin((y+10)/19)**2)
 off=5.5*sin(x/19+y/17)*sin(y/12)
 shoulder=smooth((min(abs(y-C),abs(x-C))-44)/16)
 return max(9,10+f*(dz*.90+ridges+off+2*fb(x,y,code)+shoulder*7))
sets={71:seeds(71,1.0),72:seeds(72,1.2)}
terrain7('V7_B2_Articulation_Rock_Junction_EWN10',lambda x,y:three(x,y,71))
terrain7('V7_B3_Deep_Rut_Junction_EWN10',lambda x,y:three(x,y,72))
# A2 and A3 form lower crossover: S-E then W-S. The low-turn radius and
# height are conservative under the removable upper deck.
def under(x,y,flip=False):
 xx=S-x if flip else x
 r=math.hypot(S-xx,y);f=fade_all(x,y,13)
 shoulder=smooth((abs(r-C)-43)/17)
 z=10+f*(2.2*sin(xx*.15+y*.13)**2+1.3*fb(x,y,23)+shoulder*4)
 for px,py in postloc:
  z=blend(z,10,1-smooth((math.hypot(x-px,y-py)-15)/5))
 return max(9,z)
def posts_holes():return [cyl('mount',x,y,6,2.25,14) for x,y in postloc]
terrain7('V7_A2_Tunnel_Floor_SE10',lambda x,y:under(x,y),posts_holes)
terrain7('V7_A3_Bridge_Ravine_WS10',lambda x,y:under(x,y,True))
# A2 removable upper deck. Assembled underside z80, road z94, east seat z84.
# Four corner posts (70 mm high) lift roof from low floor z10.
if not (OUT/'V7_A2_Removable_Rock_Roof.stl').exists():
 clean()
 sr=seeds(88,.50)
 def roof(x,y):
  z=14+fade_all(x,y,10)*(.65*schist(x,y,sr)+1.4*fb(x,y,88))
  wgt=(1-smooth((S-x-23)/17))*smooth((62-abs(y-C))/7)
  z=blend(z,4,wgt)
  # Mount fastener pads sit at uniform z14.
  for px,py in postloc:z=blend(z,14,1-smooth((math.hypot(x-px,y-py)-12)/5))
  return z
 b=hf('roof',S,S,roof,bot=0,step=1.6)
 fastcut(b,[cyl('roof post',x,y,8,2.25,25) for x,y in postloc])
 fastcut(b,[cyl('bridge hole',S-12,C+i,3,2.25,15) for i in [-40,0,40]])
 save7(b,'V7_A2_Removable_Rock_Roof')
# Pillar height 70, 24 mm wide with through M4 rod and natural stone face.
if not (OUT/'V7_A2_Roof_Post_70mm_Print4.stl').exists():
 clean()
 profiles=[]
 for z,w in [(0,24),(2,24),(5,23),(13,25),(16,24),(24,23),(27,25),(35,24),(38,22),(46,25),(49,23),(58,24),(62,23),(68,24),(70,24)]:
  profiles.append((w,w,2,z))
 b=loft('post',profiles,0,0);fastcut(b,[cyl('rod',0,0,35,2.35,76)])
 save7(b,'V7_A2_Roof_Post_70mm_Print4')
# Rigid detachable bridge spans A3 over lower route. Hole spacing matches
# assembled anchor axes at global X323.5 and 516, transverse pitch 40.
if not (OUT/'V7_A3_Rigid_Slat_Bridge_210p5mm.stl').exists():
 clean()
 w,d=210.5,104.5
 def plank(x,y):
  # all continuous material; tread grooves rather than separate parts
  t=10-.9*(sin(pi*x/13)**16)
  if x<18 or x>w-18:t=10
  return t+2*smooth((abs(y-d/2)-48)/3)
 b=hf('bridge',w,d,plank,bot=0,step=1.2)
 fastcut(b,[cyl('bolt',x,d/2+i,5,2.25,16) for x in [9,w-9] for i in [-40,0,40]])
 save7(b,'V7_A3_Rigid_Slat_Bridge_210p5mm')
# Teeter alternative: replaces B3 and disables north shortcut at B3;
# original V6 deck/shaft design, widened base permitting 4x4 tile swap.
if not (OUT/'V7_B3_Optional_Teeter_Base_4x4.stl').exists():
 clean();b=mkbase(4,4)
 def teeter_floor(x,y):
  # center deck remains free to pivot, approach height z10 for each end
  shoulder=smooth((abs(x-C)-60)/12)
  return 7.5+2.5*(1-smooth(min(y,S-y)/17))+shoulder*(5+schist(x,y,sets[71])*.7)*fade_all(x,y)
 h=hf('floor',S,S,teeter_floor,step=1.6);applybool(b,h,'UNION')
 def cc(x,y,z,r,l):
  bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=l,location=(x,y,z),rotation=(0,pi/2,0));return bpy.context.object
 for x in [C-56,C+56]:
  applybool(b,cube('support',x,C,17,11,31,25),'UNION')
  applybool(b,cc(x,C,29,8,11),'UNION')
  fastcut(b,[cc(x,C,29,2.25,15)])
 save7(b,'V7_B3_Optional_Teeter_Base_4x4')
