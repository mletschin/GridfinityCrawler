"""X3 rock junction, 4 x 4: the V7_B2 articulation tile redone in the X3 organic boulder style. All mm, +Z up.

Run from anywhere: python generate_x3_tile.py [voxel] [out.stl]   (numpy, manifold3d, numba, scipy, scikit-image)

Stones, noise and print fixes come from generate_x3_boulder.py, feet and outline from generate_x1.py, so the
interface is the one already printed. No screw well: like V7_B2 it lifts out of the frame. All four sides are
open at port L, 10 mm. The rocks leave two kinds of line: over the middle, or round it in the low ground.
"""
from generate_x3_boulder import *
NAME = 'X3_B2_Rock_Junction_4x4_NESW10'
W = 2 * P - .25                      # 83.75, half of the 167.5 outline
VOXEL = .3
Z1 = 41.0

class Big(Rock):
    def seat(s, top): Rock.seat(s, top, wall=W - 2.5)

BOULDERS = [
    #    x    y   top    a   b   c  turn lean seed
    Big(27,  19, 31.0,  25, 33, 25,  18,   9, 5, joints=13, wear=.19, warp=.15, scars=2, flakes=1, cracks=1),             # crown of the middle line
    Big(-29, -20, 27.5, 25, 31, 21, -52, -12, 9, joints=12, wear=.18, warp=.17, scars=2, flakes=2, cracks=1, split=.6),   # whaleback, long way round
    Big(-31, 33, 22.5,  28, 18, 16,  16,  11, 15, joints=10, wear=.13, scars=2, flakes=1, cracks=1, split=.85),           # split shelf
    Big(22, -36, 22.0,  25, 17, 17, -20, -16, 23, joints=9,  wear=.10, scars=2, flakes=1, cracks=1, split=.6),            # fresh block, off-camber step
    Big(61,  61, 30.0,  20, 24, 23,  35,  10, 61, joints=12, wear=.18, scars=2, flakes=1, cracks=1, split=.5),            # corners: tall, frame the ports
    Big(-61, -63, 31.0, 23, 19, 24,  12, -13, 67, joints=11, wear=.15, scars=2, flakes=1, cracks=1, split=.7),
    Big(63, -60, 24.5,  17, 21, 18, -28,  15, 71, joints=10, wear=.12, scars=2, flakes=1, cracks=0),
    Big(-63, 64, 23.5,  19, 16, 17,  40, -10, 73, joints=11, wear=.17, scars=1, flakes=1, cracks=0),
    Big(61,  -8, 18.5,  13, 18, 13,  20,  14, 31, joints=10, wear=.17, scars=1, flakes=1, cracks=0),
    Big(-64,  6, 19.0,  12, 17, 13, -15, -14, 37, joints=9,  wear=.12, scars=2, flakes=1, cracks=0),
    Big(6,   64, 18.0,  17, 12, 12, -12,  12, 44, joints=10, wear=.16, scars=1, flakes=1, cracks=0),
    Big(-13, -63, 17.5, 15, 11, 12,  25,   9, 52, joints=9,  wear=.15, scars=1, flakes=1, cracks=0),
    Big(-4,   3, 17.0,   9, 11, 10,  30, -10, 83, joints=10, wear=.14, scars=1, flakes=0, cracks=0),
    Big(45, -29, 16.5,   9,  8,  9, -40,  16, 89, joints=9,  wear=.13, scars=1, flakes=0, cracks=0),
    Big(33, -68, 15.5,  10,  8,  9,  10, -12, 97, joints=9,  wear=.15, scars=1, flakes=0, cracks=0),
    Big(-36, 66, 15.5,   8,  9,  8,  60,  12, 101, joints=10, wear=.13, scars=1, flakes=0, cracks=0),
    Big(70,  28, 15.5,   8, 10,  8,  25,  -9, 103, joints=9, wear=.16, scars=1, flakes=0, cracks=0),
    Big(-71, -30, 15.0,  7,  9,  8, -20,  14, 107, joints=9, wear=.14, scars=1, flakes=0, cracks=0),
    Big(-6,  35, 15.5,   8,  7,  8,  70,  10, 109, joints=9, wear=.12, scars=1, flakes=0, cracks=0),
    Big(33,  68, 14.8,   7,  8,  7,  15, -15, 113, joints=9, wear=.15, scars=0, flakes=0, cracks=0),
]

def rim(X, Y):
    a, b = W - abs(X), W - abs(Y); return np.minimum(a, b) - np.maximum(4 - abs(a - b), 0) ** 2 / 16

def ground(X, Y, F, h):
    i = int((EDGE + .5 - Z0) / h); near = np.clip(F[:, :, i], 0, 12); n = np.empty_like(X); fill_noise(n, X, Y)
    return EDGE + np.maximum(1.25 * n + .8 * np.exp(-near / 1.8) - .45, -1.6) * ease((rim(X, Y) - .4) / 6)

