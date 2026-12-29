"""Log pile, 4 x 4, and a single big log, 1 x 2. Original shapes. All mm, +Z up.
The pile is one wood print that drops into a rock and dirt tile. It lies across the diagonal, so trucks meet it at an angle from every side.
Run: python generate_log_pile.py [voxel]"""
import sys
from pathlib import Path
ROOT_ = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(ROOT_ / 'experiments/x1-window-tile/source')]
from generate_x3_tile import *
import generate_x3_tile as T
HERE = Path(__file__).resolve().parent; OUTDIR = HERE.parent / 'STLs'; SEAT, GAP, YAW = 8.0, .3, 45
B_ = lambda s: M.batch_boolean(s, ADD)
#        across  r   length slide yaw   bottom row, then the ones lying in the valleys
LOW = [(-47,  7.5, 104,  -6,  1.5), (-30.5, 10, 126, 5, -1), (-9.5, 11.5, 138, -4, .6), (13.5, 11.8, 128, 7, -.8), (35, 10, 116, -7, 1.2), (51, 7, 92, 6, -2)]
HIGH = [(1, 2, 9.5, 106, 8, 0), (2, 3, 11.0, 111, 0, 0), (3, 4, 8.5, 90, 4, 0)]     # rests between low logs a and b
SINK = .55                           # low log axis sits this many radii above the seat

