"""Forest_4x4_NESW10: a mossy green terrain tile with six tree sockets, plus plug-in trees that block and change the route. Original shapes, mm, +Z up.
Pine_Trunk: one-color wood, prints lying on a flat side. Pine_Top: one-color green, prints upright. Stump_Plug: a low stump that fills an unused socket.
Branches start about 90 mm above the ground, so trucks pass under them and only the trunks limit the route.
Run: python generate_forest.py [voxel] [out folder] [preview]"""
import sys
from pathlib import Path
E_ = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(E_ / 'log-pile/source'), str(E_ / 'climb/source')]
import generate_climb as C
from generate_climb import *
import generate_log_pile as LP
SOCK = [(-52, 48), (0, -48), (52, 48), (-52, -48), (0, 48), (52, -48)]            # two rows, 85 mm clear between trunks
BASE, PEG, DEEP, FIT = 15., 4., 9.0, .2                                          # flat seat height, peg radius, socket depth, clearance per side
def height(X, Y):
    roll = np.maximum(wob(X, Y, .42, 41) + .25, 0) * 5.5 + np.maximum(wob(X, Y, .9, 42), 0) * 2.2; h = 10 + roll * sm(0, 16, rim(X, Y))
    for i, (x, y) in enumerate(SOCK):                                            # root flare: a small mound with roots running out of it
        d = np.hypot(X - x, Y - y); a = np.arctan2(Y - y, X - x); root = np.maximum(np.cos(2.5 * (a + .5 * np.sin(d / 9 + i) + i)), 0) ** 4
        h = np.maximum(h, 10 + 5.0 * (1 - sm(7, 17, d))); h = np.maximum(h, 10 + 4.4 * root * (1 - sm(9, 38, d)) * sm(0, 8, rim(X, Y)))
    return h
def rocks():
    return [R_(-72, 8, 22, 11, 15, 13, 10, 8, 11), R_(20, 2, 20.5, 12, 10, 10, 30, 9, 12), R_(-24, 6, 19, 10, 12, 10, -20, -9, 13), R_(22, 71, 24, 15, 11, 14, 8, 9, 14), R_(-20, 73, 20, 11, 9, 10, 0, 9, 15), R_(25, -71, 21, 12, 11, 11, 15, -9, 16),
            R_(-72, -73, 21, 10, 10, 12, 15, 9, 17), R_(73, 4, 19, 9, 13, 10, 5, -8, 18), R_(74, 74, 20, 9, 9, 11, 20, 8, 19), R_(-74, 74, 18, 9, 9, 10, 0, 8, 20), R_(-22, -72, 18.5, 10, 9, 9, 30, 9, 21)]
@njit(cache=False, parallel=True)
def carve(F, z0, h, x0, w):
    for i in prange(F.shape[0]):
        for j in range(F.shape[1]):
            e = min(w - abs(x0 + i * h), w - abs(x0 + j * h))
            for n in range(F.shape[2]):
                z = z0 + n * h
                if z > 10.3: F[i, j, n] = smax(F[i, j, n], (z - 10.15 - 1.5 * max(e - 1., 0)) * .55, 1.2)
def build(h):
    o = rrect(2 * W, 2 * W, 3.75); t = T.terrain(h) ^ o.extrude(60).translate((0, 0, Z0 + .3)); t = M.batch_boolean([q for q in t.decompose() if q.volume() > 50], ADD)
    m = t + o.extrude(SLAB_TOP - 4.73).translate((0, 0, 4.73)) + at(foot(), T.cells(4, 4))
    for x, y in SOCK: m = m + M.cylinder(BASE - 7.6, 8.5, 7, 48).translate((x, y, 7.6)) - (M.cylinder(30, 7.3, 7.3, 48).translate((x, y, BASE)) + M.cylinder(DEEP + 1, PEG + FIT, PEG + FIT, 48).translate((x, y, BASE - DEEP)) + M.cylinder(.8, PEG + FIT, PEG + FIT + .8, 48).translate((x, y, BASE - .79)))
    return max(m.decompose(), key=lambda q: q.volume())
BARE, UP, R0 = 86., 30., 5.6
def trunk():
    """Along y, peg end at the low y. Lies on a flat side to print, so the layers run along the trunk."""
    b = LP.bark_log(BARE, R0, 91, .6).translate((0, BARE / 2, 0)); p = M.cylinder(DEEP - .5 + 3, PEG, PEG, 48).rotate((90, 0, 0)).translate((0, 3, 0)); c = M.cylinder(.8, PEG - .7, PEG, 48).rotate((-90, 0, 0)).translate((0, -DEEP + .5, 0))
    t = M.cylinder(UP + 3, 3.4, PEG - .3, 48).rotate((90, 0, 0)).translate((0, BARE + UP, 0))
    return (b + (p - M.cube((20, .8, 20), True).translate((0, -DEEP + .9, 0))) + c + t).trim_by_plane((0, 0, 1), -3.2).translate((0, 0, 3.2))
