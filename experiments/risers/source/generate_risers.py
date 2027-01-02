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
import generate_x3_boulder as BB
OUTDIR = Path(__file__).resolve().parent.parent / 'STLs'
WX, WY = P / 2 - .25, P - .25                       # half outline, 41.5 x 83.5
RIM, LEDGE, POCKET = 3.6, 10.4, 3.7                 # socket wall above the seat; screw head seat; room round the head and driver
NAMES = dict(riser21='Riser_1x2_Up_21_v2', riser42='Riser_1x2_Up_42_v2', boulders='Boulders_1x2', ledge='Ledge_Step_1x2_W10_E20', stump='Tree_Stump_1x2', logs='Crossed_Logs_1x2', base='Riser_Base_4x4_M3_Nuts')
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
class Wall(Small): gap = -1.7                       # pushed out past the outline, then worn back to it, so boulders keep a broad face from base to top edge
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
@njit(cache=True, parallel=True)
def wear_noise(N, x0, h, z0, s):
    for i in prange(N.shape[0]):
        for j in range(N.shape[1]):
            for k in range(N.shape[2]):
                x, y, z = x0 + i * h, x0 + j * h, z0 + k * h; N[i, j, k] = .6 * noise(x * .09, y * .09, z * .11, 700 + s) + .5 * noise(x * .2, y * .2, z * .24, 710 + s) + .18 * noise(x * .5, y * .5, z * .5, 720 + s)

