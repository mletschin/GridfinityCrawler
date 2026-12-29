"""Glue-in pads for a 10 x 3 mm disc magnet. Original design. The number is the solid height under the magnet, in mm.
Four heights, two of each. Print open side up, no supports."""
import manifold3d as m3, trimesh, numpy as np
C=m3.Manifold.cylinder; out=[]
for i,base in enumerate((2,4,6,9)):
    for j in (0,1):
        H=base+3.0                                   # magnet sits flush with the rim
        p=C(1.5,9.5,9.5,96)+C(H,7.5,7.5,96)          # wide foot gives the glue more area
        p-=C(3.2,5.1,5.1,96).translate((0,0,base))   # 10.2 mm pocket
        p-=C(.4,5.1,5.5,96).translate((0,0,H-.39))   # small lead-in
        p-=C(base+2,1.2,1.2,32).translate((0,0,-1))  # push-out hole
        for a in range(4): p-=m3.Manifold.cube((3,.8,1.2),True).rotate((0,0,90*a+45)).translate((8.2*np.cos(np.pi/4+a*np.pi/2),8.2*np.sin(np.pi/4+a*np.pi/2),0))
        out.append(p.translate((i*22,j*22,0)))
m=m3.Manifold.batch_boolean(out,m3.OpType.Add); q=m.to_mesh(); t=trimesh.Trimesh(np.array(q.vert_properties)[:,:3],np.array(q.tri_verts)); t.export('Magnet_Pads_10x3_Set_of_8.stl')
print(t.is_watertight,t.body_count,t.extents,round(t.volume/1e3,1)); s=m.slice(4.5); print([round(x.area(),1) for x in s.decompose()])