def scatter(F, x0, h):
    r = np.random.default_rng(177); out = []; placed = []; gap = F[:, :, int((EDGE + .8 - Z0) / h)]
    for count, lo, hi, reach in ((58, 3.0, 6.2, 4.), (120, 1.8, 3.0, 3.5), (150, 1.2, 1.8, 4.)):
        n = tries = 0
        while n < count and tries < 20000:
            tries += 1; a = r.uniform(lo, hi); x, y = r.uniform(-W + a + 1.2, W - a - 1.2, 2); d = gap[int((x - x0) / h), int((y - x0) / h)]
            if d < -.4 * a or r.random() > np.exp(-max(d, 0) / reach) or any(np.hypot(x - u, y - v) < .85 * (a + b) for u, v, b in placed): continue
            b, c = a * r.uniform(.62, .95), a * r.uniform(.55, .85); placed.append((x, y, a)); n += 1
            out.append(Big(x, y, EDGE + a * r.uniform(.40, .95) + .3 * np.exp(-max(d, 0) / 3), a, b, c, r.uniform(0, 180), r.uniform(-25, 25), 2000 + len(out),
                           joints=int(r.integers(7, 11)), wear=r.uniform(.10, .19), scars=int(a > 2.9), flakes=int(a > 2.9), cracks=0, rough=min(1., a / 5)))
    return out

@njit(cache=True, parallel=True)
def keep_edge(F, z0, h, x0, w):
    for i in prange(F.shape[0]):
        for j in range(F.shape[1]):
            e = min(w - abs(x0 + i * h), w - abs(x0 + j * h))
            for n in range(F.shape[2]):
                z = z0 + n * h
                if z > EDGE + .3: F[i, j, n] = smax(F[i, j, n], (z - EDGE - .15 - 1.6 * max(e - .5, 0)) * .53, .5)   # rock leans back from the seam

@njit(cache=True, parallel=True)
def bed_in(F, G, z0, h, x0):
    for i in prange(F.shape[0]):
        for j in range(F.shape[1]):
            k = .75 + .7 * noise((x0 + i * h) * .12, (x0 + j * h) * .12, .4, 911)
            for n in range(F.shape[2]): F[i, j, n] = -smax(-F[i, j, n], -(z0 + n * h - G[i, j]) * .85, k)

def terrain(h):
    x0 = -W - 4 * h - .013; n = int(2 * -x0 / h) + 2; nz = int((Z1 - Z0) / h)
    F = np.full((n, n, nz), 50.); X, Y = np.meshgrid(x0 + h * np.arange(n), x0 + h * np.arange(n), indexing='ij')
    for b in BOULDERS: b.into(F, x0, h)
    small = scatter(F, x0, h); G = ground(X, Y, F, h); keep_edge(F, Z0, h, x0, W); bed_in(F, G, Z0, h, x0)
    for b in small: b.into(F, x0, h)
    keep_edge(F, Z0, h, x0, W); drop_slivers(F, h); printable(F, h); F = gaussian_filter(np.clip(F, -2, 2), .7)
    F[:, :, 0] = np.minimum(F[:, :, 0], -h); F[0] = F[-1] = F[:, 0] = F[:, -1] = h; F[:, :, -1] = h; F = np.pad(F, ((0, 0), (0, 0), (1, 0)), constant_values=h)
    v, t, _, _ = marching_cubes(F.astype('f4'), 0., spacing=(h, h, h)); v += [x0, x0, Z0 - h]
    m = M(m3.Mesh(v.astype('f4'), t[:, ::-1].astype('u4')))
    if m.status() == m3.Error.NoError and m.volume() < 0: m = M(m3.Mesh(v.astype('f4'), t.astype('u4')))
    assert m.status() == m3.Error.NoError, m.status()
    return m.simplify(.025)

def build(h=VOXEL):
    outline = rrect(2 * W, 2 * W, 3.75); top = terrain(h) ^ outline.extrude(60).translate((0, 0, Z0 + .3))
    top = M.batch_boolean([q for q in top.decompose() if q.volume() > 50], ADD)
    m = top + outline.extrude(SLAB_TOP - 4.73).translate((0, 0, 4.73)) + at(foot(), cells(4, 4))
    return max(m.decompose(), key=lambda q: q.volume())

if __name__ == '__main__':
    h = float(sys.argv[1]) if len(sys.argv) > 1 else VOXEL
    m = build(h); out = Path(sys.argv[2]) if len(sys.argv) > 2 else OUT / (NAME + '.stl')
    save(m, str(out)); b = m.bounding_box()
    print(NAME, 'size', [round(b[k + 3] - b[k], 2) for k in range(3)], 'cm3', round(m.volume() / 1000, 1), 'triangles', m.num_tri())
