"""Summit_6x6: turn-around for the side box, 109 mm, in the X3 rock style. Prints as four 3 x 3 quarters. mm, +Z up.
East edge, front four squares: open at 109, meets the west end of Climb_4x4_E52_W109.
Back row: six Gridfinity sockets, room for three 1 x 2 pieces. Their floor is at 99, so a 1 x 2 piece meets the road at 109. The middle one spans two quarters.
South and west sides are boulder cliffs. North side and the back of the east side are plain walls.
Solid model: slice with Lightning infill. No supports.
Run: python generate_summit.py [voxel] [out folder]"""
import sys, time
from pathlib import Path
R0 = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(R0 / 'experiments/rock-tiles/source')]
from generate_rock_tiles import *
import generate_x3_boulder as BB, manifold3d as m3
from course import hole
HW, TOP, SEAT = 3 * P - .25, 109., 99.
ROWY = 2 * P                                                                       # the socket row starts here
class Rk(Rock):
    def seat(s, top): Rock.seat(s, top, wall=HW - 1.5)
K = dict(joints=11, wear=.14, warp=.15, scars=2, flakes=1, cracks=1, split=.6)
def top_(X, Y):
    e = np.minimum(HW - X, ROWY - Y); return TOP + (1.9 * wob(X, Y, .42, 7) + .7 * wob(X, Y, 1.1, 9)) * sm(0, 14, e)
def relief(ax, az, seed):
    """How far a cliff steps back at each (along, z): packed boulders with crevices, big ones at the bottom."""
    r = np.random.default_rng(seed); X, Z = np.meshgrid(ax, az, indexing='ij'); p = []
    for big, n in ((22, 14), (14, 55), (7.5, 210)):
        for _ in range(n * 30):
            x, z = r.uniform(-HW - 8, HW + 8), r.uniform(-2, 118); R = big * r.uniform(.8, 1.2)
            if n > 0 and all(np.hypot(x - u, (z - v) * 1.15) > .86 * (R + t) for u, v, t in p): p.append((x, z, R)); n -= 1
    qx, qz = X + 6 * wob(X, Z, .35, 11) + 2 * wob(X, Z, 1.1, 15), Z + 5 * wob(X, Z, .4, 12) + 2 * wob(X, Z, 1.0, 16); D = np.full(X.shape, 11.)
    for x, z, R in p:
        a = r.uniform(0, np.pi); u, v = (qx - x) * np.cos(a) + (qz - z) * np.sin(a), (qz - z) * np.cos(a) - (qx - x) * np.sin(a); t = np.hypot(u / (R * 1.3), v / R) ** 2.6
        D = np.minimum(D, r.uniform(0, 2.5) + max(0, 14 - R) * .28 + 8.5 * t + r.uniform(-.12, .12) * u + r.uniform(-.12, .12) * v)
    return np.clip(D + .9 * wob(X, Z, .9, 13) + .5 * wob(X, Z, 2.2, 14), 0, 11)
def rocks():
    r = np.random.default_rng(12); out = []; add = lambda x, y, t, a, b, c, **k: out.append(Rk(x, y, t, a, b, c, r.uniform(-28, 28), r.uniform(-9, 9), 300 + len(out), **{**K, **k}))
    s = -100.                                                                      # broken rim along the west and south edges, taller at the corner
    while s < 72: a = r.uniform(9, 14); add(-95 + r.uniform(-2, 3), s, TOP + r.uniform(8, 15) + 12 * np.exp(-((s + 100) / 34) ** 2), r.uniform(9, 12), a, r.uniform(15, 21)); s += a * r.uniform(1.6, 2.1)
    s = -80.
    while s < 112: a = r.uniform(9, 14); add(s, -95 + r.uniform(-2, 3), TOP + r.uniform(7, 14) + 10 * np.exp(-((s + 95) / 30) ** 2), a, r.uniform(9, 12), r.uniform(15, 21)); s += a * r.uniform(1.6, 2.1)
    add(108, 63, TOP + 17, 14, 15, 24, joints=12, wear=.17)                         # beside the way in
    for x, y, t, a, b in ((-52, -48, 8, 17, 12), (-20, 24, 6.5, 14, 19), (36, -60, 6, 13, 17), (-66, 34, 9, 15, 13), (30, 56, 6, 16, 11), (76, 14, 5, 12, 15)): add(x, y, TOP + t, a, b, 11, wear=.19)   # low slabs to twist over
    return out
def small(F, x0, h, G):
    r = np.random.default_rng(5); out = []; put = []
    for n, lo, hi in ((36, 2.4, 4.2), (90, 1.4, 2.4)):
        c = 0
        while c < n:
            a = r.uniform(lo, hi); x, y = r.uniform(-96, HW - a - 2), r.uniform(-96, ROWY - a - 2)
            if any(np.hypot(x - u, y - v) < .9 * (a + b) for u, v, b in put): continue
            i, j = int((x - x0) / h), int((y - x0) / h); d = F[i, j, int((G[i, j] + .8 - Z0) / h)]
            if d < -.4 * a or r.random() > .12 + np.exp(-max(d, 0) / 5): continue
            put.append((x, y, a)); c += 1; out.append(Rk(x, y, G[i, j] + a * r.uniform(.4, .8), a, a * r.uniform(.62, .95), a * r.uniform(.55, .85), r.uniform(0, 180), r.uniform(-25, 25), 2000 + len(out), joints=int(r.integers(7, 11)), wear=.14, scars=0, flakes=0, cracks=0, rough=min(1., a / 5)))
    return out
