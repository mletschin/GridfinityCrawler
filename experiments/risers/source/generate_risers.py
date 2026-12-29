"""1 x 2 risers with a Gridfinity top, and small 1 x 2 obstacles for the trail or for the top of a riser. All mm, +Z up.
riser21, riser42   rock sides, two Gridfinity sockets on top. They lift whatever sits on them by 21 or 42 mm, so trail level 10 becomes 31 or 52 (the canyon rim)
boulders, ledge, stump   1 x 2 obstacles. Long edges at 10 mm; the ledge steps up to 20.5 on its east side
base   4 x 4 frame with an M3 nut pocket at every inner corner. An M3 x 10 screw there clamps the corners of the risers around it
Trucks cross the short way, 42 mm deep and 84 mm wide.
Run: python generate_risers.py part [voxel] [out folder]"""
import sys
from pathlib import Path
ROOT_ = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(ROOT_ / 'experiments/x1-window-tile/source')]
from generate_x3_tile import *
from course import hole
OUTDIR = Path(__file__).resolve().parent.parent / 'STLs'
WX, WY = P / 2 - .25, P - .25                       # half outline, 41.5 x 83.5
RIM, LEDGE, POCKET = 3.6, 10.4, 3.7                 # socket wall above the seat; screw head seat; room round the head and driver
NAMES = dict(riser21='Riser_1x2_Up_21', riser42='Riser_1x2_Up_42', boulders='Boulders_1x2', ledge='Ledge_Step_1x2_W10_E20', stump='Tree_Stump_1x2', base='Riser_Base_4x4_M3_Nuts')
sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
OUT2 = rrect(2 * WX, 2 * WY, 3.75)

class Small(Rock):
    """A stone kept inside the 1 x 2 outline."""
    gap = 1.6
    def seat(s, top):
        h = s.reach / 22; n = 50; o = -h * (n - 1) / 2
        for _ in range(2):
            F = np.full((n, n, n), 1e9); c = s.c.copy(); s.c = np.zeros(3); add_stone(F, o, h, o, (0, 0, 0), (n, n, n), *s.args(True)); g = o + np.argwhere(F < 0) * h
            s.c = c; s.c[2] = top - g[:, 2].max(); v = g[g[:, 2] + s.c[2] > EDGE - 1]
            for q, w in ((0, WX - s.gap), (1, WY - s.gap)): s.c[q] = np.clip(s.c[q], -w - v[:, q].min(), w - v[:, q].max()) if np.ptp(v[:, q]) < 2 * w else -(v[:, q].min() + v[:, q].max()) / 2
class Face(Small): gap = .15
K = dict(joints=11, wear=.14, warp=.15, scars=2, flakes=1, cracks=1, split=.6)
S_ = lambda *a, **k: Small(*a, **{**K, **k})

def fields(h, z1):
    x0 = -WY - 4 * h - .013; n = int(2 * -x0 / h) + 2; ax = x0 + h * np.arange(n); X, Y = np.meshgrid(ax, ax, indexing='ij'); return x0, X, Y, np.full((n, n, int((z1 - Z0) / h)), 50.)
def solid(F, x0, h):
    drop_slivers(F, h); printable(F, h); F = gaussian_filter(np.clip(F, -2, 2), .7); F[:, :, 0] = np.minimum(F[:, :, 0], -h); F[0] = F[-1] = F[:, 0] = F[:, -1] = h; F[:, :, -1] = h; F = np.pad(F, ((0, 0), (0, 0), (1, 0)), constant_values=h)
    v, t, _, _ = marching_cubes(F.astype('f4'), 0., spacing=(h, h, h)); v += [x0, x0, Z0 - h]; m = M(m3.Mesh(v.astype('f4'), t[:, ::-1].astype('u4')))
    if m.volume() < 0: m = M(m3.Mesh(v.astype('f4'), t.astype('u4')))
    assert m.status() == m3.Error.NoError; return m.simplify(.02)
def finish(top, slab):
    m = (top ^ OUT2.extrude(90).translate((0, 0, Z0 + .3))) + OUT2.extrude(slab - 4.73).translate((0, 0, 4.73)) + at(foot(), cells(1, 2)); return max(m.decompose(), key=lambda q: q.volume())
