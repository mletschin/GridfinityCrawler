"""All-printed teeter, 4 x 4, driven west to east. No rod, screws or glue. All mm, +Z up.
A round keel under the plank deck rocks in a trough on the ground tile. The deck lifts straight out.
The west half is heavier, so the deck always returns west end down. Drive it west to east.
Run: python generate_teeter.py [voxel] [out folder]"""
import sys
from pathlib import Path
ROOT_ = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(ROOT_ / 'experiments/x1-window-tile/source')]
from generate_x3_tile import *
import generate_x3_tile as T, trimesh
tm = lambda m: trimesh.Trimesh(np.asarray(m.to_mesh().vert_properties)[:, :3], np.asarray(m.to_mesh().tri_verts))
OUTDIR = Path(__file__).resolve().parent.parent / 'STLs'; C = m3.CrossSection
AX, KR, DROP, TH = 24.0, 9.0, 5.0, 6.0          # pivot height, keel radius, deck underside above the pivot, deck thickness
HALF_L, HALF_W, KEEL, PLAY = 78.0, 52.0, 46.0, .4
SH = 10.0                                         # pivot sits this far east of centre, so the empty deck falls back west, ready for the next truck
prism = lambda pts, w: C([pts]).extrude(w).translate((0, 0, -w / 2)).rotate((90, 0, 0))
def deck():
    """Pivot at the origin, level."""
    # ends thin out underneath, so the driving face is flat and prints on the bed without supports
    b, t = DROP, DROP + TH; body = prism([(-HALF_L + 17, b), (HALF_L - 17, b), (HALF_L, t - 2.2), (HALF_L, t), (-HALF_L, t), (-HALF_L, t - 2.2)], 2 * HALF_W)
    g = np.random.default_rng(6); cut = []; x = -HALF_L + 11.5
    top = lambda x: t
    edges = [-HALF_L]
    while x < HALF_L - 8: cut.append(M.cylinder(2 * HALF_W + 8, 1.25, 1.25, 4, True).rotate((90, 0, 0)).rotate((0, 0, g.uniform(-.7, .7))).translate((x, 0, top(x) + .1))); edges.append(x); x += g.uniform(11, 14)
    edges.append(HALF_L)
    for a, c in zip(edges, edges[1:]):                                   # plank ends don't line up; nail holes
        for s in (-1, 1):
            d = g.uniform(0, 2.2); cut.append(M.cube((c - a, 6, 30), True).translate(((a + c) / 2, s * (HALF_W - d + 3), t)))
            if a > -HALF_L + 15 and c < HALF_L - 15: cut.append(M.cylinder(2, .9, .9, 16).translate(((a + c) / 2 + g.uniform(-1, 1), s * (HALF_W - 7), t - .8)))
        for _ in range(2): cut.append(M.cylinder(g.uniform(30, 70), .4, .4, 4, True).rotate((90, 0, 0)).translate((a + (c - a) * g.uniform(.25, .75), g.uniform(-18, 18), top((a + c) / 2) + .1)))
    keel = M.cylinder(2 * KEEL, KR, KR, 96, True).rotate((90, 0, 0)).trim_by_plane((0, 0, -1), -DROP - .5) + prism([(-7.2, 0), (7.2, 0), (7.2, DROP + 1), (-7.2, DROP + 1)], 2 * KEEL)
    return (body - M.batch_boolean(cut, ADD)).translate((-SH, 0, 0)) + keel
tilt = lambda m, a: m.rotate((0, a, 0)).translate((SH, 0, AX))    # + = east end down
def limit(arm):
    a = np.radians(np.linspace(5, 25, 2001)); z = AX + np.minimum((DROP + TH - 2.2) * np.cos(a) - arm * np.sin(a), DROP * np.cos(a) - (arm - 17) * np.sin(a)); return float(np.degrees(a[np.argmin(abs(z - 10.2))]))
def ridge():
    r = KR + PLAY; o = r + 3.6; low = 7.5; lip = AX - 1.0
    # built at x = 0, moved to the pivot at the end
    m = prism([(-o - (lip - low) * .75, low), (o + (lip - low) * .75, low), (o, lip), (-o, lip)], 2 * (KEEL + 5.5))
    ch = prism([(-o - 1, lip - 2), (o + 1, lip - 2), (4, AX + 1.9), (-4, AX + 1.9)], 2 * (KEEL + 5.5)); ch -= M.cube((80, 2 * KEEL + .8, 80), True).translate((0, 0, AX))
    return (m + ch - M.cylinder(2 * KEEL + .8, r, r, 96, True).rotate((90, 0, 0)).translate((0, 0, AX)) - M.cube((2 * r, 2 * KEEL + .8, 40), True).translate((0, 0, AX + 20)))\
        .translate((SH, 0, 0))