@njit(cache=False, parallel=True)
def cut(F, z0, h, x0, w, D, row, top):
    for i in prange(F.shape[0]):
        for j in range(F.shape[1]):
            x = x0 + i * h; y = x0 + j * h
            for n in range(F.shape[2]):
                z = z0 + n * h
                if z <= 10.3: continue
                q = min(1., (z - 10.3) / 5) * (1 - .7 * sstep(top + 1, top + 7, z)); f = F[i, j, n]; zc = min(z, top + .25 * (z - top)) if z > top else z
                es = w + y; ew = w + x; en = w - y; ee = w - x
                f = smax(f, (zc - 10.15 - 5. * max(es - .5 - D[0, i, n] * q * min(1., max(ee, 0.) / 6), 0)) * .196, .5)       # south cliff
                k = sstep(row - 24, row - 4, y)                                                                               # west cliff, straightens up where the sockets are
                gw = (zc - 10.15 - 5. * max(ew - .5 - D[1, j, n] * q, 0)) * .196; f = smax(f, gw * (1 - k) + (.3 * D[1, j, n] * q * (z < 94.) - ew) * k, .5)
                f = smax(f, .28 * D[2, i, n] * q * min(1., max(94. - z, 0.) / 4) - en, .4)                                   # plain back wall, a little uneven
                f = smax(f, .28 * D[3, j, n] * q * min(1., max(94. - z, 0.) / 4) * min(1., max(y - 46., 0.) / 6) - ee, .4)
                if z > top + .3 and y < 46.: f = smax(f, (z - top - .1 - .55 * max(ee - 14, 0)) * .8, .5)                    # clear way in from the climb
                F[i, j, n] = f
def build(h):
    t0 = time.time(); z1 = 140.; x0 = -HW - 4 * h - .013; n = int(2 * -x0 / h) + 2; ax = x0 + h * np.arange(n); X, Y = np.meshgrid(ax, ax, indexing='ij'); F = np.full((n, n, int((z1 - Z0) / h)), 50., 'f4'); az = Z0 + h * np.arange(F.shape[2])
    for b in rocks(): b.into(F, x0, h)
    G = top_(X, Y); st = small(F, x0, h, G); T.bed_in(F, G, Z0, h, x0)
    for b in st: b.into(F, x0, h)
    cut(F, Z0, h, x0, HW, np.stack([relief(ax, az, 60 + k) for k in range(4)]), ROWY, TOP); print('field', round(time.time() - t0), 's', F.shape, flush=True)
    a = int((TOP - 12 - Z0) / h); drop_slivers(F[:, :, a:], h); printable(F, h); F = gaussian_filter(np.clip(F, -2, 2), .7)
    F[:, :, 0] = np.minimum(F[:, :, 0], -h); F[0] = F[-1] = F[:, 0] = F[:, -1] = h; F[:, :, -1] = h; F = np.pad(F, ((0, 0), (0, 0), (1, 0)), constant_values=h); print('fixed', round(time.time() - t0), 's', flush=True)
    v, t, _, _ = marching_cubes(F.astype('f4'), 0., spacing=(h, h, h)); v += [x0, x0, Z0 - h]; m = M(m3.Mesh(v.astype('f4'), t[:, ::-1].astype('u4')))
    if m.volume() < 0: m = M(m3.Mesh(v.astype('f4'), t.astype('u4')))
    assert m.status() == m3.Error.NoError; m = m.simplify(.03); print('mesh', round(time.time() - t0), 's', m.num_tri(), flush=True)
    row = [((i - 2.5) * P, 2.5 * P) for i in range(6)]
    m -= at(hole().trim_by_plane((0, 0, 1), 0), row).translate((0, 0, SEAT)); m -= M.cube((6 * P + 2, P + 2, 60)).translate((-3 * P - 1, ROWY, SEAT + 3.6))    # sockets, and room for the pieces above them
    out = {}
    for name, sx, sy in (('Front_Left', -1, -1), ('Front_Right', 1, -1), ('Back_Left', -1, 1), ('Back_Right', 1, 1)):
        o = rrect(3 * P - .5, 3 * P - .5, 1.).translate((sx * 1.5 * P, sy * 1.5 * P)); q = (m ^ o.extrude(150).translate((0, 0, Z0 + .3))); q = M.batch_boolean([p for p in q.decompose() if p.volume() > 50], ADD)
        sl = rrect(3 * P - .5, 3 * P - .5, 3.75).translate((sx * 1.5 * P, sy * 1.5 * P)); q = q + sl.extrude(8 - 4.73).translate((0, 0, 4.73)) + at(foot(), [(x + sx * 1.5 * P, y + sy * 1.5 * P) for x, y in T.cells(3, 3)]); out[name] = max(q.decompose(), key=lambda p: p.volume())
    print('done', round(time.time() - t0), 's'); return out
if __name__ == '__main__':
    h = float(sys.argv[1]) if len(sys.argv) > 1 else .45; d = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent / 'STLs'
    for k, m in build(h).items(): b = m.bounding_box(); save(m, str(d / f'Summit_6x6_{k}.stl')); print(k, [round(b[q + 3] - b[q], 1) for q in range(3)], 'cm3', round(m.volume() / 1000), 'bodies', len(m.decompose()))
