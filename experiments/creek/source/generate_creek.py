"""Creek_4x4_NESW10: a stream runs front to back across a 4 x 4 terrain tile. Original shapes, mm, +Z up.
West to east: up a rocky bank, down about 15 mm to the water, over round wet stones, up the far bank. The banks are low at the ford (+Y) and tall on the other side.
Fallen_Log: a separate one-color log that drops into a notch on both banks.
Water is at 8.1 to 8.5 mm and dry ground never goes below 8.9, so one filament band (7 to 8.7 mm) colors the water only.
Run: python generate_creek.py [voxel] [out folder]"""
import sys
from pathlib import Path
E_ = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(E_ / 'log-pile/source'), str(E_ / 'climb/source')]
import generate_climb as C
from generate_climb import *
import generate_log_pile as LP
WATER = 8.3; HALFW = 19.
mid = lambda y: 9 * np.sin((y + 20) / 27.)
LOGY, LOGR, LOGL, LOGYAW, SEATZ = -24., 9., 112., 10., 16.5
def crest(X, Y): return 18.5 - 5.0 * np.tanh((Y - 12) / 16.) + 2.2 * wob(X, Y, .5, 21)     # low bank at the ford, tall bank by the log
def height(X, Y):
    u = abs(X - mid(Y)) + 2.4 * wob(X, Y, .8, 22) + 1.0 * wob(X, Y, 2., 23); c = crest(X, Y); end = sm(0, 10, W - abs(Y))
    up = sm(HALFW, HALFW + 17, u); down = 1 - sm(44, 72, u)
    return np.where(u < HALFW, 9.6, 9.6 + .4 * sm(HALFW, HALFW + 4, u) + (c - 10) * up * down * (.25 + .75 * end))
def wet(X, Y): return abs(X - mid(Y)) + 2.4 * wob(X, Y, .8, 22) + 1.0 * wob(X, Y, 2., 23) < HALFW + .4
def rocks():
    r = np.random.default_rng(4); out = []; B = lambda *a, **k: R_(*a, **{**dict(joints=14, wear=.24, warp=.12, scars=0, flakes=0, cracks=0), **k})
    for x, y, t, a, b in ((-6, 62, 14, 10, 8), (11, 44, 13, 9, 11), (-4, 27, 15.5, 12, 9), (13, 12, 14, 8, 10), (1, 2, 13.2, 7, 8), (-7, -50, 15, 10, 9), (7, -66, 14.5, 9, 11), (10, -40, 13.4, 7, 7)):    # round stones in the water
        out.append(B(float(mid(y)) + x, y, t, a, b, 7, r.uniform(0, 90), r.uniform(-8, 8), 100 + len(out)))
    for s in (-1, 1):                                                 # broken rock along both banks
        y = -70.
        while y < 74:
            b = r.uniform(8, 13); a = r.uniform(8, 12); x = float(mid(y)) + s * r.uniform(33, 41); c = float(crest(np.array([[x]]), np.array([[y]]))[0, 0]); far = abs(y - LOGY) > 15
            out.append(R_(x, y, c + (r.uniform(1, 5.5) if far else r.uniform(-1, 1)) * (.45 if y > 8 else 1), a, b, r.uniform(9, 13), r.uniform(-30, 30), r.uniform(-9, 9), 200 + len(out), joints=11, wear=.13)); y += b * r.uniform(1.6, 2.2)
    return out + [R_(-71, 70, 21, 11, 12, 12, 20, 9, 301), R_(70, -70, 24, 13, 12, 15, 10, -9, 302), R_(-70, -72, 19, 12, 10, 11, 15, 9, 303), R_(73, 71, 18, 9, 10, 10, 0, 9, 304)]
@njit(cache=False, parallel=True)
def carve(F, z0, h, x0, w, D):
    for i in prange(F.shape[0]):
        for j in range(F.shape[1]):
            x = x0 + i * h; y = x0 + j * h; e = w - abs(y); s = int(y > 0); ex = w - abs(x)
            for n in range(F.shape[2]):
                z = z0 + n * h
                if z > 10.3:
                    F[i, j, n] = smax(F[i, j, n], (z - 10.15 - 1.6 * max(ex - .5, 0)) * .53, .5)
                    F[i, j, n] = smax(F[i, j, n], (z - 10.15 - 2.6 * max(e - 1.5 - .6 * D[s, i, n] * min(1., (z - 10.3) / 4), 0)) * .359, .8)
def edges(F, z0, h, x0, w): carve(F, z0, h, x0, w, np.stack([relief(x0 + h * np.arange(F.shape[0]), z0 + h * np.arange(F.shape[2]), k) for k in (43, 52)]))
def log(grow=0., deep=1.):
    m = LP.bark_log(LOGL, LOGR, 77, deep).translate((0, 0, .6 * LOGR)).trim_by_plane((0, 0, 1), 0) if not grow else M.batch_hull([M.cylinder(LOGL + 2 * grow, LOGR + grow, LOGR + grow, 48, True).rotate((90, 0, 0)).translate((0, 0, .6 * LOGR + k)) for k in (0, 40)]).trim_by_plane((0, 0, 1), 0)
    return m.rotate((0, 0, 90 + LOGYAW))
place = lambda m: m.translate((float(mid(LOGY)), LOGY, SEATZ))
def build(h):
    g = T.ground
    def ground(X, Y, F, h_):
        G = np.maximum(g(X, Y, F, h_), 8.9); k = wet(X, Y); return np.where(k, WATER + .12 * np.sin(Y / 2.6 + 2 * wob(X, Y, .7, 31)) + .08 * wob(X, Y, 2.2, 32), G)
    T.ground = ground; o = rrect(2 * W, 2 * W, 3.75); t = T.terrain(h) ^ o.extrude(60).translate((0, 0, Z0 + .3)); t = M.batch_boolean([q for q in t.decompose() if q.volume() > 50], ADD)
    m = t + o.extrude(SLAB_TOP - 4.73).translate((0, 0, 4.73)) + at(foot(), T.cells(4, 4)) - place(log(.35)); return max(m.decompose(), key=lambda q: q.volume())
if __name__ == '__main__':
    h = float(sys.argv[1]) if len(sys.argv) > 1 else .35; d = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent / 'STLs'
    RT.step_rocks = rocks; RT.edge_steps = edges; RT.HEIGHT['steps'] = height; T.build = build; m = RT.make('steps', h); l = log().rotate((0, 0, -90 - LOGYAW + 45))
    for n, q in (('Creek_4x4_NESW10', m), ('Creek_Fallen_Log', l)): b = q.bounding_box(); save(q, str(d / (n + '.stl'))); print(n, [round(b[k + 3] - b[k], 1) for k in range(3)], 'cm3', round(q.volume() / 1000), 'bodies', len([p for p in q.decompose() if p.volume() > 1]))
    print('log overlap with tile', round((place(log()) ^ m).volume(), 2), 'mm3; bearing when 1 mm lower', round((place(log()).translate((0, 0, -1)) ^ m).volume()))
    (lambda q: __import__('trimesh').Trimesh(np.asarray(q.vert_properties)[:, :3], np.asarray(q.tri_verts)).export(str(d / 'log_placed.stl')))(place(log()).to_mesh()) if 'preview' in sys.argv else None