def riser(H, h, seed):
    """An outcrop: boulders of mixed height round a core, some running from the base to the top edge. The two sockets are sunk into it."""
    global Z0
    Z0 = BB.Z0 = 3.4; LO, HI = 4.75, H + RIM; r = np.random.default_rng(seed); x0, X, Y, F = fields(h, HI + 3); Z = Z0 + h * np.arange(F.shape[2])[None, None]; stones, tips = [], []
    def column(face, at_, b, full):
        """Stones above one stretch of wall: one tall one, or a few stacked with uneven joints."""
        k = 1 if full else (2 if H < 30 else int(r.integers(2, 4))); cut = np.sort(np.clip(np.linspace(LO, HI, k + 1) + r.uniform(-.16, .16, k + 1) * (HI - LO), LO, HI)); cut[0], cut[-1] = LO, HI
        for i, (lo, hi) in enumerate(zip(cut, cut[1:])):
            c = (hi - lo) / 2; d = r.uniform(8, 11); w = b * r.uniform(.95, 1.2); top = hi + (r.uniform(1., 3.) if full else r.uniform(-2.8, 1.8) if i == k - 1 else r.uniform(.5, 2)); x, y = (face * 30, at_ + r.uniform(-1, 1)) if abs(face) == 1 else (at_, face * 30)
            q = dict(K, wear=r.uniform(.07, .15), warp=r.uniform(.13, .19), joints=int(r.integers(9, 13)), split=r.uniform(.4, .8)); a_, b_ = (d, w) if abs(face) == 1 else (w, d)
            stones.append(Wall(x, y, top, a_, b_, c * r.uniform(1.15, 1.35) + 2.5, r.uniform(-13, 13), r.uniform(-7, 7), seed * 60 + len(stones), **q))
    for sx in (-1, 1):
        y, was = -WY + 1, bool(r.integers(2))
        while y < WY - 5: b = r.uniform(7, 13); was = not was if r.random() < .8 else was; column(sx, y + b, b, was); was and tips.append((sx, y + b, b * .8)); y += 2 * b * r.uniform(.82, .96)
    for sy in (-2, 2): column(sy, -8 + r.uniform(-2, 2), 10, sy > 0); column(sy, 9 + r.uniform(-2, 2), 9, sy < 0)
    for sx in (-1, 1):
        for sy in (-1, 1): stones.append(Wall(sx * 30, sy * 60, HI + r.uniform(-7, 2) if r.random() < .6 else LEDGE + r.uniform(3, 7), r.uniform(8, 10), r.uniform(8, 10), H * .62 if H < 30 else r.uniform(16, 27), r.uniform(0, 90), r.uniform(-6, 6), seed * 60 + len(stones), **dict(K, wear=.12)))      # corners
    for s in stones: s.into(F, x0, h)
    n3, n4 = np.empty_like(X), np.empty_like(X); fill_noise(n3, X * 1.3 + seed, Y * 1.3); fill_noise(n4, X * 1.9 - seed, Y * 1.9); D = np.maximum(abs(X) - WX, abs(Y) - WY)[:, :, None]; n3, n4 = n3[:, :, None], n4[:, :, None]
    rough = np.empty_like(F); wear_noise(rough, x0, h, Z0, seed); face_ = D + .15 + np.clip(.7 + 2.1 * rough, 0, np.where(Z > H - 2, .45, 2.6)); F = np.logaddexp(F / .35, face_ / .35) * .35          # the outline is a rough, weathered face, not a cut
    core = D + 5.4 + 1.1 * n3 + .8 * np.sin(Z / 2.3 + 3 * n3); F = -np.logaddexp(-F / .5, -core / .5) * .5
    shelf = np.maximum(D + np.clip(2.1 + 1.6 * n4 + .5 * np.sin(Z + 4 * n3), .9, 2.9), np.maximum(H - 2 + 1.2 * n3 - Z, Z - (H + .9 + 1.6 * n4))); F = np.minimum(F, shelf)      # what the socket floor needs, broken back between the boulders
    tooth = np.full(X.shape, -9.)                                       # the tips of the tall boulders stand up along the long sides and stop the piece on top from sliding under a truck
    for sx, y, w in tips: tooth = np.maximum(tooth, np.where(X * sx > 0, 4.6 - 7 * np.abs((Y - y) / w) ** 2.6 + .8 * n4[:, :, 0], -9))
    tooth = np.where(abs(Y) < WY - 5, tooth, -9.)[:, :, None]
    tip = np.logaddexp((D + .3 + np.clip(.3 + 1.5 * rough, 0, 1.6) * np.clip((H + .6 - Z) / 1.5, .25, 1) + .42 * np.maximum(H - 1.5 - Z, 0)) / .5, (Z - H - tooth) * .7 / .5) * .5
    F = -np.logaddexp(-F / .6, -tip / .6) * .6; F = np.maximum(F, Z - (HI + 1.5)); top = (solid(F, x0, h) ^ OUT2.extrude(90).translate((0, 0, LO - .02))).trim_by_plane((0, 0, -1), -HI); m = top + at(foot(), cells(1, 2)); Z0 = BB.Z0 = 7.
    corners = [(sx * P / 2, sy * P) for sx in (-1, 1) for sy in (-1, 1)]; each = lambda q, z=0: M.batch_boolean([q.translate((x, y, z)) for x, y in corners], ADD)
    sq = rrect(2 * WX, 2 * WY, .8); pad = M.batch_hull([OUT2.extrude(.01).translate((0, 0, 4.7)), sq.extrude(.01).translate((0, 0, 6.4)), sq.extrude(.01).translate((0, 0, LEDGE - .01))])
    m += each(M.cylinder(LEDGE - 4.7, 6., 4.2, 40), 4.7) ^ pad                                      # squarer corners give the screw head more to hold
    m = m - at(hole().trim_by_plane((0, 0, 1), 0), cells(1, 2)).translate((0, 0, H)) - each(M.cylinder(80, POCKET, POCKET, 48), LEDGE) - each(M.cylinder(12, 1.75, 1.75, 32))
    low = m.trim_by_plane((0, 0, -1), -H); rim = []; below = low.slice(H - .02)                     # rebuild the thin socket wall in 0.1 mm layers without crumbs or fins under 0.8 mm
    for z in np.arange(H, HI - .01, .1):
        c = m.slice(float(z + .05)); c = c.offset(-.4, m3.JoinType.Round).offset(.4, m3.JoinType.Round) ^ c ^ below.offset(.12, m3.JoinType.Round); c = m3.CrossSection.batch_boolean([q for q in c.decompose() if (q ^ below).area() > .5 and q.area() > 2] or [m3.CrossSection()], ADD); below = c
        if c.area() > 0: rim.append(c.extrude(.102).translate((0, 0, float(z) - .002)))
    m = low + M.batch_boolean(rim, ADD)
    return max(m.decompose(), key=lambda q: q.volume())

# --- small obstacles -------------------------------------------------------
def obstacle(h, rocks, G0, extra=None, seed=7, z1=44., counts=((7, 2.6, 4.2, 5.), (22, 1.5, 2.6, 4.), (34, 1., 1.5, 6.)), high_east=False, steep_side=1.6):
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
    lean = lambda e: steep_side * np.maximum(e - .5, 0)
    side = np.minimum(np.minimum(lean(WX + X), lean(WY - abs(Y))), lean(WX - X) if not high_east else 99.)[:, :, None]; top = lambda A: np.where(Z > EDGE + .3, np.maximum(A, (Z - EDGE - .15 - side) / np.hypot(1, steep_side)), A)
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

