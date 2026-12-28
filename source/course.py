"""Adventure Now crawler course: original terrain on the open (MIT) Gridfinity grid. All mm.
Rule that makes it modular: every piece meets its neighbours at the same edge height (EDGE)."""
import numpy as np, manifold3d as m3, struct, sys, json
from manifold3d import Manifold as M, CrossSection as C
P=42.0; EDGE=10.0; STEP=.8
def rrect(w,h,r): return C.square((w-2*r,h-2*r),True).offset(r,m3.JoinType.Round,2,48)
def frust(a,ra,b,rb,z0,z1):
    # convex rounded square loft
    return M.batch_hull([rrect(a,a,ra).extrude(.001).translate((0,0,z0)),rrect(b,b,rb).extrude(.001).translate((0,0,z1-.001))])
def foot(mag=True):
    f=frust(35.6,.8,37.2,1.6,0,.8)+frust(37.2,1.6,37.2,1.6,.799,2.6)+frust(37.2,1.6,41.5,3.75,2.599,4.75)
    if mag:
        for x in(-13,13):
            for y in(-13,13): f-=M.cylinder(2.4,3.25,3.25,32).translate((x,y,-.001))
    return f
def hole():
    return frust(36.3-.002,1.15,37.7,1.85,0,.7)+frust(37.7,1.85,37.7,1.85,.699,2.5)+frust(37.7,1.85,42,4,2.499,4.65)+rrect(42,42,4).extrude(1).translate((0,0,4.649))+rrect(36.3,36.3,1.15).extrude(1.01).translate((0,0,-1))
def cells(nx,ny): return [((i-(nx-1)/2)*P,(j-(ny-1)/2)*P) for i in range(nx) for j in range(ny)]
def base(nx,ny):
    b=rrect(nx*P,ny*P,4).extrude(4.65); h=hole()
    return b-M.batch_boolean([h.translate((x,y,0)) for x,y in cells(nx,ny)],m3.OpType.Add)
# --- noise
def vnoise(X,Y,s,seed):
    r=np.random.default_rng(seed).random((80,80)); u,v=X/s+37.3,Y/s+37.3; i,j=np.floor(u).astype(int)%79,np.floor(v).astype(int)%79; a,b=u-np.floor(u),v-np.floor(v); a,b=a*a*(3-2*a),b*b*(3-2*b)
    return (r[i,j]*(1-a)+r[i+1,j]*a)*(1-b)+(r[i,j+1]*(1-a)+r[i+1,j+1]*a)*b*1.0
def fbm(X,Y,s,seed,o=4): return sum(vnoise(X,Y,s/2**k,seed+k)*.5**k for k in range(o))/sum(.5**k for k in range(o))-.5
def facet(X,Y,s,seed,tilt):
    """broken-stone look: each random cell is its own tilted flat face"""
    r=np.random.default_rng(seed); n=int((max(np.ptp(X),np.ptp(Y))+4*s)/s); g=np.stack(np.meshgrid(np.arange(n),np.arange(n)),-1).reshape(-1,2)*s-n*s/2+r.uniform(-.45,.45,(n*n,2))*s
    wx,wy=X+4*fbm(X,Y,18,seed+9),Y+4*fbm(X,Y,18,seed+11); best=np.full(X.shape,1e9); k=np.zeros(X.shape,int)
    for q,(a,b) in enumerate(g):
        d=(wx-a)**2+(wy-b)**2; w=d<best; best[w]=d[w]; k[w]=q
    t=r.uniform(-tilt,tilt,(len(g),2)); o=r.uniform(-1,1,len(g))
    return t[k,0]*(X-g[k,0])+t[k,1]*(Y-g[k,1]), o[k]
def gravel(X,Y,seed):
    Z=1.1*fbm(X,Y,7,seed,3)+1.6*fbm(X,Y,30,seed+20,2); r=np.random.default_rng(seed+500)
    for _ in range(int(np.ptp(X)*np.ptp(Y)/190)):
        x,y=r.uniform(X.min(),X.max()),r.uniform(Y.min(),Y.max()); a,b=r.uniform(1.6,3.6,2); d=((X-x)/a)**2+((Y-y)/b)**2; Z=np.maximum(Z,np.where(d<1,Z.mean()+min(a,b)*.75*np.sqrt(np.maximum(1-d,0)),-9))
    return Z
def rockat(X,Y,x,y,rx,ry,h,rot,seed):
    c,s=np.cos(rot),np.sin(rot); u,v=((X-x)*c+(Y-y)*s)/rx,(-(X-x)*s+(Y-y)*c)/ry; d=(abs(u)**2.6+abs(v)**2.6)**(1/2.6); f,o=facet(X,Y,rx*.75,seed,.42)
    return h*(1-np.clip(d,0,1.3)**3.2)+f+o*h*.13
def piece(nx,ny,fn):
    W,H=nx*P,ny*P; xs=np.arange(-W/2-1,W/2+1+STEP,STEP); ys=np.arange(-H/2-1,H/2+1+STEP,STEP); X,Y=np.meshgrid(xs,ys,indexing='ij')
    Z=fn(X,Y,W,H); e=np.minimum(W/2-.25-abs(X),H/2-.25-abs(Y)); t=np.clip(e/9,0,1); t=t*t*(3-2*t); Z=EDGE+np.maximum(Z,-2.6)*t
    a,b=X.shape; top=np.stack([X,Y,Z],-1).reshape(-1,3); bot=top.copy(); bot[:,2]=4.2; V=np.vstack([top,bot]); n=a*b; I=np.arange(n).reshape(a,b)
    q=lambda A,B,Cc,D:np.concatenate([np.stack([A,B,Cc],-1).reshape(-1,3),np.stack([A,Cc,D],-1).reshape(-1,3)])
    T=q(I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]); F=[T,T[:,::-1]+n]
    for L in(I[:,0],I[-1,:],I[::-1,-1],I[0,::-1]): F.append(q(L[:-1]+n,L[1:]+n,L[1:],L[:-1]))
    blk=M(m3.Mesh(V.astype('f4'),np.concatenate(F).astype('u4'))); assert blk.status()==m3.Error.NoError,blk.status()
    body=blk^rrect(W-.5,H-.5,3.75).extrude(200).translate((0,0,4.75-.02))
    ft=foot(); return body+M.batch_boolean([ft.translate((x,y,0)) for x,y in cells(nx,ny)],m3.OpType.Add)