def rim2(X, Y): a, b = WX - abs(X), WY - abs(Y); return np.minimum(a, b) - np.maximum(4 - abs(a - b), 0) ** 2 / 16

# --- risers ----------------------------------------------------------------
def riser(H, h, seed):
    """Boulders stacked round a core, a flat cap, two sockets, and a screw seat at each corner."""
    r = np.random.default_rng(seed); x0, X, Y, F = fields(h, H + RIM + 2); Z = Z0 + h * np.arange(F.shape[2])[None, None]; stones = []; n = 1 if H < 30 else 3; tall = (H - 6) / n
    for lv in range(n):
        for sx in (-1, 1):                                      # long faces
            y = -WY + r.uniform(0, 5)
            while y < WY - 4:
                b = r.uniform(8, 15); a = r.uniform(8, 11); top = 8 + tall * (lv + 1) + r.uniform(-3, 2.5) + (2 if n == 1 else 0); stones.append(Face(sx * 30, y + b, min(top, H + 1), a, b, tall * r.uniform(.62, .85) + 2, r.uniform(-14, 14), r.uniform(-9, 9), seed * 40 + len(stones), **{**K, 'wear': r.uniform(.08, .17), 'joints': int(r.integers(9, 13))})); y += 2 * b * r.uniform(.78, .95)
        for sy in (-1, 1):                                      # ends
            for x in (-9, 8): stones.append(Face(x + r.uniform(-3, 3), sy * 60, min(8 + tall * (lv + 1) + r.uniform(-3, 2), H + 1), r.uniform(9, 12), r.uniform(8, 11), tall * .75 + 2, r.uniform(-20, 20), r.uniform(-9, 9), seed * 40 + len(stones), **K))
    for s in stones: s.into(F, x0, h)
    n3 = np.empty_like(X); fill_noise(n3, X * 1.3 + seed, Y * 1.3); core = np.maximum(abs(X) - WX, abs(Y) - WY)[:, :, None] + 5.2 + .9 * n3[:, :, None] + .8 * np.sin(Z / 2.3 + 2 * n3[:, :, None]); F = -np.logaddexp(-F / .5, -core / .5) * .5
    # cap: solid where the socket needs it, chipped along the outside, with an uneven top edge
    n4 = np.empty_like(X); fill_noise(n4, X * 3.1 - seed, Y * 3.1); chip = np.clip(.45 + .75 * n4[:, :, None] + .35 * np.sin(Z * 1.7 + 5 * n3[:, :, None]), 0, 1.25)
    box = np.maximum(np.maximum(abs(X) - WX, abs(Y) - WY)[:, :, None] + chip, H - 1.6 - Z); F = np.minimum(F, box); F = np.maximum(F, Z - (H + RIM - .75 + .75 * np.clip(1.6 * n4[:, :, None] + .3, -1, 1)))
    m = finish(solid(F, x0, h), SLAB_TOP).trim_by_plane((0, 0, -1), -(H + RIM)); m -= at(hole().trim_by_plane((0, 0, 1), 0), cells(1, 2)).translate((0, 0, H))
    sq = rrect(2 * WX, 2 * WY, .8); pad = M.batch_hull([OUT2.extrude(.01).translate((0, 0, 4.9)), sq.extrude(.01).translate((0, 0, 6.6)), sq.extrude(.01).translate((0, 0, LEDGE - .01))])     # squarer corners give the screw head more to hold
    m += M.batch_boolean([M.cylinder(LEDGE - 4.9, 6, 6, 48).translate((sx * P / 2, sy * P, 4.9)) for sx in (-1, 1) for sy in (-1, 1)], ADD) ^ pad     # solid seat under each screw head
    m -= M.batch_boolean([M.cylinder(80, POCKET, POCKET, 48).translate((sx * P / 2, sy * P, LEDGE)) for sx in (-1, 1) for sy in (-1, 1)], ADD)
    m -= M.batch_boolean([M.cylinder(12, 1.75, 1.75, 32).translate((sx * P / 2, sy * P, 0)) for sx in (-1, 1) for sy in (-1, 1)], ADD)
    return max(m.decompose(), key=lambda q: q.volume())

