"""X3 organic boulder core. All mm, +Z up.

Run from anywhere: python generate_x3_boulder.py [voxel]   (numpy, manifold3d, numba, scipy, scikit-image)

Only the terrain above the body slab is new. Feet, outline, 10 mm edge, screw well and anchor
parts are imported from generate_x1.py, so the interface Mike test printed is unchanged.

How the rock is made. Every stone is its own signed distance field, not a height map:
  1. joint planes   granite breaks along joints, so each stone starts as an irregular block whose
                    planes are tangent to its own tilted ellipsoid
  2. weathering     the corners are worn round by a different amount on each stone, more on top
  3. warp           low frequency noise bends the planes, so no face stays flat or symmetric
  4. breakage       many shallow old chips, a few fresher scars, and thin sheets that have flaked off part of the surface
  5. cracks         one or two wandering joints that open and close along their length
  6. surface        four scales of noise and patches of pitting, all sized for a 0.4 mm nozzle
Stones are then bedded in uneven, silted ground, and anything a printer could not hold up is filled
from below, the way soil banks up under a real boulder.
"""
from generate_x1 import *
from numba import njit, prange
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter
from skimage.measure import marching_cubes

NAME = 'X3_Core_2x2_Organic_Boulders'
HALF = P - .25                       # 41.75, half of the 83.5 outline
VOXEL = .25
Z0, Z1 = 7.0, 31.0
SLAB_TOP = 8.0                       # solid body below the terrain, level with the screw seat
OVERHANG = 1.0                       # sideways growth per mm of height: 1.0 is 45 degrees
WELL_CLEAR = 5.0                     # no rock within this radius of the screw axis

# --- noise -----------------------------------------------------------------
@njit(cache=True, inline='always')
def _h(i, j, k, s):
    n = (i * 374761393 + j * 668265263 + k * 1274126177 + s * 974711) & 0xffffffff
    n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff
    n = ((n ^ (n >> 16)) * 2246822519) & 0xffffffff
    return n ^ (n >> 15)

@njit(cache=True, inline='always')
def _g(h, x, y, z):
    h &= 15
    u = x if h < 8 else y
    v = y if h < 4 else (x if h == 12 or h == 14 else z)
    return (u if h & 1 == 0 else -u) + (v if h & 2 == 0 else -v)

@njit(cache=True)
def noise(x, y, z, s):
    """Gradient noise, roughly -1 to 1."""
    i = int(np.floor(x)); j = int(np.floor(y)); k = int(np.floor(z)); x -= i; y -= j; z -= k
    u = x * x * x * (x * (x * 6 - 15) + 10); v = y * y * y * (y * (y * 6 - 15) + 10); w = z * z * z * (z * (z * 6 - 15) + 10)
    r = 0.
    for a in range(2):
        for b in range(2):
            for c in range(2):
                r += (u if a else 1 - u) * (v if b else 1 - v) * (w if c else 1 - w) * _g(_h(i + a, j + b, k + c, s), x - a, y - b, z - c)
    return r

@njit(cache=True, inline='always')
def sstep(a, b, x):
    t = min(max((x - a) / (b - a), 0.), 1.); return t * t * (3 - 2 * t)

@njit(cache=True, inline='always')
def smax(a, b, k):
    h = max(k - abs(a - b), 0.) / k; return max(a, b) + h * h * k * .25

