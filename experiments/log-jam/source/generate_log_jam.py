"""Log jam, 4 x 4: scattered logs over X3 rock and dirt, every side open at 10 mm. All mm, +Z up.
The logs print flat in wood filament and drop into their own hollows; dots under each log match dots in its hollow.
Run: python generate_log_jam.py [voxel]"""
import sys
from pathlib import Path
ROOT_ = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(ROOT_ / 'experiments/x1-window-tile/source'), str(ROOT_ / 'experiments/canyon-bridge/source')]
from generate_x3_tile import *
import generate_x3_tile as T
from generate_log_bridge import log
HERE = Path(__file__).resolve().parent; OUTDIR = HERE.parent / 'STLs'; GAP = .3
SOIL = 7.6                                         # undersides of the logs, above the feet
#        x    y  length r   yaw
LAY = [(-8, -30, 128, 9.2,  19),      # 1 the big trunk
       (46,  28, 98,  8.0, 112),      # 2
       (-32, 32, 86,  7.0,  62),      # 3
       (36, -42, 80,  6.0,  99),      # 4 leans on 1
       (-14, 55, 76,  5.6, 172),      # 5 leans on 3
       (-69, -3, 54,  6.0,  97),      # 6 across the west way in
       (-26,-71, 52,  5.8,  -5),      # 7
       (3,    9, 46,  5.5, -40),      # 8 broken piece in the middle
       (48,  42, 56,  5.0, 200)]      # 9 leans on 2, over the rock
OVER = {3: 0, 4: 2, 8: 1}             # which log each leaning one rests on
STUBS = {0: [(-34, 35), (20, -40)], 1: [(-22, 30)], 2: [(-14, -38)], 3: [(-12, 30)], 5: [(10, 25)], 6: [(8, 40)]}   # broken branches: along, lean
NOTCH = 3.2                           # how deep a leaning log is saddled onto the one below
def solve():
    out = [(x, y, SOIL + .8 * r, L, r, yaw, 0.) for x, y, L, r, yaw in LAY]
    for hi, lo in OVER.items():
        x, y, L, r, yaw = LAY[hi]; X, Y, _, R, Yaw = LAY[lo]; d, D = [np.array([np.cos(np.radians(q)), np.sin(np.radians(q))]) for q in (yaw, Yaw)]
        u = np.linalg.solve(np.stack([d, -D], 1), np.array([X - x, Y - y]))[0]; assert u > 0, ('turn log round, its low end must be the near one', hi, u)
        z0 = SOIL + .5 + .8 * r; t = np.arctan((SOIL + 1.8 * R + r - NOTCH - z0) / (u + L / 2)); out[hi] = (x, y, z0 + L / 2 * np.tan(t), L, r, yaw, np.degrees(t))
    return out
LOGS = solve()
B_ = lambda s: M.batch_boolean(s, ADD)
place = lambda m, l: m.rotate((0, -l[6], 0)).rotate((0, 0, l[5])).translate((l[0], l[1], l[2]))
flat = lambda r: -.80 * r                          # flat underside, from the axis
def ends(m, i, extra=0.):
    """Broken off at an angle."""
    L, r = LOGS[i][3:5]; e = np.random.default_rng(i).uniform(8, 20, 2) * [1, -1]
    for k, s in enumerate((-1, 1)): m = m.trim_by_plane((float(-s * np.cos(np.radians(e[k]))), float(np.sin(np.radians(e[k]))), 0.), -(L / 2 - 1.5 - r * .3 + extra))
    return m
def raw(i):
    x, y, z, L, r, yaw, tilt = LOGS[i]; m = log(L, r, 60 + i).rotate((0, 0, -90))
    for a, lean in STUBS.get(i, []): m += log(r * 1.5, r * .36, 90 + i + int(abs(a))).rotate((90, 0, 0)).translate((0, 0, r * 1.15)).rotate((lean, 0, 0)).translate((a, 0, 0))
    m = ends(m, i)
    m = m.trim_by_plane((0, 0, 1), flat(r)); return max(m.decompose(), key=lambda q: q.volume())
def dots(i, h, r=1.1): return B_([M.cylinder(h, r, r, 20, True).translate(((k - i / 2) * 3.4, 0, flat(LOGS[i][4]))) for k in range(i + 1)])
def hollow(i, up=60):
    """The log, slightly larger, swept straight up, so it drops in from above."""
    x, y, z, L, r, yaw, tilt = LOGS[i]; c = ends(M.cylinder(L + 6, r + GAP, r + GAP, 48, True).rotate((0, 90, 0)), i, .4).trim_by_plane((0, 0, 1), flat(r) - GAP); q = place(c, LOGS[i]); return M.batch_hull([q, q.translate((0, 0, up))])
def logs():
    out = [raw(i) - dots(i, 1.2) for i in range(len(LOGS))]; w = [place(m, l) for m, l in zip(out, LOGS)]
    for hi, lo in OVER.items():
        x, y, z, L, r, *_ = LOGS[lo]; cut = place(M.cylinder(L + 2, r + .3, r + .3, 48, True).rotate((0, 90, 0)), LOGS[lo]); w[hi] = max((w[hi] - cut).decompose(), key=lambda q: q.volume())
    return w
