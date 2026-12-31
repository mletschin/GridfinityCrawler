"""Log parking shelf for one 1/24-1/30 size RC truck, hung on the cart rim. Original design. mm.
Assembly axes: x along the rim, y=0 outer face of the wall (+y away from the cart), z=0 top of the rim.
python generate_parking.py  -> STLs in ../STLs"""
import os,math,numpy as np,manifold3d as m3,trimesh
from shapely.geometry import Polygon,LineString,box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
M=m3.Manifold;A=m3.OpType.Add;OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','STLs')
L,Y0,Y1,ZB,T,BX=176.,8.,106.,3.,12.,55.            # deck length, inner/outer edge, underside, bracket thickness, bracket spacing +/-
SLOTS=(12,14,16,18,20)                             # rim widths the brackets come in; each has .8 extra
def save(m,n):
    q=m.to_mesh();t=trimesh.Trimesh(np.array(q.vert_properties)[:,:3],np.array(q.tri_verts),process=False);t.export(f'{OUT}/{n}.stl');print(n,t.extents.round(1),'watertight',t.is_watertight,'bodies',len(m.decompose()));return m
def ext(p,h):
    ps=[p] if p.geom_type=='Polygon' else list(p.geoms)
    return M.batch_boolean([m3.CrossSection([np.array(r.coords)[:-1] for r in (lambda o:(o.exterior,*o.interiors))(orient(g))]).extrude(h) for g in ps],A)
def log(r,ln,seed,st=.9):                          # bark covered log along +y from 0, axis at origin
    g=np.random.default_rng(seed);na=int(2*math.pi*r/st);ny=int(ln/st)+1;a=np.linspace(0,2*math.pi,na,endpoint=False);y=np.linspace(0,ln,ny);AA,YY=np.meshgrid(a,y)
    d=np.zeros_like(AA)
    for k in range(9):                             # long furrows that wander along the grain
        f=int(g.integers(5,15));d+=np.sin(f*AA+g.uniform(0,6.3)+.9*np.sin(YY*g.uniform(.03,.09)+g.uniform(0,6.3)))*g.uniform(.06,.15)
    d+=.35*np.sin(YY*.045+g.uniform(0,6.3))
    for _ in range(2):                             # knots
        ka,ky=g.uniform(.6,2.5),g.uniform(12,ln-12);q=((np.angle(np.exp(1j*(AA-ka)))*r)/3.2)**2+((YY-ky)/4.2)**2;d+=.9*np.exp(-q)-.8*np.exp(-q*7)
    R=r+np.clip(d,-1,1.1);R[[0,-1]]-=.5;bend=np.sin(YY/ln*math.pi)*g.uniform(-.5,.5)
    V=np.stack([R*np.cos(AA)+bend,YY,R*np.sin(AA)],-1).reshape(-1,3);V=np.vstack([V,[0,0,0],[0,ln,0]]);c0,c1=len(V)-2,len(V)-1
    i=np.arange(ny-1)[:,None]*na;j=np.arange(na);k=(j+1)%na;p,q,s,t=(i+j).ravel(),(i+k).ravel(),(i+na+j).ravel(),(i+na+k).ravel()
    F=np.vstack([np.c_[p,s,q],np.c_[q,s,t],np.c_[np.full(na,c0),j,k],np.c_[np.full(na,c1),(ny-1)*na+k,(ny-1)*na+j]])
    m=M(m3.Mesh(V.astype('f4'),F.astype('u4')));assert m.status()==m3.Error.NoError
    if m.volume()<0:m=M(m3.Mesh(V.astype('f4'),F[:,::-1].astype('u4')))
    rings=[]
    for rr in np.arange(1.6,r-1.6,1.9):            # growth rings cut in the outer end
        o=[g.uniform(-.3,.3) for _ in'xy'];rings.append((M.cylinder(2,rr+.35,-1,48)-M.cylinder(2,rr-.35,-1,48)).translate((*o,-1.3)).rotate((90,0,0)).translate((0,ln,0)))
    return m-M.batch_boolean(rings,A)
