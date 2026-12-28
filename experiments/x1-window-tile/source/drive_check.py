"""Simple driving geometry on the real STL surfaces. It does not model grip, suspension or weight.

Truck: 152 x 70 mm body (Axial), 99 mm wheelbase (Axial, Bronco), 34 mm tyres (press review).
Assumed: 54 mm track, 14 mm tyre width. Straight lines are driven, four wheels at a time, on a 1 mm height map.
"""
from generate_x1 import *
WB, TRACK, R, TW, LEN, WID = 99., 54., 17., 14., 152., 70.

def triangles(m):
    g = m.to_mesh(); return np.asarray(g.vert_properties)[:, :3][np.asarray(g.tri_verts)].astype(float)

def height_map(m, half=84):
    """Highest surface at each 1 mm cell, centred on the origin."""
    N = 2 * half; H = np.full((N, N), np.nan); t = triangles(m)
    t = t[np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])[:, 2] > 1e-6]
    for a, b, c in t:
        x0, y0 = np.floor(np.minimum(np.minimum(a, b), c)[:2] + half).astype(int); x1, y1 = np.ceil(np.maximum(np.maximum(a, b), c)[:2] + half).astype(int)
        x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, N - 1), min(y1, N - 1)
        if x1 < x0 or y1 < y0: continue
        X, Y = np.meshgrid(np.arange(x0, x1 + 1) + .5 - half, np.arange(y0, y1 + 1) + .5 - half, indexing='ij')
        d = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
        l = ((b[1] - c[1]) * (X - c[0]) + (c[0] - b[0]) * (Y - c[1])) / d; m_ = ((c[1] - a[1]) * (X - c[0]) + (a[0] - c[0]) * (Y - c[1])) / d; k = 1 - l - m_
        s = H[x0:x1 + 1, y0:y1 + 1]; ok = (l >= -1e-6) & (m_ >= -1e-6) & (k >= -1e-6); z = l * a[2] + m_ * b[2] + k * c[2]
        s[ok] = np.fmax(s[ok], z[ok])
    return H

def pad(H, level=10, n=100):                       # flat approach at port height on every side
    G = np.full((H.shape[0] + 2 * n,) * 2, float(level)); G[n:-n, n:-n] = np.where(np.isnan(H), level, H); return G

def axle(G, cx, cy, vx, vy):
    a = np.arange(-R + 1, R, 2)[:, None]; b = np.linspace(-TW / 2, TW / 2, 5)[None, :]
    i = np.clip(cx + a * vx - b * vy, 0, G.shape[0] - 1).astype(int); j = np.clip(cy + a * vy + b * vx, 0, G.shape[1] - 1).astype(int)
    return (G[i, j] + np.sqrt(R * R - a * a)).max()

def line(G, p, q):
    """Return steepest pitch, steepest side tilt, tallest wheel twist and the belly height needed to clear."""
    p, q = np.array(p, float), np.array(q, float); L = np.hypot(*(q - p)); v = (q - p) / L; s = np.array([-v[1], v[0]]); out = []
    for d in np.arange(0, L, 4):
        c = p + v * d; z = np.array([[axle(G, *(c + v * e * WB / 2 + s * o * TRACK / 2), *v) for o in (-1, 1)] for e in (-1, 1)])
        f = z.mean(1); belly = -99
        for e in np.arange(-30, 31, 5):
            for o in np.arange(-12, 13, 6):
                u = c + v * e + s * o; ground = G[int(np.clip(u[0], 0, G.shape[0] - 1)), int(np.clip(u[1], 0, G.shape[1] - 1))]
                belly = max(belly, ground - (f[0] + (f[1] - f[0]) * (e / WB + .5) - R))
        out.append((np.degrees(np.arctan((f[1] - f[0]) / WB)), np.degrees(np.arctan((z[:, 1].mean() - z[:, 0].mean()) / TRACK)), abs((z[0, 1] - z[0, 0]) - (z[1, 1] - z[1, 0])), belly))
    o = np.array(out); return abs(o[:, 0]).max(), abs(o[:, 1]).max(), o[:, 2].max(), o[:, 3].max()

def report(name, H):
    G = pad(H); n = 100; mid = n + 84
    for off in (-24, -12, 0, 12, 24):
        print(f'  {name:34s} line {off:+3d}: ' + 'pitch %4.1f  tilt %4.1f  wheel twist %4.1f mm  belly needed %4.1f mm' % line(G, (mid + off, 40), (mid + off, 2 * mid - 40)))

