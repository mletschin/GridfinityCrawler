"""Fit, clearance, mesh and printability checks on the exported X3 STL. Overlaps are cubic mm; 0 means no collision.
Run: python check_x3.py   (numpy, manifold3d). Exits with an error if any check fails."""
from generate_x1 import *
NAME = 'X3_Core_2x2_Organic_Boulders'; HALF = P - .25; fails = []
def say(ok, *a): print('PASS' if ok else 'FAIL', *a); ok or fails.append(a[0])
raw = np.fromfile(OUT / (NAME + '.stl'), np.dtype([('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')]), offset=84)['v']
x3 = load(OUT / (NAME + '.stl')); x1 = load(OUT / 'X1_Core_2x2_Boulders.stl'); one = lambda n: load(OUT / (n + '.stl'))
tile, coupon, frame = one('X1_Window_Tile_4x4_NESW10'), one('X1_Base_2x2_Anchor_Coupon'), one('X1_Base_4x4_Anchor_M3'); hit = lambda a, b: round((a ^ b).volume(), 3)

print('MESH')
v, i = np.unique(raw.reshape(-1, 3), axis=0, return_inverse=True); f = i.reshape(-1, 3); e = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]])
u, c = np.unique(e, axis=0, return_counts=True); back = np.unique(e[:, ::-1], axis=0)
say(len(u) == len(e) == len(back) and (u == back).all(), 'watertight and manifold: every edge is shared by exactly two faces, wound the same way;', len(f), 'triangles')
say((f[:, 0] != f[:, 1]).all() and (f[:, 1] != f[:, 2]).all() and (f[:, 0] != f[:, 2]).all(), 'no collapsed triangles')
say(len(x3.decompose()) == 1 and x3.volume() > 0, 'one connected solid,', round(x3.volume() / 1000, 1), 'cm3')

print('INTERFACE')
b = x3.bounding_box(); say(max(abs(b[k]) for k in (0, 1, 3, 4)) <= HALF + 1e-3, 'outline', [round(b[k + 3] - b[k], 2) for k in range(3)], 'mm, nothing past 83.5 x 83.5')
low = lambda m: m.trim_by_plane((0, 0, -1), -7.9); d = (low(x3) - low(x1)).volume() + (low(x1) - low(x3)).volume()
say(d < .5, 'feet, body and screw bore below 7.9 mm match the printed X1 core, difference', round(d, 3), 'mm3')
nut = hexagon(5.5, 2.4); say(max(hit(x3, q) for q in (coupon, frame, nut)) < .05, 'no overlap with coupon, 4x4 frame or M3 nut', [hit(x3, q) for q in (coupon, frame, nut)])
worst = max(hit(x3.rotate((0, 0, 90 * k)).translate((0, 0, z)), tile) for k in range(4) for z in (0, 1, 3, 6, 12, 24))
say(worst < .05, 'window tile: seats and lifts straight out at 0, 90, 180 and 270 degrees, worst overlap', worst)
nb = [hit(x3, m.rotate((0, 0, 90 * k)).translate((2 * P * dx, 2 * P * dy, 0))) for m in (x3, load(OUT / 'X2_Core_2x2_Fractured_Boulders.stl')) for k in range(4) for dx, dy in ((1, 0), (0, 1), (1, 1))]
say(max(nb) == 0, 'no overlap with a neighbouring X3 or X2 core on the 42 mm grid, any rotation')

print('SCREW')
say(hit(x3, M.cylinder(60, 3.2, 3.2, 64).translate((0, 0, 8.01))) < .01, '6.4 mm head path is open from the seat upward')
say(hit(x3, M.cylinder(60, 4.5, 4.5, 64).translate((0, 0, 11.5))) < .01, '9 mm driver shaft is clear from 11.5 mm upward')
seat = (x3 ^ (M.cylinder(.2, 3.0, 3.0, 64) - M.cylinder(.2, 1.75, 1.75, 64)).translate((0, 0, 7.75))).volume() / (np.pi * (3 ** 2 - 1.75 ** 2) * .2); say(seat > .98, 'head seat is solid,', round(100 * seat), '% of the ring')

print('EDGE AND OVERHANG')
t = raw.astype(float); n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); area = np.linalg.norm(n, axis=1) / 2; nz = n[:, 2] / np.maximum(2 * area, 1e-12); mid = t.mean(1)
rim = (HALF - np.abs(mid[:, :2]).max(1) < .4) & (nz > .5) & (mid[:, 2] > 8); say(abs(mid[rim, 2] - EDGE).max() < .3, 'rim height', round(mid[rim, 2].min(), 2), 'to', round(mid[rim, 2].max(), 2), 'mm, port is 10')
hang = np.degrees(np.arcsin(np.clip(-nz, 0, 1))); up = mid[:, 2] > 8.2
print('     downward facing terrain, by angle from vertical:', {f'over {a}': float(round(area[up & (hang > a)].sum(), 1)) for a in (30, 45, 55, 65)}, 'mm2 of', round(area[up].sum()))
prev, new, worst, wz, H = None, [], 0, 0, .2
for z in np.arange(8.3, b[5], H):                                 # 0.2 mm layers, the way a slicer sees it
    s = x3.slice(z)
    if prev is not None:
        new += [round(z, 1) for q in s.decompose() if (q ^ prev).area() < 1e-6 and q.area() > .02]
        loose = (s - prev.offset(.45, m3.JoinType.Round)).area()
        if loose > worst: worst, wz = loose, z
    prev = s
say(not new, 'no layer starts in mid air', new); say(worst < .5, 'most area in any 0.2 mm layer reaching over 0.45 mm (about one line) past the layer below:', round(worst, 2), 'mm2 at z', round(wz, 1))
print('\n' + ('ALL CHECKS PASSED' if not fails else f'{len(fails)} FAILED: {fails}')); sys.exit(bool(fails))
