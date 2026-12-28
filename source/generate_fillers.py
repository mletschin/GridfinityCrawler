"""Original low-level scenic fillers. Run: blender -b -P source/generate_fillers.py.
Uses V7 Gridfinity feet; compatible with V8, no changes to prior STLs.
"""
import sys,math,random
from pathlib import Path
P=Path(__file__).resolve().parent
# Repository layout; fallback for local development.
for loc in (P.parent/'v7'/'source',P.parent/'output'/'MAT_V7_Technical_Course'/'Source'):
 if (loc/'grid_tools.py').exists():
  sys.path.insert(0,str(loc));break
from grid_tools import *
OUT=P.parent/'addons'/'fillers' if (P.parent/'v7').exists() else P/'fillers'
OUT.mkdir(parents=True,exist_ok=True)
specs=[('Filler_Shale_Low_1x1',1,1,7,17),('Filler_Rock_Outcrop_1x1',1,1,17,29),('Filler_Layered_Shale_1x2',1,2,13,41),('Filler_Broken_Rock_2x2',2,2,16,55)]
for name,nx,ny,height,seed in specs:
 w,d=42*nx-.5,42*ny-.5
 rng=random.Random(seed)
 rocks=[]
 for i in range(nx*ny*3):
  rocks.append((rng.uniform(7,w-7),rng.uniform(7,d-7),rng.uniform(6,14),rng.uniform(5,12),rng.uniform(.40,1)*height,rng.uniform(-1.2,1.2)))
 def surface(x,y):
  edge=smooth(min(x,y,w-x,d-y)/7)
  peak=0
  for cx,cy,a,b,h,theta in rocks:
   u=(x-cx)*cos(theta)+(y-cy)*sin(theta)
   v=-(x-cx)*sin(theta)+(y-cy)*cos(theta)
   r=max(abs(u/a),abs(v/b),abs(.78*u/a+.65*v/b),abs(.42*u/a-.87*v/b))
   r+=.065*n(x,y,h,.24)
   f=h*smooth((1.1-r)/.50)
   terraces=2.8*(math.floor(f/2.8)+smooth((f/2.8%1-.24)/.48))
   peak=max(peak,.40*f+.60*terraces)
  return 10+edge*(peak+max(0,.5+1.3*fb(x,y,seed)))
 clean()
 b=mkbase(nx,ny); h=hf(name,w,d,surface,step=1.8)
 applybool(b,h,'UNION')
 result=check(b)
 print(name,result,flush=True)
 assert result[0]==0 and result[1]==1 and result[2]>0,result
 export(b,OUT/(name+'.stl'))
