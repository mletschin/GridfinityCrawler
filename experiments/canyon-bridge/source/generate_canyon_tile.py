"""Canyon tile, 4 x 4: two cliffs 52 mm high with a dry creek between them, and click-in pockets for the log bridge. All mm, +Z up.
West and east rims meet the V5, V7_B1 and V7_B4 tiles at port M (52 mm). Rock comes from the X3 generator, feet and outline from the printed X1 parts.
Run: python generate_canyon_tile.py [voxel] [out.stl]"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parents[1] / 'x1-window-tile/source'), str(HERE)]
from generate_x3_tile import *
import generate_log_bridge as B
HERE = Path(__file__).resolve().parent
NAME = 'Canyon_4x4_WE52'; RIM = 52.0; Z1 = 76.0; TRAIL = 47.

LIP = 62.75          # cliff edge at the bridge, from the tile centre
@njit(cache=True, parallel=True)
def cliffs(F, x0, z0, h, w):
    """Bedded rock: each layer steps out a little further than the one above, broken by upright joints."""
    for i in prange(F.shape[0]):
        for j in range(F.shape[1]):
            x = x0 + i * h; y = x0 + j * h; s = 0 if x > 0 else 500; ax = abs(x); ye = w - abs(y)
            top = 52. + (.55 * noise(x * .09, y * .09, .3, 901 + s) + .3 * noise(x * .3, y * .3, .7, 902 + s)) * sstep(0., 7., min(w - ax, ye))
            jt = noise(y * .055, 3.3, .5, 77 + s) * 9 + noise(y * .13, 1.3, .5, 78 + s) * 5
            for n in range(F.shape[2]):
                z = z0 + n * h
                zz = z + 2.6 * noise(x * .03, y * .03, .2, 60 + s) + .05 * y                    # beds dip slightly
                t = max(52. - zz, 0.); q = t / 9.5; b = np.floor(q); f = q - b                # five beds
                st = (b + sstep(.72, 1., f)) * 9.5
                nb = noise(b * 7.7, y * .045 + b * 3, .5, 90 + s)
                out = .34 * st + 4.5 * nb * min(t / 9, 1.) + (jt + 2.) * min(t / 14, 1.) * .55   # how far the cliff has come out below the rim
                crack = noise(y * .10 + b * 11.3, b * 5.1, .5, 95 + s); out -= 2.4 * np.exp(-(crack / .07) ** 2) * min(t / 6, 1.)
                r = .9 * noise(x * .13, y * .13, z * .16, 5 + s) + .5 * noise(x * .32, y * .32, z * .4, 6 + s) + .22 * noise(x * .7, y * .7, z * .8, 7 + s)
                d1 = (62.75 - max(out, 0.)) - ax - r * min(t / 5, 1.)
                # the outer faces north and south are cliffs too, leaning back from the seam
                oy = 1.0 + .20 * max(z - 11., 0.) + (1.6 * nb + 1.2 * r + 1.5 * noise(x * .07, b * 3.1, .5, 97 + s)) * sstep(12., 20., z)
                d2 = max(oy, .6) - ye
                d = smax(smax(d1 * .85, d2 * .85, 2.2), z - top, 1.2)
                F[i, j, n] = min(F[i, j, n], d)

ROCKS = [   # x, y, top, half sizes, turn, lean, seed
    # on the rims, beside the posts
    Big(-70, 74, 63.5, 14, 10, 11, 12, 8, 5, joints=10, wear=.09, scars=2, flakes=1, cracks=1), Big(-72, -74, 60, 13, 10, 9, -15, -10, 15, joints=9, wear=.09, scars=2, flakes=1, cracks=1, split=.7),
    Big(70, 75, 60.5, 15, 10, 10, 10, -9, 23, joints=9, wear=.08, scars=2, flakes=1, cracks=1), Big(72, -73, 66, 12, 10, 14, 10, -8, 9, joints=10, wear=.10, scars=2, flakes=1, cracks=1),
    # fallen blocks at the foot of the cliffs and in the creek
    Big(-37, 57, 33, 17, 19, 17, 25, 12, 61, joints=12, wear=.17, scars=2, flakes=1, cracks=1), Big(-40, -54, 27, 16, 14, 15, -30, -12, 67, joints=11, wear=.14, scars=2, flakes=1, cracks=1),
    Big(40, 50, 25, 15, 16, 14, 50, 10, 71, joints=10, wear=.12, scars=2, flakes=1, cracks=0), Big(39, -60, 31, 18, 15, 15, -28, 14, 73, joints=8, wear=.08, scars=2, flakes=1, cracks=1),
    Big(-34, 2, 22, 11, 16, 11, 15, -14, 31, joints=10, wear=.15, scars=1, flakes=1, cracks=0), Big(36, -8, 24, 12, 15, 12, -25, 10, 37, joints=9, wear=.13, scars=2, flakes=1, cracks=1),
    Big(-9, 40, 18, 10, 13, 9, -30, 12, 44, joints=10, wear=.17, scars=1, flakes=1, cracks=0), Big(12, 12, 16.5, 8, 11, 8, 20, -9, 52, joints=9, wear=.15, scars=1, flakes=0, cracks=0),
    Big(-10, -28, 17, 9, 8, 8, 60, 10, 83, joints=10, wear=.14, scars=1, flakes=0, cracks=0), Big(11, -52, 16, 8, 10, 7, -10, -12, 89, joints=9, wear=.13, scars=1, flakes=0, cracks=0), Big(14, 66, 15.5, 9, 7, 7, 10, 12, 97, joints=9, wear=.15, scars=1, flakes=0, cracks=0),
]
def faces():
    """Squarer blocks bedded into the cliffs, big ones low and thinner ledges near the top."""
    r = np.random.default_rng(31); out = []
    for s in (-1, 1):
        for x, top, n, a, c in ((47, 21, 7, 12, 12), (53, 32, 7, 12, 12), (59, 40.5, 8, 9, 9)):                 # canyon side
            for k in range(n):
                y = -76 + 152 * (k + r.uniform(.25, .75)) / n; out.append(Big(s * (x + r.uniform(-3, 3)), y, top + r.uniform(-4, 1), a * r.uniform(.8, 1.1), 152 / n * r.uniform(.52, .72), c * r.uniform(.9, 1.3), r.uniform(-14, 14), s * r.uniform(0, 14), 3000 + len(out), joints=int(r.integers(7, 10)), wear=r.uniform(.05, .10), warp=.11, scars=2, flakes=1, cracks=1, split=.7))
        for q in (-1, 1):
            for x, top, a in ((54, 25, 13), (73, 29, 12), (62, 41, 12), (76, 47, 9), (62, 50.5, 9)):             # north and south faces
                out.append(Big(s * (x + r.uniform(-2, 2)), q * 75, top + r.uniform(-3, 1), a * r.uniform(.9, 1.15), 9, a * r.uniform(.8, 1.1), r.uniform(-10, 10), r.uniform(-12, 12), 3000 + len(out), joints=int(r.integers(7, 10)), wear=r.uniform(.05, .10), warp=.11, scars=2, flakes=1, cracks=1, split=.8))
    return out

@njit(cache=True, parallel=True)
def lane(F, x0, z0, h, w):
    """Nothing above the rim where trucks drive or where the bridge ends sit; rim rocks lean back from the seam."""
    for i in prange(F.shape[0]):
        for j in range(F.shape[1]):
            x = x0 + i * h; y = x0 + j * h; e = min(w - abs(x), w - abs(y))
            for n in range(F.shape[2]):
                z = z0 + n * h
                if z > 52.7: F[i, j, n] = smax(F[i, j, n], max((64.5 + .25 * (z - 52) - abs(y)) * .95, (z - 52.4 - 1.8 * max(e - .4, 0)) * .48), .5)
                elif z > 10.3: F[i, j, n] = max(F[i, j, n], .25 - e)

def terrain(h):
    x0 = -W - 4 * h - .013; n = int(2 * -x0 / h) + 2; nz = int((Z1 - Z0) / h); F = np.full((n, n, nz), 50.); X, Y = np.meshgrid(x0 + h * np.arange(n), x0 + h * np.arange(n), indexing='ij')
    cliffs(F, x0, Z0, h, W)
    for b in ROCKS + faces(): b.into(F, x0, h)
    small = [b for b in scatter(F, x0, h) if abs(b.c[0]) < 56]; G = ground(X, Y, F, h); bed_in(F, G, Z0, h, x0)
    for b in small: b.into(F, x0, h)
    lane(F, x0, Z0, h, W); drop_slivers(F, h); printable(F, h); F = gaussian_filter(np.clip(F, -2, 2), .7)
    F[:, :, 0] = np.minimum(F[:, :, 0], -h); F[0] = F[-1] = F[:, 0] = F[:, -1] = h; F[:, :, -1] = h; F = np.pad(F, ((0, 0), (0, 0), (1, 0)), constant_values=h)
    v, t, _, _ = marching_cubes(F.astype('f4'), 0., spacing=(h, h, h)); v += [x0, x0, Z0 - h]; m = M(m3.Mesh(v.astype('f4'), t[:, ::-1].astype('u4')))
    if m.status() == m3.Error.NoError and m.volume() < 0: m = M(m3.Mesh(v.astype('f4'), t.astype('u4')))
    assert m.status() == m3.Error.NoError, m.status(); return m.simplify(.03)

def pocket(gap=.3):
    """Room for one bridge end (east side): drops straight in, shoulders take the pull, two small grooves catch the spring tabs."""
    C = m3.CrossSection; z = RIM - B.PLATE - .25; a = B.HANG
    p = C.square((B.X1 - B.X0 + 2 * gap, 2 * (B.YH + .35))).translate((a + B.X0 - gap, -B.YH - .35)) + C.square((B.X0 + 4, 2 * (B.NECK + .4))).translate((a - 1, -B.NECK - .4))
    m = p.extrude(40).translate((0, 0, z)); zc = z + .25 + 3.4                                     # bump height
    for e in (-1, 1): m += M.batch_hull([M.cube((.02, 7.6, 5.6), True).translate((a + B.X1 - .3, e * (B.AY[1] - 3.4), zc)), M.cube((.02, 6.2, 1.8), True).translate((a + B.X1 + B.BUMP + .35, e * (B.AY[1] - 3.4), zc))])
    # log and swing room at the lip
    return m + M.cube((a - .5 - 30, 2 * B.NECK + 6, 50)).translate((30, -B.NECK - 3, 34.5))

def build(h=VOXEL):
    outline = rrect(2 * W, 2 * W, 3.75); top = terrain(h) ^ outline.extrude(90).translate((0, 0, Z0 + .3)); top = M.batch_boolean([q for q in top.decompose() if q.volume() > 50], ADD)
    p = pocket(); top = top - p - p.rotate((0, 0, 180)); m = top + outline.extrude(SLAB_TOP - 4.73).translate((0, 0, 4.73)) + at(foot(), cells(4, 4)); return max(m.decompose(), key=lambda q: q.volume())

if __name__ == '__main__':
    h = float(sys.argv[1]) if len(sys.argv) > 1 else .35; m = build(h); out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE.parent / 'STLs' / (NAME + '_v2.stl'); save(m, str(out)); b = m.bounding_box()
    print(NAME, 'size', [round(b[k + 3] - b[k], 2) for k in range(3)], 'cm3', round(m.volume() / 1000, 1), 'area cm2', round(m.surface_area() / 100), 'triangles', m.num_tri())
    J, K = B.hung(); H = B.assemble(*B.parts(), (J, K)); lift = RIM - B.PLATE; print('bridge against tile, overlap by part', [round((q.translate((0, 0, lift)) ^ m).volume(), 2) for q in H])