def arm_zone(g):return box(14-g,ZB-1,90+g,8+g)     # raised tongue that locks into the deck
def deck():
    r=np.random.default_rng(11);n=11;R=9.5;ri=(L-4*R+2)/(2*n)+.75;xs=[-L/2+R+.4]+[(-L/2+2*R-.6)+(L-4*R+1.2)*(i+.5)/n for i in range(n)]+[L/2-R-.4];P=[]
    for i,x in enumerate(xs):
        rad=R if i in(0,n+1) else ri+r.uniform(-.35,.35);a=0 if i%3 else r.uniform(0,1.5);b=r.uniform(0,5.5)
        P.append(log(rad,Y1-Y0-b-a,20+i).translate((x,Y0+a,ZB+rad*.72)))
    P.append(ext(box(-L/2+6,Y0+2,L/2-6,Y1-9),8.6).translate((0,0,ZB)))                      # hidden slab that joins them
    P.append(log(5.2,L-34,77).rotate((0,0,-90)).translate((-(L-34)/2,Y1-9.5,ZB+15.6)))      # curb on the open side
    d=M.batch_boolean(P,A).trim_by_plane((0,0,1),ZB)
    for s in(-1,1):
        q=arm_zone(.3).bounds;d-=M.cube((T+.6,q[2]-q[0],8.3-ZB+1)).translate((s*BX-T/2-.3,q[0],ZB-1))
        d-=M.cylinder(5.5,1.3,-1,24).translate((s*BX,84,8))                                 # pilot for an M3 screw
    return d
def bracket(s):
    s=s+.8;rnd=lambda p,o,i:p.buffer(-o).buffer(o+i).buffer(-i)
    p=unary_union([box(-s-6,0,7,8),box(-s-6,-20,-s,8),box(0,-72,9,8),box(0,-6,94,ZB),box(14,-6,90,8),LineString([(5,-62),(78,-2)]).buffer(5.5)]).intersection(box(-99,-72,94,8)).difference(box(-s,-99,0,0))
    p=p.buffer(2.5).buffer(-2.5).difference(box(-s,-60,0,0)).union(box(0,-72,9,-1))
    p=p.difference(box(7,ZB,14,30)).difference(box(90,ZB,99,30))
    b=ext(p,T);b=b-(M.cylinder(40,1.7,-1,24).rotate((-90,0,0)).translate((84,-20,T/2)))      # screw up into the deck
    b=b-M.cylinder(14,1.35,-1,24).rotate((0,90,0)).translate((-1,-67,T/2))                   # levelling screw through the foot
    return b                                                                                # lies on its side: x=y_asm, y=z_asm
place=lambda b,x:b.rotate((90,0,90)).translate((x-T/2,0,0))
def label(t,size,h):
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.object.text_add();o=bpy.context.object;o.data.body=t;o.data.font=bpy.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf');o.data.size=size;o.data.extrude=h;o.data.align_x='CENTER';o.data.align_y='CENTER';bpy.ops.object.convert(target='MESH');me=o.data;me.calc_loop_triangles();q=trimesh.Trimesh([v.co[:] for v in me.vertices],[f.vertices[:] for f in me.loop_triangles]);q.merge_vertices();trimesh.repair.fix_normals(q);return M(m3.Mesh(q.vertices.astype('f4'),q.faces.astype('u4')))
def gauge():
    x=5;cuts=[];lab=[]
    for s in SLOTS:cuts.append(box(x,-1,x+s+.8,22));lab.append((x+s/2,s));x+=s+.8+6
    p=box(0,0,x-1,36).difference(unary_union(cuts)).buffer(-.6).buffer(.6);g=ext(p,5)
    for q,s in lab:g+=label(str(s),9,.5).translate((q,29,5.3))
    return g
if __name__=='__main__':
    save(deck().translate((0,-(Y0+Y1)/2,-ZB)),'Log_Shelf_Deck');save(gauge(),'Rim_Gauge')
    for s in SLOTS:
        b=bracket(s);save(b+b.rotate((0,0,180)).translate((76,-99,0)),f'Log_Shelf_Brackets_{s}mm_Pair')
