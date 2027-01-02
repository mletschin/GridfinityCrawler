"""Climb_4x4_E52_W109: 4 x 4 tile in the X3 rock style, 52 mm at the east edge up to 109 mm at the west edge. mm, +Z up.
Used twice: main tray up to the crossing, then again on the side box up to the summit. Peg holes near both ends hold a crossing deck.
Solid model: slice it with Lightning infill (about 170 g instead of 490 g with grid infill). No supports.
Run: python generate_climb.py [voxel] [out folder]"""
import sys, time
from pathlib import Path
R0 = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(R0 / 'experiments/rock-tiles/source')]
import generate_rock_tiles as RT
from generate_rock_tiles import *
import manifold3d as m3
LO, HI, SIDE = 52., 109., 5.
LEDGE = [(136, 0), (110, .25), (82, .5), (54, .75), (27, 1.)]                       # distance from the west edge where each ledge starts, share of the climb
def lane(X, Y):
    d = X + W; q = d + 5 * wob(X, Y, .40, 5) + 2.5 * wob(X, Y, 1.0, 6)
    st = np.zeros(X.shape)
    for (a, z), (_, z0) in zip(LEDGE[1:], LEDGE): st = st + (z - z0) * sm(-a - 5, -a + 5, -q)
    ramp = np.clip((152 - d) / (152 - 15), 0, 1); f = .5 * st + .5 * ramp
    flat = sm(0, 12, d) * sm(0, 12, W - X)
    return LO + (HI - LO) * f + 1.6 * wob(X, Y, .5, 7) * flat
def height(X, Y): return lane(X, Y)                                                 # the side cliffs are cut later, in edges()
def relief(ax, az, seed):
    """How far a side cliff steps back at each (x, z): packed round boulders with crevices between them."""
    r = np.random.default_rng(seed); X, Z = np.meshgrid(ax, az, indexing='ij'); p = []
    for big, n in ((21, 9), (13, 40), (7, 160)):                                    # a few big boulders, smaller ones packed between them
        for _ in range(n * 30):
            x, z = r.uniform(-W - 8, W + 8), r.uniform(-2, 118); R = big * r.uniform(.8, 1.2)
            if n > 0 and all(np.hypot(x - u, (z - v) * 1.15) > .86 * (R + t) for u, v, t in p): p.append((x, z, R)); n -= 1
    qx, qz = X + 6 * wob(X, Z, .35, 11) + 2 * wob(X, Z, 1.1, 15), Z + 5 * wob(X, Z, .4, 12) + 2 * wob(X, Z, 1.0, 16); D = np.full(X.shape, 11.)
    for x, z, R in p:                                                               # every boulder is a tilted, flattened dome; the nearest one to the viewer wins
        a = r.uniform(0, np.pi); u, v = (qx - x) * np.cos(a) + (qz - z) * np.sin(a), (qz - z) * np.cos(a) - (qx - x) * np.sin(a); t = np.hypot(u / (R * 1.3), v / (R * 1.0)) ** 2.6
        D = np.minimum(D, r.uniform(0, 2.5) + max(0, 14 - R) * .28 + 8.5 * t + r.uniform(-.12, .12) * u + r.uniform(-.12, .12) * v)
    return np.clip(D + .9 * wob(X, Z, .9, 13) + .5 * wob(X, Z, 2.2, 14), 0, 11)
def L(x, y): return float(lane(np.array([[float(x)]]), np.array([[float(y)]]))[0, 0])
def rocks():
    r = np.random.default_rng(31); out = []
    for s in (-1, 1):                                                              # guard rocks along both sides, lane between narrows to about 95 mm at the top
        x = -62.
        while x < 66:
            a = r.uniform(9, 13); y = s * (66 - (L(x, 0) - LO) * .17 + r.uniform(-1.5, 1.5)); out.append(R_(x, y, L(x, y) + r.uniform(5, 10), a, r.uniform(8, 10), r.uniform(12, 17), r.uniform(-25, 25), r.uniform(-9, 9), 700 + len(out), joints=11, wear=.13)); x += a * r.uniform(1.9, 2.5)
    for d, _ in LEDGE[1:]:                                                         # broken slabs along each ledge, low enough to climb
        y = -44 + r.uniform(-4, 4)
        while y < 48:
            b = r.uniform(8, 14); a = r.uniform(9, 13); x = -W + d + r.uniform(-9, 3)
            if x - a > -W + 20: out.append(R_(x, y + b, L(x - 6, y + b) + r.uniform(-.5, 3.2), a, b, r.uniform(9, 12), r.uniform(-22, 22), r.uniform(-7, 7), 800 + len(out), wear=r.uniform(.05, .10)))
            y += 2 * b * r.uniform(.85, 1.2)
    return out
@njit(cache=False, parallel=True)
def cut(F, z0, h, x0, w, D):
    for i in prange(F.shape[0]):
        for j in range(F.shape[1]):
            x = x0 + i * h; y = x0 + j * h; e = w - abs(y); fw = x + w; fe = w - x; s = int(y > 0)
            for n in range(F.shape[2]):
                z = z0 + n * h
                if z > 10.3: F[i, j, n] = smax(F[i, j, n], (z - 10.15 - 5.0 * max(e - .5 - D[s, i, n] * min(1., (z - 10.3) / 5) * min(1., min(fw, fe) / 5), 0)) * .196, .5)
                if z > 109.3: F[i, j, n] = smax(F[i, j, n], (z - 109.1 - .55 * max(fw - 15, 0)) * .8, .5)
                if z > 52.3: F[i, j, n] = smax(F[i, j, n], (z - 52.1 - .75 * max(fe - 12, 0)) * .8, .5)
def edges(F, z0, h, x0, w): cut(F, z0, h, x0, w, np.stack([relief(x0 + h * np.arange(F.shape[0]), z0 + h * np.arange(F.shape[2]), 40 + k) for k in (0, 1)]))
if __name__ == '__main__':
    t0 = time.time(); h = float(sys.argv[1]) if len(sys.argv) > 1 else .4; d = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent / 'STLs'
    RT.step_rocks = rocks; RT.edge_steps = edges
    def build(hh):                                                                 # same as the X3 tile, but tall enough
        T.Z1 = 126.; o = rrect(2 * W, 2 * W, 3.75); top = T.terrain(hh) ^ o.extrude(125).translate((0, 0, Z0 + .3))
        top = M.batch_boolean([q for q in top.decompose() if q.volume() > 50], ADD)
        return max((top + o.extrude(SLAB_TOP - 4.73).translate((0, 0, 4.73)) + at(foot(), cells4)).decompose(), key=lambda q: q.volume())
    cells4 = T.cells(4, 4); RT.HEIGHT['steps'] = height; T.build = build
    m = RT.make('steps', h); print('solid cm3', round(m.volume() / 1000), round(time.time() - t0), 's')
    for x, z in ((-W + 9, HI), (W - 7, LO)):
        for y in (-38, 38): m -= M.cylinder(14, 2.7, 2.7, 40).translate((x, y, z - 9))
    parts = m.decompose(); b = m.bounding_box(); save(m, str(d / 'Climb_4x4_E52_W109.stl'))
    print([round(b[q + 3] - b[q], 1) for q in range(3)], 'cm3', round(m.volume() / 1000), 'parts', [round(p.volume()) for p in parts][:20], round(time.time() - t0), 's')