# --- one stone -------------------------------------------------------------
@njit(cache=True)
def stone(x, y, z, c, S, N, D, k, warp, HN, HD, scars, SN, SD, flake, crack, CN, split, rough, seed, detail):
    x -= c[0]; y -= c[1]; z -= c[2]
    L = 1 / (S * 1.15)
    wx = x + warp * noise(x * L + 3.1, y * L, z * L, seed); wy = y + warp * noise(x * L, y * L + 7.7, z * L, seed + 1); wz = z + warp * .8 * noise(x * L, y * L, z * L + 1.3, seed + 2)
    if S > 5:                         # a second, tighter bend so faces dish and swell
        q = 2.3 * L; wx += .34 * warp * noise(x * q, y * q, z * q + 5, seed + 3); wy += .34 * warp * noise(x * q + 9, y * q, z * q, seed + 4)
    kk = k * (1 + .5 * sstep(-S * .3, S * .7, z))          # tops weather rounder than bases
    m = -1e9
    for i in range(len(D)): m = max(m, N[i, 0] * wx + N[i, 1] * wy + N[i, 2] * wz - D[i])
    t = 0.
    for i in range(len(D)): t += np.exp((N[i, 0] * wx + N[i, 1] * wy + N[i, 2] * wz - D[i] - m) / kk)
    f = m + kk * np.log(t)
    if not detail or f > 3.5: return f
    for i in range(len(HD)):          # old chips: many shallow, slightly dished facets worn into the round
        f = smax(f, HN[i, 0] * x + HN[i, 1] * y + HN[i, 2] * z - HD[i] + .045 * S * noise(x * L * 2.2, y * L * 2.2, z * L * 2.2, seed + 200 + i), .45)
    for i in range(scars):            # fresher break: nearly planar, crisp rim, hackly surface
        d = SN[i, 0] * x + SN[i, 1] * y + SN[i, 2] * z - SD[i] + .10 * S * noise(x * L * 1.7, y * L * 1.7, z * L * 1.7, seed + 20 + i) + .35 * noise(x * .33, y * .33, z * .33, seed + 30 + i)
        f = smax(f, d, .5)
    for i in range(flake):            # a sheet of rind missing from part of the surface
        q = .85 / S
        mask = noise(x * q, y * q, z * q, seed + 40 + i) + .30 * noise(x * q * 3, y * q * 3, z * q * 3, seed + 50 + i) - .12 - .06 * i
        f += (.8 + .3 * i) * min(1., S / 11) * sstep(0., .10, mask)      # rim slopes over about 1 mm, so it prints clean
    for i in range(crack):
        d = CN[i, 0] * x + CN[i, 1] * y + CN[i, 2] * z - CN[i, 3] + .15 * S * noise(x * L * 1.5, y * L * 1.5, z * L * 1.5, seed + 60 + i) + .5 * noise(x * .3, y * .3, z * .3, seed + 70 + i)
        o = sstep(-.35, .35, noise(x * L * 1.3, y * L * 1.3, z * L * 1.3, seed + 80 + i) + .12)
        w = .38 + .32 * o * split
        f += split * (1.5 * o * np.exp(-(d / w) ** 2) + .35 * o * sstep(-1.6, 0, -abs(d)))
    a = sstep(-.35, .35, noise(x * .075, y * .075, z * .075, seed + 11))         # some faces are worn smooth, some stay coarse
    r = .75 * noise(x * .135, y * .135, z * .17, seed + 5) + (.62 - 1.24 * abs(noise(x * .2, y * .2, z * .3, seed + 6))) * .5
    r += (.55 + .45 * a) * (.44 * (.35 - abs(noise(x * .37, y * .37, z * .45, seed + 12))) + .20 * noise(x * .62, y * .62, z * .7, seed + 7) + .11 * noise(x * 1.15, y * 1.15, z * 1.15, seed + 8))
    p = sstep(.05, .45, noise(x * .11, y * .11, z * .11, seed + 9))
    r += p * .4 * max(0., noise(x * .5, y * .5, z * .5, seed + 10) - .08)     # pitting, only in patches
    return f + rough * r

@njit(cache=True, parallel=True)
def add_stone(F, x0, h, z0, lo, hi, *a):
    for i in prange(lo[0], hi[0]):
        for j in range(lo[1], hi[1]):
            for k in range(lo[2], hi[2]):
                F[i, j, k] = smax_union(F[i, j, k], stone(x0 + i * h, x0 + j * h, z0 + k * h, *a))

@njit(cache=True, inline='always')
def smax_union(a, b): return -smax(-a, -b, .35)