# --- small obstacles -------------------------------------------------------
def obstacle(h, rocks, G0, extra=None, seed=7, z1=44., counts=((7, 2.6, 4.2, 5.), (22, 1.5, 2.6, 4.), (34, 1., 1.5, 6.)), high_east=False):
    x0, X, Y, F = fields(h, z1); Z = Z0 + h * np.arange(F.shape[2])[None, None]; G = G0(X, Y)
    for b in rocks: b.into(F, x0, h)
    if extra is not None: F = np.minimum(F, extra(X, Y, Z))
    lev = lambda d: np.take_along_axis(F, np.clip(((G + d - Z0) / h).astype(int), 0, F.shape[2] - 1)[:, :, None], 2)[:, :, 0]
    n = np.empty_like(X); fill_noise(n, X + 40 * seed, Y); near = np.clip(lev(.5), 0, 12); inner = ease((rim2(X, Y) - .4) / 4.5); G = G + np.maximum(1.1 * n + .8 * np.exp(-near / 1.8) - .45, -1.5) * inner
    gap = lev(.8); r = np.random.default_rng(seed); small, placed = [], []; gx, gy = np.gradient(G0(X, Y), h); steep = np.hypot(gx, gy)
    for count, lo, hi, reach in counts:
        c = tries = 0
        while c < count and tries < 9000:
            tries += 1; a = r.uniform(lo, hi); x, y = r.uniform(-WX + a + 1.1, WX - a - 1.1), r.uniform(-WY + a + 1.1, WY - a - 1.1); i, j = int((x - x0) / h), int((y - x0) / h); d = gap[i, j]
            if steep[i, j] > .5 or d < -.4 * a or r.random() > np.exp(-max(d, 0) / reach) or any(np.hypot(x - u, y - v) < .85 * (a + b) for u, v, b in placed): continue
            placed.append((x, y, a)); c += 1; small.append(Small(x, y, G[i, j] + a * r.uniform(.4, .95), a, a * r.uniform(.62, .95), a * r.uniform(.55, .85), r.uniform(0, 180), r.uniform(-25, 25), 3000 + len(small), joints=int(r.integers(7, 11)), wear=r.uniform(.1, .19), scars=int(a > 2.9), flakes=0, cracks=0, rough=min(1., a / 5)))
    lean = lambda e: 1.6 * np.maximum(e - .5, 0)
    side = np.minimum(np.minimum(lean(WX + X), lean(WY - abs(Y))), lean(WX - X) if not high_east else 99.)[:, :, None]; top = lambda A: np.where(Z > EDGE + .3, np.maximum(A, (Z - EDGE - .15 - side) * .53), A)
    F = top(F); k = .8; F = -k * np.logaddexp(-F / k, -(Z - G[:, :, None]) * .85 / k)
    for b in small: b.into(F, x0, h)
    if high_east: F = np.where(X[:, :, None] > WX - 5, np.maximum(F, (Z - 20.6 - np.maximum(WX - X[:, :, None] - .5, 0) * 1.2) * .6), F)
    return finish(solid(top(F), x0, h), SLAB_TOP)
flat = lambda X, Y: np.full(X.shape, EDGE)
def boulders(h): return obstacle(h, [S_(-1, -19, 28, 15, 19, 17, 14, 8, 5, joints=13, wear=.18), S_(3, 17, 23.5, 13, 15, 13, -28, -12, 9, wear=.16, flakes=2), S_(-9, 34, 17.5, 9, 7, 9, 15, 10, 23), S_(11, -37, 16, 8, 6, 8, 20, -9, 31), S_(13, 1, 17, 6, 8, 8, -20, 12, 37), S_(-13, 4, 16, 6, 7, 7, 30, -10, 44)], flat, seed=7)
def ledge(h):
    def w(X, Y, s, k): n = np.empty_like(X); fill_noise(n, X * s + 31 * k, Y * s - 17 * k); return n
    def G(X, Y):
        q = X + 3.4 * w(X, Y, .8, 5) + 1.4 * w(X, Y, 1.9, 6) + .06 * Y; z = 10 + 5.2 * sm(-11.5, -8.5, q) + 5.3 * sm(-1.5, 1.5, q) + 1.1 * w(X, Y, .7, 7) * sm(-9, 0, X) * sm(0, 6, WX - X)
        return np.minimum(z, 10 + np.maximum(WY - abs(Y) - 2.6 - 3. * w(X, Y, 1.3, 8), 0) * 1.9)
    rk = [S_(-5, -28, 19.5, 8, 11, 9, 8, -6, 15, wear=.09), S_(-3, -5, 16.8, 9, 12, 8, -10, 5, 61, wear=.09), S_(-6, 20, 20.5, 8, 10, 10, 12, -7, 67, wear=.1), S_(9, 32, 24, 9, 8, 11, 20, 8, 71), S_(8, -33, 22.5, 8, 7, 10, -15, 10, 73)]
    return obstacle(h, rk, G, seed=11, high_east=True)
