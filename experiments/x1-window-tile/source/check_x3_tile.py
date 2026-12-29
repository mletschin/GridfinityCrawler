"""Fit, mesh and printability checks on the exported 4 x 4 rock tile. Overlaps are cubic mm; 0 means no collision.
Run: python check_x3_tile.py [tile.stl]   (numpy, manifold3d). Exits with an error if any check fails."""
from generate_x1 import *
NAME = 'X3_B2_Rock_Junction_4x4_NESW10'; W = 2 * P - .25; fails = []
def say(ok, *a): print('PASS' if ok else 'FAIL', *a); ok or fails.append(a[0])
path = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT / (NAME + '.stl'); c = (-83.75, -83.75, 0)
raw = np.fromfile(path, np.dtype([('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')]), offset=84)['v']; m = load(path); b = m.bounding_box()
hit = lambda p, q: round((p ^ q).volume(), 3); old = load(ROOT / 'v7/stl/V7_B2_Articulation_Rock_Junction_EWN10.stl', c)
v, i = np.unique(raw.reshape(-1, 3), axis=0, return_inverse=True); f = i.reshape(-1, 3); e = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]).astype(np.int64)
key = np.sort(e[:, 0] * len(v) + e[:, 1]); back = np.sort(e[:, 1] * len(v) + e[:, 0])
say((np.diff(key) > 0).all() and (key == back).all(), 'watertight and manifold,', len(f), 'triangles')
say(len(m.decompose()) == 1 and m.volume() > 0, 'one connected solid,', round(m.volume() / 1000, 1), 'cm3')
say(max(abs(b[k]) for k in (0, 1, 3, 4)) <= W + 1e-3, 'outline', [round(b[k + 3] - b[k], 2) for k in range(3)], 'mm, nothing past 167.5 x 167.5'); say(abs(b[2]) < 1e-3, 'sits flat at z 0')
low = lambda q: q.trim_by_plane((0, 0, -1), -7.9); d = (low(m) - low(old)).volume() + (low(old) - low(m)).volume(); print('     feet and body below 7.9 mm against V7_B2, difference', round(d, 1), 'mm3 of', round(low(m).volume()))
say(max(hit(m, base_screw()), hit(m, load(OUT / 'X1_Base_4x4_Anchor_M3.stl'))) < .05, 'seats in Base_4x4_Screw and the X1 anchor frame, no overlap')
say(max(hit(m, q.rotate((0, 0, 90 * k)).translate((4 * P * dx, 4 * P * dy, 0))) for q in (m, old) for k in range(4) for dx, dy in ((1, 0), (0, 1))) == 0, 'no overlap with a neighbour, any rotation')
t = raw.astype(float); n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); area = np.linalg.norm(n, axis=1) / 2; nz = n[:, 2] / np.maximum(2 * area, 1e-12); mid = t.mean(1)
r = (W - np.abs(mid[:, :2]).max(1) < .4) & (nz > .5) & (mid[:, 2] > 8); say(abs(mid[r, 2] - EDGE).max() < .3, 'edge height', round(mid[r, 2].min(), 2), 'to', round(mid[r, 2].max(), 2), 'mm, port is 10')
hang = np.degrees(np.arcsin(np.clip(-nz, 0, 1))); up = mid[:, 2] > 8.2; print('     terrain steeper than:', {a: float(round(area[up & (hang > a)].sum(), 1)) for a in (45, 55, 65)}, 'mm2 of', round(area[up].sum()))
prev, new, worst, wz = None, [], 0, 0
for z in np.arange(8.3, b[5], .2):
    s = m.slice(z)
    if prev is not None:
        o = prev.offset(.45, m3.JoinType.Round); x = s - o; new += [round(z, 1) for q in x.decompose() if q.area() > .3 and (q ^ o.offset(.01, m3.JoinType.Round)).area() < 1e-6]
        if x.area() > worst: worst, wz = x.area(), z
        new += [round(z, 1) for q in s.decompose() if q.area() > .02 and (q ^ prev).area() < 1e-6]
    prev = s
say(not new, 'no layer starts in mid air', new); say(worst < 1.5, 'most area in any 0.2 mm layer reaching over 0.45 mm past the layer below:', round(worst, 2), 'mm2 at z', round(wz, 1))
print('\n' + ('ALL CHECKS PASSED' if not fails else f'{len(fails)} FAILED: {fails}')); sys.exit(bool(fails))