def top(seed=3, H=66., R=19.):
    """Six tiers of drooping boughs. Every underside is 45 degrees or steeper, so it prints upright without supports."""
    g = np.random.default_rng(seed); n = 120; a = np.arange(n) * 2 * np.pi / n; k = 6; rings = []; z = 0.; step = H / (k + .6)
    for i in range(k):
        r = R * (1 - i / (k + .35)) ** .9; q = max(r * .50, 1.6); m_ = int(g.integers(8, 11)); ph = g.uniform(0, 6.3); jag = lambda r_, s: r_ * (1 + s * np.abs(np.sin(m_ * a / 2 + ph)) - s * .6 + .03 * np.sin(3 * a + ph))
        b = jag(r, .24)
        if i: rings += [(prev, z), (b, z + float(np.max(np.maximum(b - prev, 0))) * 1.05)]; z = rings[-1][1]
        else: rings += [(b, 0.), (b * 1.0, .8)]; z = .8
        nz = H * (i + 1) / (k + .25); prev = jag(r, .12) * .48; rings += [(prev, max(nz, z + 2))]; z = rings[-1][1]
    rings += [(np.full(n, .5), z + 5)]; V = np.concatenate([np.stack([r * np.cos(a), r * np.sin(a), np.full(n, zz)], 1) for r, zz in rings] + [[[0, 0, 0]], [[0, 0, z + 5]]]); i = np.arange(n); j = (i + 1) % n; L = len(rings); q = L * n
    F = [np.stack([j, i, np.full(n, q)], 1), np.stack([(L - 1) * n + i, (L - 1) * n + j, np.full(n, q + 1)], 1)]
    for l in range(L - 1): F += [np.stack([l * n + i, l * n + j, (l + 1) * n + i], 1), np.stack([l * n + j, (l + 1) * n + j, (l + 1) * n + i], 1)]
    m = M(m3.Mesh(V.astype('f4'), np.concatenate(F).astype('u4'))); assert m.status() == m3.Error.NoError and m.volume() > 0, m.status()
    return m - M.cylinder(UP + .8, PEG - .3 + .2, 3.4 + .2, 48) - M.cylinder(.6, PEG + .5, PEG - .1, 48)
def stump():
    """Short trunk, lying on the same kind of flat as the trees, so the peg is strong and the cut end keeps its rings."""
    b = LP.bark_log(13, 6.2, 55, .6).translate((0, 6.5, 0)); p = M.cylinder(DEEP - .5 + 3, PEG - .1, PEG, 48).rotate((90, 0, 0)).translate((0, 3, 0)); return (b + p).trim_by_plane((0, 0, 1), -3.2).translate((0, 0, 3.2))
def socket_test(): return M.cube((20, 20, 11), True).translate((0, 0, 5.5)) - M.cylinder(DEEP + 1, PEG + FIT, PEG + FIT, 48).translate((0, 0, 11 - DEEP)) - M.cylinder(.8, PEG + FIT, PEG + FIT + .8, 48).translate((0, 0, 10.21))
def stand(t): return t.translate((0, 0, -3.2)).rotate((90, 0, 0))                # trunk upright, ground line at z = 0
if __name__ == '__main__':
    h = float(sys.argv[1]) if len(sys.argv) > 1 else .35; d = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent / 'STLs'
    RT.step_rocks = rocks; RT.edge_steps = lambda F, z0, h_, x0, w: carve(F, z0, h_, x0, w); RT.HEIGHT['steps'] = height; T.build = build; m = RT.make('steps', h); t, p, sl = trunk(), top(), stump(); s = stand(sl)
    for n, q in (('Forest_4x4_NESW10', m), ('Pine_Trunk', t), ('Pine_Top', p), ('Stump_Plug', sl), ('Socket_Test', socket_test())): b = q.bounding_box(); save(q, str(d / (n + '.stl'))); print(n, [round(b[k + 3] - b[k], 1) for k in range(3)], 'cm3', round(q.volume() / 1000, 1), 'bodies', len([c for c in q.decompose() if c.volume() > 1]))
    st = stand(t); tr = [st.translate((x, y, BASE)) for x, y in SOCK]; print('trunk overlap with tile', [round((q ^ m).volume(), 2) for q in tr], 'stump', round((s.translate((*SOCK[4], BASE)) ^ m).volume(), 2), 'top on trunk', round((st ^ p.translate((0, 0, BARE))).volume(), 2))
    if 'preview' in sys.argv:
        import trimesh; ex = lambda q, n: trimesh.Trimesh(np.asarray(q.to_mesh().vert_properties)[:, :3], np.asarray(q.to_mesh().tri_verts)).export(str(d / n))
        use = SOCK[:4]; ex(M.batch_boolean([st.translate((x, y, BASE)) for x, y in use] + [s.translate((x, y, BASE)) for x, y in SOCK[4:]], ADD), 'v_wood.stl'); ex(M.batch_boolean([p.rotate((0, 0, 50 * i)).translate((x, y, BASE + BARE)) for i, (x, y) in enumerate(use)], ADD), 'v_green.stl')