class Rock:
    """x, y and top are where the stone sits; a, b, c its half sizes; turn and lean its bedding."""
    def __init__(s, x, y, top, a, b, c, turn, lean, seed, joints=11, wear=.13, warp=.16, scars=1, flakes=1, cracks=1, split=1., rough=1., chips=18):
        s.split = split
        r = np.random.default_rng(seed); s.seed = seed * 101; s.S = (a * b * c) ** (1 / 3)
        t, l, m = np.radians([turn, lean, r.uniform(-14, 14)]); ct, st, cl, sl, cm, sm = np.cos(t), np.sin(t), np.cos(l), np.sin(l), np.cos(m), np.sin(m)
        R = np.array([[ct, -st, 0], [st, ct, 0], [0, 0, 1]]) @ np.array([[cl, 0, sl], [0, 1, 0], [-sl, 0, cl]]) @ np.array([[1, 0, 0], [0, cm, -sm], [0, sm, cm]])
        i = np.arange(joints) + .5; ph = np.arccos(1 - 2 * i / joints); th = np.pi * (1 + 5 ** .5) * i + r.uniform(0, 6)
        n = np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], 1) + r.normal(0, .30, (joints, 3)); n /= np.linalg.norm(n, axis=1)[:, None]
        s.D = np.linalg.norm(n * [a, b, c], axis=1) * r.uniform(.80, 1.10, joints); s.N = n @ R.T
        up = lambda k: (lambda v: v / np.linalg.norm(v, axis=1)[:, None])(np.stack([r.normal(0, 1, k), r.normal(0, 1, k), r.uniform(-.1, .75, k)], 1))
        s.SN = up(max(scars, 1)); s.SD = np.linalg.norm((s.SN @ R) * [a, b, c], axis=1) * r.uniform(.62, .80, len(s.SN))
        s.HN = up(chips if s.S > 5 else 5); s.HD = np.linalg.norm((s.HN @ R) * [a, b, c], axis=1) * r.uniform(.83, .97, len(s.HN))
        g = r.normal(0, 1, (max(cracks, 1), 3)); g[:, 2] *= .45; g /= np.linalg.norm(g, axis=1)[:, None]; s.CN = np.hstack([g, r.uniform(-.3, .3, (len(g), 1)) * s.S])
        s.k = wear * s.S; s.warp = warp * s.S; s.scars, s.flakes, s.cracks, s.rough = scars, flakes, cracks, rough
        s.c = np.array([x, y, 0.]); s.reach = 1.35 * max(a, b, c); s.seat(top)
    def args(s, detail): return (s.c, s.S, s.N, s.D, s.k, s.warp, s.HN, s.HD, s.scars, s.SN, s.SD, s.flakes, s.cracks, s.CN, s.split, s.rough, s.seed, detail)
    def seat(s, top, wall=HALF - .7):
        """Measure the stone, set its top, then move it in if any part above ground would pass the outline."""
        h = s.reach / 22
        for _ in range(2):
            n = 50; F = np.full((n, n, n), 1e9); o = -h * (n - 1) / 2; c = s.c.copy(); s.c = np.zeros(3)
            add_stone(F, o, h, o, (0, 0, 0), (n, n, n), *s.args(True)); I = np.argwhere(F < 0); g = o + I * h
            s.c = c; s.c[2] = top - g[:, 2].max(); vis = g[g[:, 2] + s.c[2] > EDGE - 1]
            for q in (0, 1): s.c[q] = np.clip(s.c[q], -wall - vis[:, q].min(), wall - vis[:, q].max())
        s.foot = np.abs(vis[:, :2]).max()
    def into(s, F, x0, h):
        lo = [max(int((s.c[q] - s.reach - (x0 if q < 2 else Z0)) / h), 0) for q in range(3)]
        hi = [min(int((s.c[q] + s.reach - (x0 if q < 2 else Z0)) / h) + 2, F.shape[q]) for q in range(3)]
        add_stone(F, x0, h, Z0, tuple(lo), tuple(hi), *s.args(True))

# --- layout ----------------------------------------------------------------
BOULDERS = [
    #     x    y   top    a   b   c  turn lean seed
    Rock(22,  13, 27.5,  18, 25, 19,  14,   8, 5, joints=13, wear=.19, warp=.15, scars=1, flakes=1, cracks=1),             # the big one
    Rock(-22, -14, 23.5, 17, 22, 15, -24, -12, 9, joints=11, wear=.18, warp=.17, scars=2, flakes=1, cracks=1, split=.45),  # whaleback, hairline joint
    Rock(-17, 26, 19.0,  19, 13, 12,  14,  12, 15, joints=10, wear=.13, scars=2, flakes=1, cracks=1, split=.85),           # low split shelf
    Rock(12, -28, 20.0,  15, 11, 13, -18, -20, 23, joints=9,  wear=.10, scars=2, flakes=1, cracks=1, split=.5),            # fresher, blockier
    Rock(33, -27, 16.8,   8, 10, 10,  30,  12, 31, joints=10, wear=.17, scars=1, flakes=1, cracks=0),
    Rock(-35, 10, 15.4,   7,  8,  8,  50, -16, 37, joints=9,  wear=.12, scars=2, flakes=0, cracks=0),
    Rock(3,  27, 16.4,    7,  8,  9, -35,  15, 44, joints=10, wear=.16, scars=1, flakes=1, cracks=0),
    Rock(-7, -35, 15.0,   7,  6,  7,  25,   9, 52, joints=9,  wear=.15, scars=1, flakes=0, cracks=0),
]

