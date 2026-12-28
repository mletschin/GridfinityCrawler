"""X2 boulder core: revised after X1 physical print review, mm.
Keeps X1 2x2 body, mounting hole and feet. No rock is permitted outside the
83.5 mm square, and all edges return to L10. Original X1 files unchanged.
Run from any directory with numpy, manifold3d and trimesh installed.
"""
from generate_x1 import *
import trimesh

NAME = "X2_Core_2x2_Fractured_Boulders"

# irregular weathered shale slabs: angled fractured shelves, varying faces,
# tops with broad folded ridges and scale-appropriate micro relief.
def shale(X, Y, cx, cy, a, b, h, angle, seed, dip):
    rng = np.random.default_rng(seed)
    u = ((X-cx)*np.cos(angle)+(Y-cy)*np.sin(angle))/a
    v = (-(X-cx)*np.sin(angle)+(Y-cy)*np.cos(angle))/b
    theta = np.arctan2(v,u)
    r = (np.abs(u)**2.8+np.abs(v)**2.8)**(1/2.8)
    r /= 1 + .13*np.cos(3*theta+rng.uniform(0,6)) + .08*np.sin(5*theta+rng.uniform(0,6)) + .04*np.cos(8*theta)
    # slope near perimeter; slope and broad irregular crown at centre.
    envelope = np.clip((1-r)/.38,0,1)
    crown = h*(1-.25*np.clip(r,0,1)) + dip*u + 1.4*np.sin(3.8*u+1.7*v+seed)
    crown += 1.1*np.sin(5.5*v-1.8*u) + 2.0*fbm(X,Y,9,seed,3)
    # two narrow broken bedding seams following a tilted, imperfect plane.
    q = v + .12*np.sin(4*u) + .08*np.sin(7*u+seed)
    bedding = .75*np.tanh((q+.45)*12)+.65*np.tanh((q-.1)*10)
    chip = np.clip(1-np.abs(u+.35*v-.1)/.23,0,1)*.9
    return np.maximum(0,envelope*(crown+bedding-chip))

def x2_height(X,Y):
    # Intentional asymmetric placements, low edges, and a small central
    # mounting well. Keep the low route and avoid the old overhanging lip.
    stones = [
        (-20,-21,19,14,10,.38,211,2.0),
        (19,-19,17,19,13,-.65,223,-2.4),
        (-20,19,15,19,14,.72,241,2.6),
        (19,19,15,12,8,-.2,257,-1.5),
        (-9,27,9,7,4,.3,269,1.0),
    ]
    z = np.maximum(gravel(X,Y,87)*.7,-.8)
    for s in stones:
        z = np.maximum(z,shale(X,Y,*s))
    # flatten near the mounting recess so the screw can be inserted.
    z *= ease((np.hypot(X,Y)-4.2)/6)
    edge = np.minimum(P-.25-np.abs(X),P-.25-np.abs(Y))
    return EDGE + z*ease(edge/5.5)

def build():
    body, feet = solid_from_height(2,2,x2_height,lambda x,y:True)
    return body+feet-screw_well()

def check(m):
    assert m.status()==m3.Error.NoError
    assert len(m.decompose())==1
    b=m.bounding_box()
    assert max(abs(b[0]),abs(b[1]),abs(b[3]),abs(b[4])) <= 41.7501,b
    f=anchor_frame_2x2()
    frame=anchor_frame()
    w=window_tile()
    n=hexagon(5.5,2.4)
    print("bounds",b,"volume cm3",m.volume()/1000)
    for label,p in [('coupon',f),('4x4 frame',frame),('M3 nut',n)]:
        v=(m^p).volume()
        print(label,"intersection mm3",v)
        assert abs(v)<.05
    for k in range(4):
        rotated=m.rotate((0,0,k*90))
        for lift in (0,1,3,6,12,24):
            v=(rotated.translate((0,0,lift))^w).volume()
            assert abs(v)<.05,(k,lift,v)
    print("Window fit and vertical extraction verified at all four rotations.")

if __name__=='__main__':
    OUT.mkdir(exist_ok=True,parents=True)
    m=build()
    check(m)
    p=OUT/(NAME+'.stl')
    save(m,str(p))
    t=trimesh.load(p,force='mesh')
    assert t.is_watertight and t.is_winding_consistent and t.volume>0
    print("Export",p,t.extents,"triangles",len(t.faces))