def swing(post, wall_x=None, wall_far=None, wb=WB):
    """Largest single-sweep turning radius (rear axle centre) for a south to east turn on one 168 mm tile.
    post: list of (x0, y0, x1, y1) solids. Origin is the tile's SW corner."""
    front, rear = wb + (LEN - wb) / 2, -(LEN - wb) / 2
    edge = np.array([(u, w) for u in np.linspace(rear, front, 24) for w in (-WID / 2, 0, WID / 2)] + [(u, w) for u in (rear, front) for w in np.linspace(-WID / 2, WID / 2, 9)])
    tyres = np.array([(u, w) for u in (0, wb) for w in (-TRACK / 2 - TW / 2, TRACK / 2 + TW / 2)]); best = (0,)
    for rad in np.arange(170, 30, -2.):
        for x0 in np.arange(30, 110, 4.):
            for y0 in np.arange(-120, 100, 6.):
                ok = True
                for t in np.linspace(0, np.pi / 2, 19):
                    a = np.pi / 2 - t; c = np.array([x0 + rad - rad * np.cos(t), y0 + rad * np.sin(t)]); rot = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
                    B = edge @ rot.T + c; T = tyres @ rot.T + c; on = (B[:, 0] > 0) & (B[:, 0] < 168) & (B[:, 1] > 0) & (B[:, 1] < 168)
                    if wall_x is not None and (B[on | (B[:, 1] > 0), 0] < wall_x).any(): ok = False
                    if wall_far is not None and (B[:, 1] > wall_far).any(): ok = False
                    if (T[T[:, 1] > 0, 0] < 0).any() or (T[:, 1] > 168).any(): ok = False                       # tyres stay on the tile
                    if (T[T[:, 1] < 0][:, 0] < 34 - 1).any() or (T[T[:, 1] < 0][:, 0] > 134 + 1).any(): ok = False   # and inside the 100 mm port
                    if (T[T[:, 0] > 168][:, 1] < 33).any() or (T[T[:, 0] > 168][:, 1] > 135).any(): ok = False
                    for a0, b0, a1, b1 in post:
                        if ((B[:, 0] > a0) & (B[:, 0] < a1) & (B[:, 1] > b0) & (B[:, 1] < b1)).any(): ok = False
                    if not ok: break
                if ok: return rad, np.degrees(np.arctan(wb / rad)), x0, y0
    return best

if __name__ == '__main__':
    one = lambda folder, prefix: load(next(folder.glob(prefix + '*.stl')))
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if which in ('all', 'lines'):
        t01 = one(ROOT / 'v9/STLs', 'V9_T01'); f01 = one(ROOT / 'v9/STLs', 'V9_F01'); f02 = one(ROOT / 'v9/STLs', 'V9_F02'); c = (-83.75, -83.75, 0)
        bare = t01.translate(c); full = bare + f01.translate((5.25 - 83.75, 5.25 - 83.75, 10.36)) + f02.translate((11 - 83.75, 127.5 - 83.75, 16.05))
        report('V9 T01, no accents', height_map(bare)); report('V9 T01, both accents', height_map(full))
        ring = one(OUT, 'X1_Window')
        tr = load(ROOT / 'addons/Trail_2x2.stl'); b = tr.bounding_box(); tr = tr.translate((-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, 0))
        for n, k in (('X1 tile + Trail_2x2', tr), ('X1 tile + Ledges', one(OUT, 'X1_Core_2x2_Ledges')), ('X1 tile + Boulders', one(OUT, 'X1_Core_2x2_Boulders'))): report(n, height_map(ring + k))
    if which in ('all', 'turn'):
        h = 12; posts = [(x - h, y - h, x + h, y + h) for x in (16, 151.5) for y in (16, 151.5)]
        cases = {'open corner tile': ([], None), 'tunnel posts only': (posts, None), 'tunnel posts and the solid side of V8_A1': (posts, 0)}
        pick = sys.argv[2:] and [list(cases)[int(sys.argv[2])]] or cases
        for n in pick:
            r = swing(*cases[n])
            print(f'  {n}: ' + ('radius %d mm, about %.0f deg of steering' % r[:2] if r[0] else 'no single sweep between 170 and 32 mm radius, needs a reversing move'))