def ground(X, Y, F, h):
    """Silt and grit: rolls gently, banks up against the stones, and meets the edge at exactly 10 mm."""
    i = int((EDGE + .5 - Z0) / h); near = np.clip(F[:, :, i], 0, 12)
    n = np.empty_like(X); fill_noise(n, X, Y)
    a, b = HALF - abs(X), HALF - abs(Y); e = np.minimum(a, b) - np.maximum(4 - abs(a - b), 0) ** 2 / 16; r = np.hypot(X, Y)   # no crease on the diagonals
    z = n + .8 * np.exp(-near / 1.8) - .45
    z = np.where(r < 9, z + (-.1 - z) * (1 - ease((r - 4.5) / 4.5)), z)
    return EDGE + np.maximum(z, -1.5) * ease((e - .4) / 5)

@njit(cache=True, parallel=True)
def fill_noise(n, X, Y):
    for i in prange(X.shape[0]):
        for j in range(X.shape[1]):
            x, y = X[i, j], Y[i, j]
            n[i, j] = .95 * noise(x * .065, y * .065, .3, 901) + .5 * noise(x * .15, y * .15, .7, 902) + .22 * noise(x * .4, y * .4, .1, 903) + .14 * noise(x * .95, y * .95, .5, 904)

def scatter(F, x0, h):
    """Cobbles and pebbles, denser where they would collect: against boulders and down the channels."""
    r = np.random.default_rng(77); out = []; placed = []
    i = int((EDGE + .8 - Z0) / h); gap = F[:, :, i]
    for count, lo, hi, reach in ((13, 2.9, 4.8, 6.), (34, 1.6, 2.7, 5.), (75, .95, 1.6, 8.)):
        n = tries = 0
        while n < count and tries < 6000:
            tries += 1; a = r.uniform(lo, hi); x, y = r.uniform(-HALF + a + .9, HALF - a - .9, 2); d = gap[int((x - x0) / h), int((y - x0) / h)]
            if np.hypot(x, y) < WELL_CLEAR + 1.3 * a + .3 or d < -.4 * a or r.random() > np.exp(-max(d, 0) / reach): continue
            if any(np.hypot(x - u, y - v) < .85 * (a + b) for u, v, b in placed): continue
            b, c = a * r.uniform(.62, .95), a * r.uniform(.55, .85); placed.append((x, y, a)); n += 1
            out.append(Rock(x, y, EDGE + a * r.uniform(.40, .95) + .3 * np.exp(-max(d, 0) / 3), a, b, c, r.uniform(0, 180), r.uniform(-25, 25), 1000 + len(out),
                            joints=int(r.integers(7, 11)), wear=r.uniform(.10, .19), scars=int(a > 2.9), flakes=int(a > 2.9), cracks=0, rough=min(1., a / 5)))
    return out

@njit(cache=True, inline='always')
def guard(f, z, r, e):
    f = smax(f, (WELL_CLEAR + .22 * max(z - EDGE, 0) - r) * .97, .8)          # screwdriver path
    return smax(f, (z - EDGE - .15 - 2.6 * max(e - .5, 0)) * .36, .5)          # outline

@njit(cache=True, parallel=True)
def clear(F, z0, h, x0):
    for i in prange(F.shape[0]):
        for j in range(F.shape[1]):
            x = x0 + i * h; y = x0 + j * h; r = np.hypot(x, y); e = min(HALF - abs(x), HALF - abs(y))
            for n in range(F.shape[2]):
                z = z0 + n * h
                if z > EDGE + .3: F[i, j, n] = guard(F[i, j, n], z, r, e)