def sweep():
    """Everywhere the deck can go, with a little air."""
    s = prism([(-HALF_L + 17, DROP - .3), (HALF_L - 17, DROP - .3), (HALF_L + .8, DROP + TH - 2.6), (HALF_L + .8, DROP + TH + 1), (-HALF_L - .8, DROP + TH + 1), (-HALF_L - .8, DROP + TH - 2.6)], 2 * HALF_W + 3).translate((-SH, 0, 0)); q = np.linspace(-WEST, EAST, 13); return M.batch_boolean([M.batch_hull([tilt(s, a), tilt(s, b)]) for a, b in zip(q, q[1:])], ADD)
WEST, EAST = limit(HALF_L + SH), limit(HALF_L - SH)
R_ = lambda *a, **k: Big(*a, **{**dict(joints=10, wear=.12, warp=.14, scars=2, flakes=1, cracks=1, split=.7), **k})
T.BOULDERS = [R_(-4, 73, 41, 21, 12, 19, 6, 9, 9, joints=12), R_(8, -73, 38, 20, 12, 18, -8, -10, 15), R_(-44, 74, 27, 16, 11, 14, -12, 10, 23), R_(42, 74, 30, 15, 11, 15, 10, -9, 61), R_(48, -74, 25, 16, 11, 13, 8, 10, 67), R_(-38, -74, 30, 17, 11, 15, -6, -9, 71),
              R_(-72, 72, 22, 12, 12, 13, 30, 10, 73), R_(74, 73, 20, 11, 11, 12, -20, 9, 31), R_(-73, -73, 21, 11, 12, 12, 15, -9, 37), R_(75, -73, 23, 10, 12, 13, -30, 10, 44)]
def ground(h):
    T.Z1 = 52.; t = T.build(h); s = sweep(); low = M.cube((160, 2 * HALF_W + 3, 30)).translate((-80, -HALF_W - 1.5, 10.2)) - M.cube((62, 200, 60), True).translate((SH, 0, 20)); t = t - s - low; t = max(t.decompose(), key=lambda q: q.volume()); return max((t + (ridge() - s)).decompose(), key=lambda q: q.volume())
if __name__ == '__main__':
    h = float(sys.argv[1]) if len(sys.argv) > 1 else .35; d = Path(sys.argv[2]) if len(sys.argv) > 2 else OUTDIR; D, G = deck(), ground(h)
    print('tilt west', round(WEST, 1), 'east', round(EAST, 1), 'deg; deck top at the pivot', AX + DROP + TH, 'mm; overlap with ground by tilt', {round(q, 1): round((tilt(D, q) ^ G).volume(), 2) for q in np.linspace(-WEST, EAST, 9)})
    print('trough catches a push: overlap when slid 1 mm', round((tilt(D, 0).translate((1, 0, 0)) ^ G).volume()), 'sideways', round((tilt(D, 0).translate((0, 1, 0)) ^ G).volume()))
    for n, m in (('Teeter_Ground_4x4_WE10', G), ('Teeter_Deck_Print_Top_Down', D.rotate((180, 0, 0)))): b = m.bounding_box(); save(m, str(d / (n + '.stl'))); print(n, [round(b[q + 3] - b[q], 1) for q in range(3)], 'cm3', round(m.volume() / 1000), 'bodies', len(m.decompose()))
    t = tm(D); w = float(t.center_mass[0]) * np.cos(np.radians(EAST)) + float(t.center_mass[2]) * np.sin(np.radians(EAST))
    print('empty deck, east end down: weight sits', round(-w, 1), 'mm west of the pivot; friction can hold', KR * .35, 'mm at most (0.35 plastic on plastic)')
    b = tilt(D, -WEST); print('low point tilted', round(b.bounding_box()[2], 2)); d2 = Path('/tmp/w/rt'); d2.exists() and save(b, str(d2 / 'deck_tilted.stl'))
