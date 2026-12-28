import sys,numpy as np,struct
s=open('/tmp/v7chk.py').read(); exec(s[:s.index("H={os")])
S,C_,UP=167.5,83.75,15.0
sm=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1))
def prog(t):
    q=np.clip((t-.035)/.93,0,1); m=.12; return np.where(q<m,q*q/(2*m)/(1-m),np.where(q>1-m,1-(1-q)**2/(2*m)/(1-m),(q-m/2)/(1-m)))
def off(x,y):   # x,y in the south->east frame of the A1 tile
    r=np.hypot(S-x,y); t=np.arctan2(y,S-x)/(np.pi/2); return UP*(.5+(prog(t)-.5)*sm(r/22))
def lift(t,a4):
    v=t.reshape(-1,3).copy(); x,y,z=v.T; o=off(S-x if a4 else x,y)
    if a4: w=(1-sm((x-23)/17))*sm((62-abs(y-C_))/7); w=np.where((x<16)&(abs(y-C_)<50),1,w); o=o+(UP-o)*w
    v[:,2]=np.where(z>6.6,z+o,z); return v.reshape(-1,3,3)
def wr(t,p):
    n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-12; d=np.zeros(len(t),D); d['n']=n; d['v']=t
    with open(p,'wb') as f: f.write(b'\0'*80+struct.pack('<I',len(t))); d.tofile(f)
O='/tmp/v8/STLs/'
import shutil
for p in glob.glob(V+'*.stl'):
    if not any(k in p for k in('A1_','A4_','Post','Teeter')): shutil.copy(p,O+os.path.basename(p))
wr(lift(rd(V+'V7_A1_Switchback_Rock_Climb_S52_E94.stl'),False),O+'V8_A1_Switchback_Rock_Climb_S52_E109.stl')
wr(lift(rd(V+'V7_A4_Ledge_Descent_W94_S52.stl'),True),O+'V8_A4_Ledge_Descent_W109_S52.stl')
t=rd(V+'V7_A2_Roof_Post_70mm_Print4.stl'); t[...,2]=np.where(t[...,2]>35.5,t[...,2]+UP,t[...,2]); wr(t,O+'V8_A2_Roof_Post_85mm_Print4.stl')
for p in sorted(glob.glob(O+'V8*')):
    t=rd(p); v,i=np.unique(t.reshape(-1,3).astype('f4'),axis=0,return_inverse=True); f=i.reshape(-1,3); e=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1); k=np.unique(e,axis=0,return_counts=True)[1]; m=m3.Manifold(m3.Mesh(v,f.astype('u4')))
    print(os.path.basename(p),m.status(),'odd edges',int((k%2).sum()),'solids',len(m.decompose()),'overlap w/ base',round((m.translate((-83.75,-83.75,0))^c.base(4,4)).volume(),1) if 'Post' not in p else '',(t.reshape(-1,3).max(0)-t.reshape(-1,3).min(0)).round(1))
a=hmap(rd(O+'V8_A1_Switchback_Rock_Climb_S52_E109.stl')); b=hmap(rd(O+'V8_A4_Ledge_Descent_W109_S52.stl'))
print('A1 front/right mid edge',a[84,2],a[-3,84],'| A4 seat',np.ptp(b[2:20,40:128]).round(2),np.median(b[2:20,40:128]),'front',b[84,2])
# truck clearance: axle track + tyre, whole truck envelope 72 wide, 71 tall, on 99 mm wheelbase
exec(s[s.index("H={os"):s.index("B=c.base(4,4)")].replace('print(sorted(H));','')); exec(s[s.index("def wheel"):s.index("C=84\n")].replace("WB,TR=80,54","WB,TR=99,54")); C=84
exec(s[s.index("arc=lambda"):s.index("path('B2")])
path('under roof, V7 / then +15',arc(336,168,180,90),80); path('under bridge, V7',arc(336,168,90,0),84); path('under roof, raised',arc(336,168,180,90),95); path('under bridge, raised',arc(336,168,90,0),99)