@njit(cache=True, parallel=True)
def bed(F, G, z0, h, x0):
    """Blend stones into the ground, looser in some places than others, and keep the screw and the outline clear."""
    for i in prange(F.shape[0]):
        for j in range(F.shape[1]):
            x = x0 + i * h; y = x0 + j * h; k = .75 + .7 * noise(x * .12, y * .12, .4, 911); r = np.hypot(x, y); e = min(HALF - abs(x), HALF - abs(y))
            for n in range(F.shape[2]):
                z = z0 + n * h; f = F[i, j, n]
                f = guard(f, z, r, e)
                F[i, j, n] = -smax(-f, -(z - G[i, j]) * .85, k)

def depth(F, h):
    """Distance from each solid cell to the surface. Reads the field at the nearest open cell, so it is
    finer than the grid; a plain cell count would print the grid onto the rock as tiny steps."""
    d, near = edt(F < 0, return_indices=True)
    return np.where(F < 0, d * h - np.clip(F[tuple(near)], 0, h), 0)

def drop_slivers(F, h, t=.55):
    """Remove fins and spikes thinner than about 1.1 mm. Ordinary corners are left alone."""
    D = depth(F, h); d, near = edt(D <= t, return_indices=True)
    np.maximum(F, (d * h - np.clip(D[tuple(near)] - t, 0, h) - t * 1.5).astype(F.dtype), out=F)

def printable(F, h):
    """Fill under anything steeper than the overhang limit, working down from the top."""
    for k in range(F.shape[2] - 2, -1, -1):
        above = F[:, :, k + 1]; fill = np.where(above < 0, h * OVERHANG - depth(above, h), above + h * OVERHANG)
        np.minimum(F[:, :, k], fill, out=F[:, :, k])

def terrain(h=VOXEL):
    x0 = -HALF - 4 * h - .013; n = int(2 * -x0 / h) + 2; nz = int((Z1 - Z0) / h)
    F = np.full((n, n, nz), 50.); X, Y = np.meshgrid(x0 + h * np.arange(n), x0 + h * np.arange(n), indexing='ij')
    for b in BOULDERS: b.into(F, x0, h)
    small = scatter(F, x0, h); G = ground(X, Y, F, h)
    bed(F, G, Z0, h, x0)
    for b in small: b.into(F, x0, h)
    clear(F, Z0, h, x0); drop_slivers(F, h); printable(F, h); F = gaussian_filter(np.clip(F, -2, 2), .7)
    F[:, :, 0] = np.minimum(F[:, :, 0], -h); F[0] = F[-1] = F[:, 0] = F[:, -1] = h; F = np.pad(F, ((0, 0), (0, 0), (1, 0)), constant_values=h)
    v, t, _, _ = marching_cubes(np.clip(F, -2, 2).astype('f4'), 0., spacing=(h, h, h)); v += [x0, x0, Z0 - h]
    m = M(m3.Mesh(v.astype('f4'), t[:, ::-1].astype('u4')))
    if m.status() == m3.Error.NoError and m.volume() < 0: m = M(m3.Mesh(v.astype('f4'), t.astype('u4')))
    assert m.status() == m3.Error.NoError, m.status()
    return m.simplify(.02)           # terrain only: the feet must stay exactly as printed

def build(h=VOXEL):
    outline = rrect(2 * HALF, 2 * HALF, 3.75)
    top = terrain(h) ^ outline.extrude(60).translate((0, 0, Z0 + .3))
    top = M.batch_boolean([q for q in top.decompose() if q.volume() > 50], ADD)
    m = top + outline.extrude(SLAB_TOP - 4.73).translate((0, 0, 4.73)) + at(foot(), cells(2, 2)) - screw_well()
    return max(m.decompose(), key=lambda q: q.volume())

if __name__ == '__main__':
    h = float(sys.argv[1]) if len(sys.argv) > 1 else VOXEL
    m = build(h); out = Path(sys.argv[2]) if len(sys.argv) > 2 else OUT / (NAME + '.stl')
    save(m, str(out)); b = m.bounding_box()
    print(NAME, 'size', [round(b[k + 3] - b[k], 2) for k in range(3)], 'cm3', round(m.volume() / 1000, 1), 'triangles', m.num_tri())
