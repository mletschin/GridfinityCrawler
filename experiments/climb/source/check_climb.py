"""Mesh, printability, seam and drive checks for the climb. Run: python check_climb.py file.stl"""
import sys, numpy as np, trimesh, manifold3d as m3
from concurrent.futures import ThreadPoolExecutor
t = trimesh.load(sys.argv[1]); t.merge_vertices(); M = m3.Manifold; m = M(m3.Mesh(t.vertices.astype('f4'), t.faces.astype('u4'))); W = 83.75
print('watertight', t.is_watertight, 'pieces', len([p for p in m.decompose() if p.volume() > 0]), 'triangles', len(t.faces), 'size', t.extents.round(2))
zs = np.arange(8.3, t.bounds[1][2], .3); S = list(ThreadPoolExecutor(4).map(m.slice, zs)); bad = []; worst = (0, 0)
def one(k):
    o = S[k - 1].offset(.6, m3.JoinType.Round); x = S[k] - o; isl = [q for q in S[k].decompose() if q.area() > .3 and (q ^ S[k - 1]).area() < 1e-6]; return x.area(), zs[k], len(isl)
R = list(ThreadPoolExecutor(4).map(one, range(1, len(zs)))); print('layers that start in mid air', [round(z, 1) for a, z, n in R if n], '| most unsupported area in a layer, over 63 deg', max(R)[:2])
g = np.arange(-W + .5, W, 1.); X, Y = np.meshgrid(g, g, indexing='ij'); H = np.full(X.shape, np.nan)
v = t.triangles_center; up = (t.face_normals[:, 2] > .25)
i = np.floor((v[up][:, :2] + W)).astype(int).clip(0, len(g) - 1); H = np.full(X.shape, -1.); np.maximum.at(H, (i[:, 0], i[:, 1]), v[up][:, 2])
print('west edge', np.percentile(H[1, 30:138], [0, 50, 100]).round(1), 'east edge', np.percentile(H[-2, 30:138], [0, 50, 100]).round(1))
for y0 in (-12, 0, 12):                                                             # two wheel tracks, 13 mm wide tires, centres 55 mm apart, 32 mm tires
    for s in (-1, 1):
        j = (np.abs(g - (y0 + s * 27.5)) < 6.5); p = H[:, j].max(1); r = 16.; c = np.array([max(p[a] + np.sqrt(max(r * r - (g[a] - x) ** 2, 0)) for a in range(len(g)) if abs(g[a] - x) < r) for x in g])
        d = -np.gradient(c, g); print('truck centre', y0, 'track', s, 'tire path: steepest over 1 mm', round(np.degrees(np.arctan(d.max()))), 'deg, over 20 mm', round(np.degrees(np.arctan(max((c[a] - c[a + 20]) / 20 for a in range(len(g) - 20))))), 'deg')
# ground clearance: 99 mm wheelbase, belly about 14 mm under the axle line is ignored; report highest rock in the middle lane above the line between the tires
mid = H[:, np.abs(g) < 15].max(1); lane = np.array([H[:, np.abs(np.abs(g) - 27.5) < 6.5].max(1)]).ravel(); worst = max((mid[a + k] - (lane[a] + (lane[a + 99] - lane[a]) * k / 99), g[a + k]) for a in range(len(g) - 99) for k in range(99)); print('highest point under the belly above the tire line', np.round(worst, 1), 'mm')
