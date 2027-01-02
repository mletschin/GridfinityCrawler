"""Two 4 x 4 tiles in the X3 rock style. All mm, +Z up.
turn   Off-camber corner, west to north at 10 mm. The inside of the bend is high, so the trail tips the truck outward.
steps  Rock-step climb. East and south start at 10 mm, uneven ledges lead up to the west edge at 52 mm, the canyon rim.
steps2 Same climb, but the 52 mm top keeps its full width at the west edge, so it meets the climb and canyon tiles.
Run: python generate_rock_tiles.py turn|steps|steps2 [voxel] [out folder]"""
import sys
from pathlib import Path
ROOT_ = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(ROOT_ / 'experiments/x1-window-tile/source')]
from generate_x3_tile import *
import generate_x3_tile as T
OUTDIR = Path(__file__).resolve().parent.parent / 'STLs'; NAMES = dict(turn='Off_Camber_Turn_4x4_WN10', steps='Rock_Steps_4x4_ES10_W52', steps2='Rock_Steps_4x4_ES10_W52_v2')
WIDE = False                          # True for steps2
sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def wob(X, Y, s, k): n = np.empty_like(X); fill_noise(n, X * s + 31 * k, Y * s - 17 * k); return n

TILT = 19.                            # degrees, steepest cross slope of the turn
def turn_height(X, Y):
    x, y = X + W, W - Y; r = np.hypot(x, y); a = np.degrees(np.arctan2(y, x)); k = sm(4, 34, a) * sm(4, 34, 90 - a)       # flat at both doors, full tilt in the middle
    bank = np.clip(124 - r, 0, 88) * np.tan(np.radians(TILT)); return EDGE + k * (bank + 1.3 * wob(X, Y, .55, 2)) * sm(0, 20, rim(X, Y))

STEP = [(126, 10), (101, 21), (75, 31), (50, 43), (25, 52)]        # distance from the top edge where each ledge starts, its height
def step_height(X, Y):
    bend = sm(14, 70, X + W) if WIDE else 1.                                                                              # v2: ledges run straight across near the top
    q = (X + W) + bend * (.62 * np.maximum(-14 - Y, 0) + .30 * np.maximum(Y - 34, 0)); q = q + 6.5 * wob(X, Y, .42, 5) + 3.2 * wob(X, Y, 1.1, 6); h = np.full(X.shape, 10.)
    for (d, z), (_, z0) in zip(STEP[1:], STEP): h = h + (z - z0) * sm(-d - 3.0, -d + 3.0, -q)
    tread = 1.5 * wob(X, Y, .5, 7) * sm(12, 22, h) * sm(0, 14, X + W)                                                    # ledges are not level
    s, n, e = Y + W, W - Y, W - X; lean = 2.1 + 7 * (1 - sm(14, 60, X + W)) * WIDE; side = lambda d, t: 10 + np.maximum(d - t, 0) * lean                                   # leans back from the other edges
    return np.minimum(np.minimum(h + tread, side(s, 2.5 + 1.2 * wob(X, Y, .9, 8))), np.minimum(side(n, 1.5), side(e, 1.5)))
HEIGHT = dict(turn=turn_height, steps=step_height, steps2=step_height)

R_ = lambda *a, **k: Big(*a, **{**dict(joints=9, wear=.09, warp=.12, scars=2, flakes=1, cracks=1, split=.7), **k})
def turn_rocks():
    return [R_(-51, 52, 53, 17, 16, 20, 40, -10, 9, joints=12, wear=.15), R_(-62, 27, 35, 10, 12, 13, 10, 12, 15), R_(-27, 63, 37, 12, 10, 13, 5, -12, 23),       # high inside of the bend
            R_(58, -58, 34, 23, 22, 24, 30, 10, 61, joints=12, wear=.15), R_(68, -14, 22, 12, 18, 14, 12, -9, 67, joints=10), R_(14, -68, 23, 18, 12, 14, -8, 12, 71, joints=10), R_(72, 30, 19, 9, 14, 11, -10, 9, 73), R_(-28, -72, 18, 12, 9, 10, 14, -10, 31),   # catch rocks outside
            R_(33, -30, 17.5, 11, 10, 9, 25, 9, 37), R_(-8, 6, 34, 11, 9, 11, -35, 8, 44), R_(12, 30, 26.5, 9, 10, 9, 20, -12, 52), R_(-32, -16, 27, 10, 9, 10, 60, 10, 83), R_(4, -18, 21, 8, 10, 8, 5, 12, 89), R_(36, 14, 18, 8, 9, 8, -40, 9, 97)]