def unplace(m, l): return m.translate((-l[0], -l[1], -l[2])).rotate((0, 0, -l[5])).rotate((0, l[6], 0)).translate((0, 0, -flat(l[4])))

T.BOULDERS = [
    Big(63, -64, 27.5, 19, 17, 20, 35, 10, 61, joints=11, wear=.13, scars=2, flakes=1, cracks=1, split=.6), Big(-64, 64, 29, 20, 18, 22, 12, -13, 67, joints=11, wear=.14, scars=2, flakes=1, cracks=1, split=.7),
    Big(-65, -45, 21, 14, 12, 14, -28, 12, 71, joints=10, wear=.12, scars=2, flakes=1, cracks=0), Big(72, 71, 27, 14, 14, 18, 20, -10, 73, joints=11, wear=.15, scars=1, flakes=1, cracks=0),
    Big(15, 33, 24, 13, 12, 15, -30, 12, 31, joints=10, wear=.15, scars=1, flakes=1, cracks=0), Big(9, -67, 21, 13, 11, 12, 15, -12, 37, joints=9, wear=.12, scars=2, flakes=1, cracks=0),
    Big(67, -31, 20, 12, 13, 12, 10, 14, 44, joints=10, wear=.14, scars=1, flakes=1, cracks=0), Big(-29, -3, 24, 13, 12, 15, 40, 9, 52, joints=9, wear=.14, scars=1, flakes=1, cracks=0), Big(-8, 72, 16.5, 11, 8, 9, 5, -9, 83, joints=9, wear=.13, scars=1, flakes=0, cracks=0),
]
X3_ground, X3_scatter = T.ground, T.scatter
def with_logs(X, Y, F, h):
    """Field that also knows where the logs lie, so dirt banks up and stones collect against them."""
    G = F.copy(); z = Z0 + h * np.arange(F.shape[2])
    for x, y, zc, L, r, yaw, tilt in LOGS:
        c, s = np.cos(np.radians(yaw)), np.sin(np.radians(yaw)); u = (X - x) * c + (Y - y) * s; v = -(X - x) * s + (Y - y) * c; du = np.maximum(abs(u) - L / 2, 0); k = int((EDGE + .6 - Z0) / h)
        for n in (k - 1, k, k + 1, k + 2): zz = zc + np.clip(u, -L / 2, L / 2) * np.tan(np.radians(tilt)); G[:, :, n] = np.minimum(G[:, :, n], np.sqrt(du ** 2 + v ** 2 + np.maximum(zz - z[n], 0) ** 2) - r)
    return G
def ground(X, Y, F, h): return X3_ground(X, Y, with_logs(X, Y, F, h), h)
def scatter(F, x0, h):
    n = F.shape[0]; X, Y = np.meshgrid(x0 + h * np.arange(n), x0 + h * np.arange(n), indexing='ij'); return X3_scatter(with_logs(X, Y, F, h), x0, h)
T.ground, T.scatter = ground, scatter
def tile(h):
    m = T.build(h); body = m.trim_by_plane((0, 0, 1), 7.2); low = m.trim_by_plane((0, 0, -1), -7.2)
    cut = B_([hollow(i) for i in range(len(LOGS))]); m = m - (cut ^ M.cube((200, 200, 200), True).translate((0, 0, 107.0)))        # never cut below 7 mm
    m += (B_([place(dots(i, .9, .8), LOGS[i]).translate((0, 0, -GAP + .1)) for i in range(len(LOGS)) if LOGS[i][6] == 0]) ^ rrect(160, 160, 3).extrude(60).translate((0, 0, 6.9)))
    return B_([q for q in m.decompose() if q.volume() > 30])
def plate(w):
    """All logs lying flat, longest first, ready for one print."""
    y, out = 0., []
    for i in sorted(range(len(w)), key=lambda k: -LOGS[k][3]):
        m = unplace(w[i], LOGS[i]); b = m.bounding_box(); out.append(m.translate((-(b[0] + b[3]) / 2, y - b[1], -b[2]))); y += b[4] - b[1] + 5
    return B_(out).translate((0, -y / 2, 0))
if __name__ == '__main__':
    h = float(sys.argv[1]) if len(sys.argv) > 1 else .35; d = Path(sys.argv[2]) if len(sys.argv) > 2 else OUTDIR; w = logs(); t = tile(h); p = plate(w)
    for n, m in (('Log_Jam_Ground_4x4_NESW10', t), ('Log_Jam_Logs_All_9', p), ('Preview_Logs_In_Place', B_(w))):
        b = m.bounding_box(); print(n, [round(b[k + 3] - b[k], 1) for k in range(3)], 'top', round(b[5], 1), 'cm3', round(m.volume() / 1000, 1), 'bodies', len(m.decompose())); save(m.translate((0, 0, 0)), str((d if n[0] == 'L' else d) / (n + '.stl')))
    b = B_(w).bounding_box(); print('logs low point', round(b[2], 2)); print('overlap with ground', [round((q ^ t).volume(), 2) for q in w], 'log on log', [(i, j, round((w[i] ^ w[j]).volume(), 2)) for i in range(len(w)) for j in range(i) if (w[i] ^ w[j]).volume() > .01])