def trail(X,Y,W,H): return gravel(X,Y,3)*1.3
def hill(X,Y,W,H):
    a=np.arctan2(Y,X); r=np.hypot(X,Y); R=78*(1+.10*np.cos(2*a+.6)+.07*np.cos(3*a)); d=np.clip(r/R,0,1); h=46*(1-d**1.55)
    f,o=facet(X,Y,26,41,.42); f2,o2=facet(X,Y,11,77,.22); k=np.clip(h/14,0,1)
    ter=9*np.floor(h/9)+9*np.clip((h/9-np.floor(h/9))*2.2,0,1); front=np.exp(-((a+np.pi/2)/.45)**2)  # smoother main line up the -Y face
    return h*(.35+.55*front)+ter*(.65-.55*front)+(f+o*3.6)*k*(1-.55*front)+(f2+o2*.8)*k+gravel(X,Y,5)
def garden(X,Y,W,H):
    Z=gravel(X,Y,8)
    for i,(x,y,a,b,h,r) in enumerate([(-20,-52,17,13,13,.4),(19,-40,15,18,10,1.2),(-3,-16,16,12,15,2.2),(-24,8,13,16,10,.1),(21,12,17,13,14,.8),(-6,36,15,17,12,1.7),(22,54,14,12,9,.3),(-24,58,12,14,11,1)]): Z=np.maximum(Z,rockat(X,Y,x,y,a,b,h,r,100+i))
    return Z
def logs(X,Y,W,H):
    Z=gravel(X,Y,12)
    for i,(y,r,up,ang) in enumerate([(-46,10,1,.07),(-14,11.5,2,-.06),(18,10.5,1,.10),(49,11,0,-.04)]):
        u=(Y-y)*np.cos(ang)-X*np.sin(ang); v=X; rr=r+.5*np.sin(v/13+i); bark=.55*np.sin(u*2.1+3*fbm(v,u*3,22,30+i))+.5*fbm(v*.3,u*3,6,50+i,2)
        Z=np.maximum(Z,np.where((abs(u)<rr)&(abs(v)<34-1.5*(i%2)),np.sqrt(np.maximum(rr**2-u**2,0))+up-1+bark,-9))
    return Z
def steps(X,Y,W,H):
    f,o=facet(X,Y,26,205,.07); f2,o2=facet(X,Y,9,215,.10); y=Y+5*fbm(X,Y,30,210)*2+4*np.sin(X/17); lv=np.zeros(X.shape)
    for p,h in((-58,9),(-31,9),(-4,9)): lv+=h*np.clip((y-p)/3.2,0,1)
    down=27*np.clip((64-y)/40,0,1); return np.minimum(lv,down)+(f+o*.8+f2+o2*.5)*np.clip(lv/6,.2,1)+gravel(X,Y,15)*.7
def save(m,p):
    g=m.to_mesh(); t=np.asarray(g.vert_properties)[:,:3][np.asarray(g.tri_verts)]; t=t-[0,0,t[...,2].min()]; n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-12
    D=np.zeros(len(t),np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')])); D['n']=n; D['v']=t
    with open(p,'wb') as f: f.write(b'\0'*80+struct.pack('<I',len(t))); D.tofile(f)
PARTS={'Base_4x4':lambda:base(4,4),'Trail_2x2':lambda:piece(2,2,trail),'Boulder_Hill_4x4':lambda:piece(4,4,hill),'Rock_Garden_2x4':lambda:piece(2,4,garden),'Log_Crossing_2x4':lambda:piece(2,4,logs),'Ledge_Steps_2x4':lambda:piece(2,4,steps),'Fit_Test_Base_1x1':lambda:base(1,1),'Fit_Test_Foot_1x1':lambda:rrect(41.5,41.5,3.75).extrude(3.25).translate((0,0,4.74))+foot()}
if __name__=='__main__':
    B=base(4,4); R={}
    for n,f in PARTS.items():
        m=f(); assert m.status()==m3.Error.NoError; bb=m.bounding_box(); vol=m.volume()/1000; sh=min(vol,m.surface_area()*1.0/1000); g=1.24*(sh+.12*(vol-sh)); comps=len(m.decompose())
        clash='' 
        if 'Base' not in n:
            off=0 if n[-1]=='4' and '4x4' in n else P if n.endswith('2x4') else P
            q=m.translate((-P if '2x' in n else (-1.5*P if '1x1' in n else 0),(-P if '2x2' in n else (-1.5*P if '1x1' in n else 0)),0)); clash=(q^B).volume()
        R[n]=dict(size=[round(bb[k+3]-bb[k],1) for k in range(3)],est_g=round(g),solids=comps,overlap_with_base_mm3=clash if clash=='' else round(clash,3)); save(m,f'STL/{n}.stl'); print(n,R[n],m.num_tri())
    json.dump(R,open('parts.json','w'),indent=1)