def step_rocks():
    r = np.random.default_rng(12); out = [R_(-58, 68, 70, 17, 13, 20, 15, -9, 9, joints=11, wear=.13), R_(-14, 70, 48, 17, 12, 17, -10, 10, 15), R_(30, 71, 34, 16, 11, 14, 8, -10, 23), R_(66, 66, 27, 16, 15, 16, 35, 10, 61, joints=11, wear=.14),
        R_(-64, -66, 47, 15, 13, 17, 20, 9, 67), R_(-34, -72, 30, 13, 10, 13, -12, 12, 71), R_(66, -62, 28, 16, 18, 16, -25, -10, 73, joints=11, wear=.14), R_(72, 28, 17, 9, 10, 9, 10, 10, 77)]
    for k, (d, z) in enumerate(STEP[1:]):                                       # broken slabs along every ledge, each a little higher or lower than the next
        y = -34 - 6 * k + r.uniform(-4, 4)
        while y < 60:
            b = r.uniform(9, 15); x = -W + d - 5 - .62 * max(-14 - (y + b), 0) - .30 * max(y + b - 34, 0) + r.uniform(-4, 4); a = r.uniform(9, 14); top = z + r.uniform(-1.5, 4.2) if k < 3 else z + r.uniform(-1.2, .8)
            if x - a > -W + 9 or k == 3: out.append(R_(max(x, -W + a + 11), y + b, top, a, b, r.uniform(9, 13), r.uniform(-22, 22), r.uniform(-7, 7), 400 + len(out), wear=r.uniform(.05, .10)))
            y += 2 * b * r.uniform(.8, 1.05)
    return out + [R_(48, -20, 16.5, 10, 12, 9, 30, 9, 501), R_(40, 28, 17, 11, 9, 9, -20, -9, 503), R_(16, -58, 16.5, 9, 10, 8, 15, 10, 505)]

def make(kind, h):
    global WIDE; WIDE = kind == 'steps2'; stairs = kind != 'turn'
    H = HEIGHT[kind]; T.BOULDERS = turn_rocks() if kind == 'turn' else step_rocks(); T.Z1 = 82. if stairs else 60.
    def ground(X, Y, F, h_):
        G = H(X, Y); n = np.empty_like(X); fill_noise(n, X, Y); i = np.clip(((G + .5 - Z0) / h_).astype(int), 0, F.shape[2] - 1); near = np.clip(np.take_along_axis(F, i[:, :, None], 2)[:, :, 0], 0, 12)
        return G + np.maximum(1.0 * n + .8 * np.exp(-near / 1.8) - .45, -1.6) * ease((rim(X, Y) - .4) / 6)
    def scatter(F, x0, h_):
        r = np.random.default_rng(177); out, placed = [], []; n = F.shape[0]; ax = x0 + h_ * np.arange(n); X, Y = np.meshgrid(ax, ax, indexing='ij'); G = H(X, Y); gx, gy = np.gradient(G, h_); steep = np.hypot(gx, gy)
        for count, lo, hi, reach in ((40, 3.0, 5.6, 5.), (110, 1.8, 3.0, 4.), (150, 1.2, 1.8, 5.)):
            c = tries = 0
            while c < count and tries < 20000:
                tries += 1; a = r.uniform(lo, hi); x, y = r.uniform(-W + a + 1.2, W - a - 1.2, 2); i, j = int((x - x0) / h_), int((y - x0) / h_); g = G[i, j]; d = F[i, j, min(int((g + .8 - Z0) / h_), F.shape[2] - 1)]
                if steep[i, j] > .6 or d < -.4 * a or r.random() > np.exp(-max(d, 0) / reach) or any(np.hypot(x - u, y - v) < .85 * (a + b) for u, v, b in placed) or (stairs and x < -W + 12): continue
                placed.append((x, y, a)); c += 1; out.append(Big(x, y, g + a * r.uniform(.4, .95), a, a * r.uniform(.62, .95), a * r.uniform(.55, .85), r.uniform(0, 180), r.uniform(-25, 25), 2000 + len(out), joints=int(r.integers(7, 11)), wear=r.uniform(.1, .19), scars=int(a > 2.9), flakes=int(a > 2.9), cracks=0, rough=min(1., a / 5)))
        return out
    T.ground, T.scatter = ground, scatter
    if stairs: T.keep_edge = edge_steps if not WIDE else (lambda *a: edge_steps(*a, 7.))
    return T.build(h)

@njit(cache=True, parallel=True)
def edge_steps(F, z0, h, x0, w, extra=0.):
    """As in the X3 tile, but the west edge is a 52 mm face with a clear lane at the top."""
    for i in prange(F.shape[0]):
        for j in range(F.shape[1]):
            x = x0 + i * h; y = x0 + j * h; e = min(w - x, w - abs(y)); f = x + w; t = min(max((f - 14) / 46, 0.), 1.); k = 1.6 + extra * (1 - t * t * (3 - 2 * t)) * (w - abs(y) < w - x)
            for n in range(F.shape[2]):
                z = z0 + n * h
                if z > EDGE + .3: F[i, j, n] = smax(F[i, j, n], (z - EDGE - .15 - k * max(e - .5, 0)) / np.sqrt(1 + k * k), .5)
                if z > 52.3: F[i, j, n] = smax(F[i, j, n], (z - 52.1 - .55 * max(f - .5, 0)) * .8, .5)
if __name__ == '__main__':
    k = sys.argv[1]; h = float(sys.argv[2]) if len(sys.argv) > 2 else .35; d = Path(sys.argv[3]) if len(sys.argv) > 3 else OUTDIR; m = make(k, h); b = m.bounding_box(); save(m, str(d / (NAMES[k] + '.stl')))
    print(NAMES[k], [round(b[q + 3] - b[q], 1) for q in range(3)], 'cm3', round(m.volume() / 1000), 'area cm2', round(m.surface_area() / 100), 'bodies', len(m.decompose()))