LOGS = [((-3, -2, 14.6), 7.6, 73, 103, 1.5, 3), ((3.5, 1.5, 22.6), 6.6, 74, 76, 13.5, 8)]      # centre, radius, length, heading, climb in degrees, seed. The second lies across the first with one end up
def log_axes(lg): (c, r, L, head, up, sd) = lg; a, b = np.radians([head, up]); d = np.array([np.cos(a) * np.cos(b), np.sin(a) * np.cos(b), np.sin(b)]); e = np.array([-np.sin(a), np.cos(a), 0]); return np.array(c, float), d, e, np.cross(d, e)
def crossed(h):
    """Two crossed logs. One side of the truck climbs high while the other stays low, so it twists."""
    def body(X, Y, Z):
        X, Y = X[:, :, None], Y[:, :, None]; t = np.full(np.broadcast_shapes(X.shape, Z.shape), 50.)
        for lg in LOGS:
            c, d, e, f = log_axes(lg); r, L, sd = lg[1], lg[2], lg[5]; x, y, z = X - c[0], Y - c[1], Z - c[2]; u = x * d[0] + y * d[1] + z * d[2]; v = x * e[0] + y * e[1]; w = x * f[0] + y * f[1] + z * f[2]
            R = np.hypot(v, w); th = np.arctan2(w, v); wob = th + .16 * np.sin(u / 11 + sd) + .07 * np.sin(u / 4.3); ridge = np.abs(np.sin(6.5 * wob + .8 * np.sin(u / 8 + 2 * th))) ** .6; rad = r * (1 + .035 * np.sin(2 * th + u / 19 + sd) + .03 * np.sin(u / 9 + sd)) - 1.05 * (1 - ridge) - .25 * np.sin(u / 2.1 + 3 * np.sin(5 * th))
            for k, (a, b) in enumerate(((1.1, -.22), (2.2, .27))): rad = rad + 1.5 * np.exp(-(((np.angle(np.exp(1j * (th - a))) * r) ** 2 + (u - b * L) ** 2) / 7) ** 1.5)            # knots
            q = np.maximum(R - rad, (np.abs(u) - L / 2 + .5 * np.maximum(R - r + 1.6, 0)) * .95); t = np.minimum(t, q)
        return t
    m = obstacle(h, [], flat, body, seed=17, steep_side=9.); cut = []
    for lg in LOGS:                                                                                         # growth rings on the sawn ends
        c, d, e, f = log_axes(lg); T3 = np.column_stack([e, f, d]); T3 = T3 if np.linalg.det(T3) > 0 else np.column_stack([-e, f, d])
        for s_ in (-1, 1):
            for w in (.24, .5, .74): o = c + d * s_ * lg[2] / 2; cut.append((M.cylinder(1.2, lg[1] * w + .3, lg[1] * w + .3, 48, True) - M.cylinder(3, lg[1] * w - .3, lg[1] * w - .3, 48, True)).transform(np.column_stack([T3, o])))
    m = m - M.batch_boolean(cut, ADD).trim_by_plane((0, 0, 1), EDGE + 2); return max(m.decompose(), key=lambda q: q.volume())

def nut_base(): return base(4, 4) - at(nut_trap(), [(x, y) for x in (-P, 0, P) for y in (-P, 0, P)])
MAKE = dict(riser21=lambda h: riser(21, h, 3), riser42=lambda h: riser(42, h, 5), boulders=boulders, ledge=ledge, stump=stump, logs=crossed, base=lambda h: nut_base())
if __name__ == '__main__':
    k = sys.argv[1]; h = float(sys.argv[2]) if len(sys.argv) > 2 else .28; d = Path(sys.argv[3]) if len(sys.argv) > 3 else OUTDIR; m = MAKE[k](h); b = m.bounding_box(); save(m, str(d / (NAMES[k] + '.stl')))
    v, a = m.volume() / 1000, m.surface_area() / 100; s = min(v, a * .1); print(NAMES[k], [round(b[q + 3] - b[q], 1) for q in range(3)], 'cm3', round(v), 'about g', round(1.24 * (s + .13 * (v - s))), 'bodies', len(m.decompose()))