def bark_log(L, r, seed, deep=1.):
    """Along y. Uneven girth, long split bark ridges, a few knots, growth rings on sawn ends."""
    g = np.random.default_rng(seed); n = int(max(96, r * 13)); k = int(L / .9); th = np.arange(n) * 2 * np.pi / n; u = np.linspace(-L / 2, L / 2, k + 1); Th, U = np.meshgrid(th, u); p = g.uniform(0, 6.28, 9)
    wob = Th + .10 * np.sin(U / 13 + p[0]) + .05 * np.sin(U / 5.1 + p[1]); m = max(int(r * 1.5), 9); ridge = np.abs(np.sin(m * wob / 2 + .9 * np.sin(U / 9 + 2 * Th + p[2]))) ** .7; plate = .5 + .5 * np.sin(U / 4.3 + 3 * np.sin(m // 2 * Th + p[3]) + p[4])
    rad = r * (1 + .022 * np.sin(2 * Th + p[5] + U / 40) + .016 * np.sin(3 * Th + p[6] - U / 23)) - deep * (.85 * (1 - ridge) + .28 * plate * ridge)
    for _ in range(3):
        a, b, s = g.uniform(.2, 2.9), g.uniform(-L / 2.6, L / 2.6), r * g.uniform(.17, .26); d = ((np.angle(np.exp(1j * (Th - a))) * r) ** 2 + (U - b) ** 2) / s ** 2; rad += 1.1 * np.exp(-d ** 2) - .7 * np.exp(-(d * 5))
    e = np.minimum(U + L / 2, L / 2 - U); rad -= .9 * np.clip(1 - e / 1.0, 0, 1)
    V = np.stack([rad * np.cos(Th), U, rad * np.sin(Th)], -1).reshape(-1, 3); a = np.arange(k)[:, None] * n + np.arange(n); b = np.arange(k)[:, None] * n + (np.arange(n) + 1) % n; i = np.arange(n); j = (i + 1) % n; q = len(V); V = np.vstack([V, [[0, u[0], 0], [0, u[-1], 0]]])
    F = np.concatenate([np.stack([a, b, a + n], -1).reshape(-1, 3), np.stack([b, b + n, a + n], -1).reshape(-1, 3), np.stack([np.full(n, q), j, i], -1), np.stack([np.full(n, q + 1), k * n + i, k * n + j], -1)])
    m = M(m3.Mesh(V.astype('f4'), F.astype('u4'))); m = m if m.volume() > 0 else M(m3.Mesh(V.astype('f4'), F[:, ::-1].astype('u4'))); assert m.status() == m3.Error.NoError, m.status()
    cut = [(M.cylinder(1.0, r * w + .32, r * w + .32, 64, True) - M.cylinder(3, r * w - .32, r * w - .32, 64, True)).rotate((90, 0, 0)).translate((g.uniform(-.06, .06) * r, s * L / 2, g.uniform(-.06, .06) * r)) for s in (-1, 1) for w in (.2, .42, .63, .8)]
    return m - B_(cut)

def rows():
    out = [(x, SEAT + SINK * r, r, L, s, w) for x, r, L, s, w in LOW]
    for a, b, r, L, s, w in HIGH:
        (x1, z1, r1), (x2, z2, r2) = out[a][:3], out[b][:3]; d = np.hypot(x2 - x1, z2 - z1); A, C = r1 + r - .9, r2 + r - .9; t = (A * A - C * C + d * d) / (2 * d); h = np.sqrt(A * A - t * t); ux, uz = (x2 - x1) / d, (z2 - z1) / d
        out.append((x1 + t * ux - h * uz, z1 + t * uz + h * ux, r, L, s, w))
    return out
ROWS = rows()
def pile():
    m = B_([bark_log(L, r, 30 + i).rotate((0, 0, w)).translate((x, s, z)) for i, (x, z, r, L, s, w) in enumerate(ROWS)])
    # fill the hidden hollows under the upper logs so nothing prints in mid air
    fill = []
    for i, (a, b, *_) in enumerate(HIGH):
        q = [ROWS[a], ROWS[b], ROWS[6 + i]]; lo, hi = max(k[4] - k[3] / 2 for k in q) + 1.2, min(k[4] + k[3] / 2 for k in q) - 1.2
        fill.append(M.batch_hull([M.cube((.1, hi - lo, .1), True).translate((k[0], (lo + hi) / 2, k[1])) for k in q]))
    fill += [M.cube((ROWS[i + 1][0] - ROWS[i][0], min(ROWS[i][3], ROWS[i + 1][3]) - 12, 5)).translate((ROWS[i][0], (ROWS[i][4] + ROWS[i + 1][4]) / 2 - min(ROWS[i][3], ROWS[i + 1][3]) / 2 + 6, SEAT)) for i in range(5)]
    m = (m + B_(fill)).trim_by_plane((0, 0, 1), SEAT); return max(m.decompose(), key=lambda q: q.volume()).rotate((0, 0, YAW))
def seat():
    s = [M.batch_hull([M.cylinder(L + 2 * GAP, r + GAP, r + GAP, 48, True).rotate((90, 0, 0)).rotate((0, 0, w)).translate((x, sl, z + k)) for k in (0, 60)]) for x, z, r, L, sl, w in ROWS[:6]]
    box = [M.cube((ROWS[i + 1][0] - ROWS[i][0], min(ROWS[i][3], ROWS[i + 1][3]) - 11, 40)).translate((ROWS[i][0], (ROWS[i][4] + ROWS[i + 1][4]) / 2 - min(ROWS[i][3], ROWS[i + 1][3]) / 2 + 5.5, SEAT - .2)) for i in range(5)]
    return (B_(s + box).trim_by_plane((0, 0, 1), SEAT - .2)).rotate((0, 0, YAW))

T.BOULDERS = [
    Big(-66, -66, 27, 19, 19, 20, 35, 10, 61, joints=11, wear=.13, scars=2, flakes=1, cracks=1, split=.6), Big(66, 66, 24, 18, 20, 17, 12, -13, 67, joints=11, wear=.14, scars=2, flakes=1, cracks=1, split=.7),
    Big(-73, 73, 18, 11, 11, 12, -28, 12, 71, joints=10, wear=.12, scars=1, flakes=1, cracks=0), Big(73, -73, 19, 11, 11, 12, 20, -10, 73, joints=11, wear=.15, scars=1, flakes=1, cracks=0),
    Big(-42, -70, 17, 10, 8, 9, -30, 12, 31, joints=10, wear=.15, scars=1, flakes=0, cracks=0), Big(-71, -40, 16.5, 8, 10, 8, 15, -12, 37, joints=9, wear=.12, scars=1, flakes=0, cracks=0), Big(42, 70, 16, 9, 8, 8, 10, 14, 44, joints=10, wear=.14, scars=1, flakes=0, cracks=0),
]
g0, s0 = T.ground, T.scatter
def near(X, Y, F, h):
    G = F.copy(); c = np.cos(np.radians(YAW)); u, v = (X + Y) * c, (Y - X) * c; k = int((EDGE + .6 - Z0) / h)
    for x, z, r, L, s, w in ROWS[:6]: G[:, :, k - 1:k + 3] = np.minimum(G[:, :, k - 1:k + 3], (np.hypot(np.maximum(abs(u - x) - r, 0), np.maximum(abs(v - s) - L / 2, 0)) - 6 * ((abs(u - x) < r) & (abs(v - s) < L / 2)))[:, :, None])
    return G
T.ground = lambda X, Y, F, h: g0(X, Y, near(X, Y, F, h), h)
def sc(F, x0, h): n = F.shape[0]; X, Y = np.meshgrid(x0 + h * np.arange(n), x0 + h * np.arange(n), indexing='ij'); return s0(near(X, Y, F, h), x0, h)
T.scatter = sc
def big_log():
    """1 x 2 squares. Lift it off and put it down on any open base squares."""
    r = 17.5; W1, L1 = P - .5, 2 * P - .5; slab = rrect(W1, L1, 3.75).extrude(EDGE - 4.73).translate((0, 0, 4.73)) - B_([M.cylinder(4, .5, .8, 12).translate((x, y, EDGE - .6)) for x, y in np.random.default_rng(3).uniform((-19, -39), (19, 39), (26, 2))])
    l = bark_log(L1 - 2.5, r, 12, 1.25).rotate((0, 0, 1.2)).translate((.3, 0, EDGE + .22 * r)).trim_by_plane((0, 0, 1), EDGE - 1.2) ^ rrect(W1, L1, 3.75).extrude(80)
    stub = bark_log(14, 4.2, 5, .6).rotate((90, 0, 0)).rotate((0, 38, 0)).translate((9.5, 17, EDGE + .22 * r + 14)) ^ rrect(W1, L1, 3.75).extrude(80)
    m = slab + l + stub + at(foot(), cells(1, 2)); return max(m.decompose(), key=lambda q: q.volume())
if __name__ == '__main__':
    h = float(sys.argv[1]) if len(sys.argv) > 1 else .35; d = Path(sys.argv[2]) if len(sys.argv) > 2 else OUTDIR; p, b = pile(), big_log(); c = seat(); t = T.build(h) - c; t = max(t.decompose(), key=lambda q: q.volume())
    for n, m in (('Log_Pile_Ground_4x4_NESW10', t), ('Log_Pile_One_Piece', p), ('Big_Log_1x2', b)):
        q = m.bounding_box(); print(n, [round(q[k + 3] - q[k], 1) for k in range(3)], 'top', round(q[5], 1), 'cm3', round(m.volume() / 1000, 1), 'area', round(m.surface_area() / 100), 'bodies', len(m.decompose())); save(m, str(d / (n + '.stl')))
    print('pile against ground', round((p ^ t).volume(), 2), 'rows', [tuple(round(float(v), 1) for v in q[:3]) for q in ROWS])
