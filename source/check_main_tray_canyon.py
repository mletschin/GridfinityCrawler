"""Main tray proposal with the canyon tile: edge heights line up and nothing collides. Optional argument: folder for combined rock.stl and wood.stl."""
import sys, numpy as np, trimesh, manifold3d as m3
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / 'experiments/canyon-bridge/source')); import generate_log_bridge as B
X = 'experiments/x1-window-tile/STLs/'; ADD = m3.OpType.Add
def L(f): t = trimesh.load(R / (f + '.stl')); t.merge_vertices(); return m3.Manifold(m3.Mesh(t.vertices.astype('f4'), t.faces.astype('u4')))
def at(f, i, j, rot=0, w=168, dx=0, dz=0): m = L(f).rotate((0, 0, rot)); b = m.bounding_box(); return m.translate((168 * i + dx + w / 2 - (b[0] + b[3]) / 2, 168 * j + 84 - (b[1] + b[4]) / 2, dz - b[2]))
P = dict(v5=at('tested/V5_Easy_Right_Three_Way_4x4', 0, 1), canyon=at('experiments/canyon-bridge/STLs/Canyon_4x4_WE52', 1, 1), b4=at('v8/V7_B4_Staggered_Descent_N52_W10', 2, 1, 90), hill=at('addons/Boulder_Hill_4x4', 3, 1),
         x3=at(X + 'X3_B2_Rock_Junction_4x4_NESW10', 0, 0), logs=at('addons/Log_Crossing_2x4', 1, 0, w=84), garden=at('addons/Rock_Garden_2x4', 1, 0, w=84, dx=84), b3=at('v8/V7_B3_Deep_Rut_Junction_EWN10', 2, 0), window=at(X + 'X1_Window_Tile_4x4_NESW10', 3, 0), core=at(X + 'X3_Core_2x2_Organic_Boulders', 3, 0))
P['bridge'] = m3.Manifold.batch_boolean(B.assemble(*B.parts(), B.hung()), ADD).translate((168 * 1.5, 168 * 1.5, 44))
N = list(P); bad = [(a, c, round((P[a] ^ P[c]).volume(), 1)) for i, a in enumerate(N) for c in N[i + 1:] if (P[a] ^ P[c]).volume() > 1]; print('collisions over 1 mm3:', bad)
def h(k, x, y): return round((P[k] ^ m3.Manifold.cube((.05, .05, 300), True).translate((x, y, 150))).bounding_box()[5], 1)
for n, a, p, b, q in (('X3 to V5', 'x3', (84, 167), 'v5', (84, 169)), ('V5 to canyon', 'v5', (167, 252), 'canyon', (169, 252)), ('canyon to B4', 'canyon', (335, 252), 'b4', (337, 252)), ('B4 to B3', 'b4', (420, 169), 'b3', (420, 167)), ('B3 to garden', 'b3', (337, 84), 'garden', (335, 84)), ('garden to logs', 'garden', (253, 84), 'logs', (251, 84)), ('logs to X3', 'logs', (169, 84), 'x3', (167, 84)), ('B3 to window', 'b3', (503, 84), 'window', (505, 84)), ('window to hill', 'window', (588, 167), 'hill', (588, 169))): print(f'{n:15}', h(a, *p), h(b, *q))
if len(sys.argv) > 1:
    for n, k in (('rock', [i for i in N if i not in ('bridge', 'logs')]), ('wood', ['bridge', 'logs'])):
        q = m3.Manifold.batch_boolean([P[i] for i in k], ADD).to_mesh(); trimesh.Trimesh(np.array(q.vert_properties)[:, :3], np.array(q.tri_verts), process=False).export(f'{sys.argv[1]}/{n}.stl')
