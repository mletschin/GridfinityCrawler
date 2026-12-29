"""Main tray proposal with the canyon tile: edge heights line up and nothing collides. Optional argument: folder for combined rock.stl and wood.stl."""
import sys, numpy as np, trimesh, manifold3d as m3
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / 'experiments/canyon-bridge/source')); import generate_log_bridge as B
X = 'experiments/x1-window-tile/STLs/'; ADD = m3.OpType.Add
def L(f): t = trimesh.load(R / (f + '.stl')); t.merge_vertices(); return m3.Manifold(m3.Mesh(t.vertices.astype('f4'), t.faces.astype('u4')))
def at(f, i, j, rot=0, w=168, dx=0, dz=0): m = L(f).rotate((0, 0, rot)); b = m.bounding_box(); return m.translate((168 * i + dx + w / 2 - (b[0] + b[3]) / 2, 168 * j + 84 - (b[1] + b[4]) / 2, dz - b[2]))
P = dict(canyon=at('experiments/canyon-bridge/STLs/Canyon_4x4_WE52', 0, 1), steps=at('experiments/rock-tiles/STLs/Rock_Steps_4x4_ES10_W52', 1, 1), b3=at('v8/V7_B3_Deep_Rut_Junction_EWN10', 2, 1, 180), hill=at('addons/Boulder_Hill_4x4', 3, 1),
         x3=at(X + 'X3_B2_Rock_Junction_4x4_NESW10', 0, 0), jam=at('experiments/log-pile/STLs/Log_Pile_Ground_4x4_NESW10', 1, 0), teeter=at('experiments/printed-teeter/STLs/Teeter_Ground_4x4_WE10', 2, 0), turn=at('experiments/rock-tiles/STLs/Off_Camber_Turn_4x4_WN10', 3, 0))
sys.path.insert(0, str(R / 'experiments/printed-teeter/source')); import generate_teeter as TT
P['deck'] = TT.tilt(TT.deck(), -TT.WEST).translate((420, 84, 0))
P['jamlogs'] = L('experiments/log-pile/STLs/Log_Pile_One_Piece').translate((252, 84, 8))
P['bridge'] = m3.Manifold.batch_boolean(B.assemble(*B.parts(), B.hung()), ADD).translate((168 * .5, 168 * 1.5, 44))
N = list(P); bad = [(a, c, round((P[a] ^ P[c]).volume(), 1)) for i, a in enumerate(N) for c in N[i + 1:] if (P[a] ^ P[c]).volume() > 1]; print('collisions over 1 mm3:', bad)
def h(k, x, y): return round((P[k] ^ m3.Manifold.cube((.05, .05, 300), True).translate((x, y, 150))).bounding_box()[5], 1)
for n, a, p, b, q in (('X3 to pile', 'x3', (167, 84), 'jam', (169, 84)), ('pile to steps', 'jam', (252, 167), 'steps', (252, 169)), ('steps to canyon', 'steps', (169, 252), 'canyon', (167, 252)), ('pile to teeter', 'jam', (335, 84), 'teeter', (337, 84)), ('teeter to turn', 'teeter', (503, 84), 'turn', (505, 84)), ('turn to hill', 'turn', (588, 167), 'hill', (588, 169)), ('hill to ruts', 'hill', (505, 252), 'b3', (503, 252)), ('ruts to steps', 'b3', (337, 252), 'steps', (335, 252))): print(f'{n:15}', h(a, *p), h(b, *q))
if len(sys.argv) > 1:
    for n, k in (('rock', [i for i in N if i not in ('bridge', 'jamlogs', 'deck')]), ('wood', ['bridge', 'jamlogs', 'deck'])):
        q = m3.Manifold.batch_boolean([P[i] for i in k], ADD).to_mesh(); trimesh.Trimesh(np.array(q.vert_properties)[:, :3], np.array(q.tri_verts), process=False).export(f'{sys.argv[1]}/{n}.stl')