def stump(h):
    r = np.random.default_rng(4); roots = []
    for a, L in ((78, 30), (118, 22), (172, 13), (232, 23), (281, 31), (330, 19), (22, 17)):
        a = np.radians(a); p = np.array([8 * np.cos(a), 8 * np.sin(a), 17.5]); pts = [p]; k = 6
        for i in range(k): a += r.normal(0, .16); p = p + np.array([np.cos(a), np.sin(a), 0]) * L / k; q = p.copy(); q[2] = 17.5 - 8.6 * ((i + 1) / k) ** .75; pts.append(q)
        roots.append((np.array(pts), np.linspace(5.6, 1.9, k + 1)))
    def body(X, Y, Z):
        X, Y = X[:, :, None], Y[:, :, None]; th = np.arctan2(Y, X); R = np.hypot(X, Y); wob = th + .12 * np.sin(Z / 5.) ; bark = .95 * (1 - np.abs(np.sin(9.5 * wob + 1.1 * np.sin(Z / 6 + 2 * th))) ** .6) + .3 * np.sin(Z / 1.9 + 3 * np.sin(5 * th))
        rad = 12.4 + .9 * np.sin(2 * th + .6) + .5 * np.sin(3 * th) + 5.5 * np.exp(-(Z - 10) / 4.2) * (.6 + .4 * np.sin(7 * th + 1)); tilt = Z - 27.
        t = np.maximum(R - rad + bark, tilt); t = np.maximum(t, np.minimum(tilt + 3., -(X * .8 + Y * .6 - 6.5 - .3 * np.sin(Y * 2.1)) * .9 * -1))    # sawn face with a lower, torn side
        for pts, rr in roots:
            for a, b, ra, rb in zip(pts, pts[1:], rr, rr[1:]):
                d = b - a; u = np.clip(((X - a[0]) * d[0] + (Y - a[1]) * d[1] + (Z - a[2]) * d[2]) / (d @ d), 0, 1); q = np.sqrt((X - a[0] - u * d[0]) ** 2 + (Y - a[1] - u * d[1]) ** 2 + (Z - a[2] - u * d[2]) ** 2) - (ra + (rb - ra) * u); s = 1.6; m = np.clip(.5 + .5 * (q - t) / s, 0, 1); t = q * (1 - m) + t * m - s * m * (1 - m)
        return t + .25 * np.sin(5 * th + Z)
    m = obstacle(h, [], flat, body, seed=13); rings = [M.cylinder(3, w + .33, w + .33, 64) - M.cylinder(3, w - .33, w - .33, 64) for w in (2, 4.2, 6.2, 8.3, 10.2)]
    return m - M.batch_boolean([q.translate((.5, -.3, z)) for q, z in zip(rings, [26.3] * 5)], ADD)

def nut_base(): return base(4, 4) - at(nut_trap(), [(x, y) for x in (-P, 0, P) for y in (-P, 0, P)])
MAKE = dict(riser21=lambda h: riser(21, h, 3), riser42=lambda h: riser(42, h, 5), boulders=boulders, ledge=ledge, stump=stump, base=lambda h: nut_base())
if __name__ == '__main__':
    k = sys.argv[1]; h = float(sys.argv[2]) if len(sys.argv) > 2 else .28; d = Path(sys.argv[3]) if len(sys.argv) > 3 else OUTDIR; m = MAKE[k](h); b = m.bounding_box(); save(m, str(d / (NAMES[k] + '.stl')))
    v, a = m.volume() / 1000, m.surface_area() / 100; s = min(v, a * .1); print(NAMES[k], [round(b[q + 3] - b[q], 1) for q in range(3)], 'cm3', round(v), 'about g', round(1.24 * (s + .13 * (v - s))), 'bodies', len(m.decompose()))
