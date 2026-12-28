"""Digital assembly interference checks. Blender, millimetres. Set V9_FRAME and V9_FLOOR to actual V8-compatible STLs."""
import bpy,bmesh,os,math
from pathlib import Path
P=Path(__file__).resolve().parent
S=Path(os.environ.get('V9_STLS',str(P.parent/'STLs' if P.name=='source' else P/'STLs')))
ROOT=P.parent if P.name!='source' else P.parent.parent
FRAME=Path(os.environ.get('V9_FRAME',str(ROOT/'upload'/'Base_4x4_Screw.stl' if P.name!='source' else ROOT/'base'/'Base_4x4_Screw.stl')))
FLOOR=Path(os.environ.get('V9_FLOOR',str(ROOT/'output'/'MAT_V7_Technical_Course'/'STLs'/'V7_A2_Tunnel_Floor_SE10.stl' if P.name!='source' else ROOT/'v7'/'stl'/'V7_A2_Tunnel_Floor_SE10.stl')))
def load(p,xyz=(0,0,0)):
 bpy.ops.object.select_all(action='DESELECT')
 bpy.ops.wm.stl_import(filepath=str(p));o=bpy.context.object;o.location=xyz;return o
def model(prefix,xyz=(0,0,0)):return load(next(S.glob(prefix+'*.stl')),xyz)
def clear():
 bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def intersect(a,b):
 bpy.context.view_layer.objects.active=a
 m=a.modifiers.new('interference','BOOLEAN');m.operation='INTERSECT';m.solver='EXACT';m.object=b
 bpy.ops.object.modifier_apply(modifier=m.name)
 bm=bmesh.new();bm.from_mesh(a.data);v=abs(bm.calc_volume(signed=True)) if len(bm.faces) else 0;bm.free();return v
def check(label,a,b):
 v=intersect(a,b);print('FIT',label,round(v,5),'mm3',flush=True);return v
clear();check('tile/standard screw frame',model('V9_T01'),load(FRAME,(83.75,83.75,0)))
clear();check('1x1 insert/tile pocket',model('V9_F01',(26-20.75,26-20.75,10.35)),model('V9_T01'))
clear();check('1x1 insert/raised deck pocket',model('V9_F01',(41.75-20.75,41.75-20.75,15.3)),model('V9_D01'))
clear();check('pin rock/shelf',model('V9_F02',(26-15,167.5-26-14,16.25)),model('V9_T01'))
clear();check('pin/tile socket',model('V9_P02',(19,141.5,11.1)),model('V9_T01'))
clear();check('pin/rock recess',model('V9_P02',(19,141.5,11.1)),model('V9_F02',(11,127.5,16.25)))
clear();check('carrier/frame',model('V9_A01'),load(FRAME,(0,0,6.5)))
# Rod cylinder positioned exactly on V8 post-axis; repeat for each hole.
for x in (-67.75,67.75):
 for y in (-67.75,67.75):
  for label,other in [('carrier','carrier'),('frame','frame'),('floor','floor')]:
   clear()
   a=model('V9_A01') if other=='carrier' else load(FRAME,(0,0,6.5)) if other=='frame' else load(FLOOR,(-83.75,-83.75,6.5))
   bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=2,depth=25,location=(x,y,12));b=bpy.context.object
   check(label+' rod '+str((x,y)),a,b)
clear();check('1x1 insert/coupon',model('V9_F01',(5.25,5.25,10.35)),model('V9_P03'))
# Previous optional 2x2 filler uses the same pitch; if available verify it too.
f=ROOT/'addons'/'fillers'/'Filler_Broken_Rock_2x2.stl' if P.name=='source' else ROOT/'crawler_fillers'/'fillers'/'Filler_Broken_Rock_2x2.stl'
if f.exists():
 clear();check('existing 2x2 filler/raised deck pockets',load(f,(21,21,15.37)),model('V9_D01'))
