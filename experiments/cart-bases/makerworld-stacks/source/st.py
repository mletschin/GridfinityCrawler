import sys;sys.path[:0]=['/tmp/w/mws','/home/user/gridfinitycrawler/source']
from look import P
from course import save
import manifold3d as m3,numpy as np
from collections import Counter
A=m3.OpType.Add;G=.2;M=m3.Manifold
T=P('/tmp/w/mw/top/US_General_4_drawer_top.3mf');F=P('/tmp/w/mw/full/US_General_4_drawer_full.3mf')
def nz(m):b=m.bounding_box();return m.translate((-b[0],-b[1],-b[2]))
n=nz;r=lambda m:nz(m.rotate((0,0,180)));fx=lambda m:nz(m.rotate((0,180,0)));fy=lambda m:nz(m.rotate((180,0,0)))
w=lambda m:m.bounding_box()[3]
def right(ms):W=w(ms[0]);return [(m,W-w(m)) for m in ms]
B=right([r(F[3]),fx(F[2]),fy(F[5]),fy(F[5])]);x3=183.2-15.2-126
S=dict(Main_Tray_1_of_2=[(n(T[1]),0),(fx(T[2]),0),(fy(T[4]),0)],Main_Tray_2_of_2=[(n(T[0]),0),(fy(T[3]),0),(fy(T[5]),0)],
 Wide_Drawers_1_of_3=[(n(F[2]),0),(fy(F[3]),0),(fx(F[4]),0),(fx(F[4]),0),(fy(F[7]),15.2),(fy(F[7]),15.2)],Wide_Drawers_2_of_3=B+[(fx(F[6]),x3)]*2,Wide_Drawers_3_of_3=[(n(F[0]),0),(fy(F[1]),0),(fx(F[0]),0),(fy(F[1]),0)])
out='/tmp/w/mws/out/';import os;os.makedirs(out,exist_ok=True)
sel=sys.argv[1]
q=[m.translate((x,0,k*(4+G))) for k,(m,x) in enumerate(S[sel])];H=len(q)*(4+G)-G
b0=q[0].bounding_box();ribs=sorted((round(p[:,0].min(),1),round(p[:,0].max(),1)) for p in (q[-1].slice(H-3.9 if 0 else (len(q)-1)*(4+G)+3.9)^m3.CrossSection.square((400,.2)).translate((0,110))).to_polygons())
px=(ribs[1][1]+ribs[2][0])/2;py=110-0
# loose post in an opening, away from every piece
for py in np.arange(60,150,2.):
    post=M.cylinder(H,6,6,64).translate((px,py,0))
    if max((post.scale((1,1,1))^m).volume() for m in q)<1e-6 and max((M.cylinder(H,8,8,32).translate((px,py,0))^m).volume() for m in q)<1e-6:break
else:raise SystemExit('no post spot')
m=M.batch_boolean(q+[post],A);save(m,out+sel+'.stl');b=m.bounding_box();print(sel,np.round(b[3:],1),'bodies',len(m.decompose()),'of',len(q)+1,'g',round(m.volume()*1.27e-3))
for k in range(len(q)):
    z0=k*(4+G);R=Counter();worst=0;wh=None
    for j in range(20):
        z=z0+.1+.2*j
        if j==0:
            if k==0:continue
            pv=q[k-1].slice(z0-G-.02)
        else:pv=q[k].slice(z-.2)
        u=(q[k].slice(z)-pv.offset(.24)).offset(-.02).offset(.02)
        for c in u.decompose():
            bb=c.bounds();L=max(bb[2]-bb[0],bb[3]-bb[1]);wd=min(bb[2]-bb[0],bb[3]-bb[1])
            if c.area()>.3:R[(round(.2*j,1),round(L),round(wd,1))]+=1
    print('  level',k+1,'unsupported pieces (height, length, width): count',dict(R.most_common(6)))
