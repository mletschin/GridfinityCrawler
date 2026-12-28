import bpy,bmesh,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
P=Path(__file__).resolve().parent.parent
S=167.5;C=S/2
ports={'S':(C,.5),'N':(C,S-.5),'W':(.5,C),'E':(S-.5,C)}
expected={
'V7_B1_':{'E':10,'N':52},'V7_A1_':{'S':52,'E':94},'V7_A4_':{'W':84,'S':52},'V7_B4_':{'N':52,'W':10},
'V7_B2_':{'E':10,'W':10,'N':10},'V7_B3_Deep':{'E':10,'W':10,'N':10},
'V7_A2_Tunnel':{'S':10,'E':10},'V7_A3_Bridge_Ravine':{'W':10,'S':10},'V7_A2_Removable':{'W':14,'E':4}}
lines=[]
for f in sorted((P/'STLs').glob('*.stl')):
 bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
 bpy.ops.wm.stl_import(filepath=str(f));o=bpy.context.object
 bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.00002)
 non=sum(not e.is_manifold for e in bm.edges);v=bm.calc_volume(signed=True)
 todo=set(bm.verts);nc=0
 while todo:
  q=[todo.pop()];nc+=1
  for a in q:
   for e in a.link_edges:
    w=e.other_vert(a)
    if w in todo:todo.remove(w);q.append(w)
 bm.free()
 msg=f'{f.name}: nonmanifold={non}; components={nc}; signed volume={v:.1f} mm3'
 assert non==0 and nc==1 and v>0,msg
 lines.append(msg)
 tree=BVHTree.FromPolygons([a.co for a in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons],all_triangles=True)
 for prefix,d in expected.items():
  if f.name.startswith(prefix):
   for direction,target in d.items():
    x,y=ports[direction]
    # avoid center through-holes (bolt axis is further into the seat)
    hit=tree.ray_cast(Vector((x,y,200)),Vector((0,0,-1)))[0]
    assert hit is not None
    delta=abs(hit.z-target)
    lines.append(f'  {direction} near-edge center surface {hit.z:.2f} mm (target {target}, error {delta:.2f})')
    assert delta<.7,(f.name,direction,hit.z,target)
(P/'Mesh_Checks.txt').write_text('\n'.join(lines)+'\n')
print('\n'.join(lines))
