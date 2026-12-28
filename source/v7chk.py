import sys,numpy as np,glob,os
sys.path.insert(0,'/tmp/g'); import course as c, manifold3d as m3
D=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')])
rd=lambda p:np.fromfile(p,D,offset=84)['v'].astype('f8')
V='/tmp/v7/STLs/'
def hmap(t,N=168):  # top surface on 1 mm grid, by rasterising upward triangles
    n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); t=t[n[:,2]>1e-6]; H=np.full((N,N),-1.0)
    for a,b,cc in t:
        x0,x1=int(np.ceil(min(a[0],b[0],cc[0])-.5)),int(np.floor(max(a[0],b[0],cc[0])-.5)); y0,y1=int(np.ceil(min(a[1],b[1],cc[1])-.5)),int(np.floor(max(a[1],b[1],cc[1])-.5))
        x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,N-1),min(y1,N-1)
        if x1<x0 or y1<y0: continue
        X,Y=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5,indexing='ij'); d=(b[1]-cc[1])*(a[0]-cc[0])+(cc[0]-b[0])*(a[1]-cc[1])
        if abs(d)<1e-9: continue
        l=((b[1]-cc[1])*(X-cc[0])+(cc[0]-b[0])*(Y-cc[1]))/d; m=((cc[1]-a[1])*(X-cc[0])+(a[0]-cc[0])*(Y-cc[1]))/d; k=1-l-m; ok=(l>=-1e-6)&(m>=-1e-6)&(k>=-1e-6); z=l*a[2]+m*b[2]+k*cc[2]
        s=H[x0:x1+1,y0:y1+1]; s[ok]=np.maximum(s[ok],z[ok])
    return H
H={os.path.basename(p)[3:5]:hmap(rd(p)) for p in glob.glob(V+'*N10.stl')+glob.glob(V+'*N52*.stl')+glob.glob(V+'*_S*.stl')+glob.glob(V+'*W10*.stl')+glob.glob(V+'*WS10.stl')+glob.glob(V+'*S52.stl')+glob.glob(V+'*SE10.stl') if 'Roof' not in p and 'Rigid' not in p}
print(sorted(H)); 
B=c.base(4,4)
for p in sorted(glob.glob(V+'V7_[AB]?_*.stl')):
    if any(k in p for k in('Roof','Rigid')): continue
    t=rd(p); v,i=np.unique(t.reshape(-1,3).astype('f4'),axis=0,return_inverse=True); m=m3.Manifold(m3.Mesh(v,i.reshape(-1,3).astype('u4')))
    e=H.get(os.path.basename(p)[3:5]); s=''
    if e is not None: s=' edge heights L/R/F/B '+' '.join(f'{np.nanmin(q):.0f}-{np.nanmax(q):.0f}' for q in(e[2,8:-8],e[-4,8:-8],e[8:-8,2],e[8:-8,-4]))
    print(os.path.basename(p),m.status(),'overlap with my base',round((m.translate((-83.75,-83.75,0))^B).volume(),1),s)
r=rd(V+'V7_A2_Removable_Rock_Roof.stl'); print('roof underside flat at',r[...,2].min(),'+80')
def wheel(Hm,x,y,vx,vy,R=15,w=8):   # height of tyre centre sitting at x,y rolling along v
    best=-1
    for a in np.arange(-R+1,R,2):
        for b in(-w,-w/2,0,w/2,w):
            i,j=int(np.clip(x+a*vx-b*vy,0,Hm.shape[0]-1)),int(np.clip(y+a*vy+b*vx,0,Hm.shape[1]-1)); best=max(best,Hm[i,j]+np.sqrt(R*R-a*a))
    return best
G=np.vstack([np.hstack([H['B1'],H['A1']]),np.hstack([H['B2'],H['A2']]),np.hstack([H['B3'],H['A3']]),np.hstack([H['B4'],H['A4']])]); print(G.shape)
np.save('/tmp/v7G.npy',G)
WB,TR=80,54
def pose(x,y,vx,vy):
    z=[[wheel(G,x+s*WB/2*vx-q*TR/2*vy,y+s*WB/2*vy+q*TR/2*vx,vx,vy) for q in(-1,1)] for s in(-1,1)]; z=np.array(z); return z
def path(name,pts,ceil=None):
    P=[];
    for (a,b) in zip(pts[:-1],pts[1:]):
        L=np.hypot(b[0]-a[0],b[1]-a[1]); n=max(int(L/4),1); P+=[(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n,(b[0]-a[0])/L,(b[1]-a[1])/L) for k in range(n)]
    pi,ro,cl,jump,last=[],[],[],[],None
    for x,y,vx,vy in P:
        z=pose(x,y,vx,vy); pi.append(np.degrees(np.arctan((z[1].mean()-z[0].mean())/WB))); ro.append(np.degrees(np.arctan((z[:,1].mean()-z[:,0].mean())/TR)))
        axle=z.mean(); mid=max(G[int(np.clip(x+s*vx-q*vy,0,G.shape[0]-1)),int(np.clip(y+s*vy+q*vx,0,G.shape[1]-1))] for s in range(-20,21,5) for q in range(-10,11,5)); cl.append(axle-3-mid)
        if ceil: jump.append(ceil-(z.mean()-15))
        
    print(f'{name}: pitch {min(pi):.0f}..{max(pi):.0f}, roll {min(ro):.0f}..{max(ro):.0f}, least belly gap {min(cl):.0f} mm'+(f', least height above ground to ceiling {min(jump):.0f} mm' if ceil else ''))
C=84
arc=lambda cx,cy,a0,a1:[(cx+84*np.cos(t),cy+84*np.sin(t)) for t in np.linspace(np.radians(a0),np.radians(a1),12)]
path('B2 straight across',[(168+45,C),(336-45,C)]); path('B3 straight across',[(336+45,C),(504-45,C)])
path('B1 climb',arc(168,168,-90,-180)); path('A1 climb',arc(168,168,180,90)); path('A4 climb',arc(504,168,0,90)); path('B4 climb',arc(504,168,-90,0))
path('A2 under roof',arc(336,168,180,90),80); path('A3 under bridge',arc(336,168,90,0),84)
