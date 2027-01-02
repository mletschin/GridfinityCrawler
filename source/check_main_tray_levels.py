import sys,numpy as np,trimesh,manifold3d as m3
from pathlib import Path
R=str(Path(__file__).resolve().parents[1])+'/';X='experiments/x1-window-tile/STLs/'
def L(f):
    t=trimesh.load(R+f);t.merge_vertices();return m3.Manifold(m3.Mesh(t.vertices.astype('f4'),t.faces.astype('u4')))
def at(f,x,y,z=0): 
    m=L(f);b=m.bounding_box();return m.translate((x-b[0],y-b[1],z-b[2]))
g=.25
P={}
for f,i,j in(('v8/V7_B1_OffCamber_Climb_E10_N52',0,0),(X+'X3_B2_Rock_Junction_4x4_NESW10',1,0),('v8/V7_B3_Deep_Rut_Junction_EWN10',2,0),('v8/V7_B4_Staggered_Descent_N52_W10',3,0),('v8/V8_A1_Switchback_Rock_Climb_S52_E109',0,1),('v8/V7_A2_Tunnel_Floor_SE10',1,1),('v8/V7_A3_Bridge_Ravine_WS10',2,1),('v8/V8_A4_Ledge_Descent_W109_S52',3,1)): P[f]=at(f+'.stl',168*i+g,168*j+g)
P['roof']=at('v8/V7_A2_Removable_Rock_Roof.stl',168+g,168+g,95)
for k,(a,b) in enumerate(((16,16),(151.5,16),(16,151.5),(151.5,151.5))): P[f'post{k}']=at('v8/V8_A2_Roof_Post_85mm_Print4.stl',168+g+a-12.5,168+g+b-12.5,10)
bx,by=314.75,168+84-52.25
D='experiments/suspension-bridge/STLs/'
P['deck']=at(D+'Suspension_Bridge_Deck.stl',bx,by,99)
r=L(D+'Suspension_Bridge_Rope_Rail_Print2.stl').rotate((90,0,0))
b=r.bounding_box()
for k,y in enumerate((3.6,100.9)): P[f'rail{k}']=r.translate((bx,by+y+2.1,99.4-b[2]))
N=list(P)
for i,a in enumerate(N):
    for c in N[i+1:]:
        v=(P[a]^P[c]).volume()
        if v>5: print('overlap',a.split('/')[-1],'|',c.split('/')[-1],round(v))
# truck envelopes on the high line and the low line: 72 wide, straight sections
def env(x0,x1,y,z,w,h): return m3.Manifold.cube((x1-x0,w,h)).translate((x0,y-w/2,z))
A=m3.Manifold.batch_boolean(list(P.values()),m3.OpType.Add)
for w,h,n in((72,71,'Jeep'),(80,95,'Defender with cage')):
    print(n,'on bridge hits',round((A^env(330,500,252,111,w,h)).volume()),'mm3; on the low road under it',{hh:round((A^env(200,470,252,16,w,hh)).volume()) for hh in (h,)})
for h in(70,75,78,80,83): print('low road free height above z13',h,round((A^env(200,470,252,13.,72,h)).volume()))
