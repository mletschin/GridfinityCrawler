"""One-piece swinging log bridge for the canyon tile. Prints flat and assembled, no supports, then hangs from two end plates.
x runs along the bridge, z 0 is the print bed. All mm. Run: python generate_log_bridge.py"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[2] / 'source'))
from course import M, m3, save, np
ADD = m3.OpType.Add; C = m3.CrossSection
LINKS, PITCH, R, ZC = 9, 12.9, 5.0, 3.9          # joints, printed log spacing, log radius, log axis height
PIN, GAP, RING, LW = 2.1, .35, 4.4, 4.0          # hinge pin radius, air gap, link outer radius, link width
STA = (25.5, 33.5)                               # links alternate between these two distances from the middle
HANG = 59.75                                     # end log axis from the tile centre once clipped in
PLATE, X0, X1, YH, NECK = 8.0, 7.0, 20.0, 61.6, 43.6   # end plate: thickness, inner and outer edge past the end log, half widths
BUMP, ARM, SLIT, AY = 1.6, 2.0, 1.6, (20., 42.)  # v2 spring tab along the outer edge: bump height, arm thickness, slit, root and tip distance from the middle. It pushes the plate against the shoulders
PX, PY, PH = 13.2, 50.6, 40.                     # posts

def log(length, r, seed, axis='y'):
    """A slightly crooked round log with bark grooves and growth rings on the ends."""
    g = np.random.default_rng(seed); n, k = 72, max(int(length / 1.5), 4); th = np.arange(n) * 2 * np.pi / n; u = np.linspace(-length / 2, length / 2, k + 1); p = g.uniform(0, 6.28, 12); T, U = np.meshgrid(th, u)
    rad = r - .28 + .16 * np.sin(2 * T + p[0] + U / 31) + .14 * np.sin(3 * T + p[1] - U / 19) - .3 * np.maximum(np.sin(11 * T + 1.3 * np.sin(U / 7 + p[2]) + p[3]), 0) ** 3 + .1 * np.sin(U / 3.1 + 5 * T + p[4])
    rad[0] -= .7; rad[-1] -= .7; u2 = u.copy()
    V = np.stack([rad * np.cos(T), U, rad * np.sin(T)], -1).reshape(-1, 3); a = np.arange(k)[:, None] * n + np.arange(n); b = np.arange(k)[:, None] * n + (np.arange(n) + 1) % n
    F = [np.stack([a, a + n, b], -1).reshape(-1, 3), np.stack([b, a + n, b + n], -1).reshape(-1, 3)]; V = np.vstack([V, [[0, u[0], 0], [0, u[-1], 0]]]); i = np.arange(n); j = (i + 1) % n; L = len(V)
    F += [np.stack([np.full(n, L - 2), i, j], -1), np.stack([np.full(n, L - 1), k * n + j, k * n + i], -1)]
    m = M(m3.Mesh(V.astype('f4'), np.concatenate(F).astype('u4')))
    if m.volume() < 0: m = M(m3.Mesh(V.astype('f4'), np.concatenate(F)[:, ::-1].astype('u4')))
    assert m.status() == m3.Error.NoError, m.status()
    for e in (-1, 1):
        for q in (.35, .68): m -= M.batch_boolean([M.cylinder(.7, r * q + .3, r * q + .3, 40, True) - M.cylinder(2, r * q - .3, r * q - .3, 40, True)], ADD).rotate((90, 0, 0)).translate((0, e * length / 2, 0))
    return m
rod = lambda r, w, n=48: M.cylinder(w, r, r, n, True).rotate((90, 0, 0))
def stations(k): s = STA[k % 2]; return (-s, s)
def slotted(m, ks):
    """Cut room for the links and leave the hinge pin."""
    for k in ks:
        for y in stations(k): m = m - rod(RING + 1.4, LW + 2 * GAP + .1).translate((0, y, 0)) + rod(PIN, LW + 3).translate((0, y, 0))
    return m
above = lambda m, z=0.: m.trim_by_plane((0, 0, 1), z)
def link():
    """Axis midway between two logs, centred on x 0."""
    h = PITCH / 2; o = M.batch_hull([rod(RING, LW).translate((s * h, 0, 0)) for s in (-1, 1)])
    # teardrop holes: the roof of each hole peaks at 45 degrees so it prints clean
    for s in (-1, 1):
        r = PIN + GAP; o -= (rod(r, LW + 2) + M.batch_hull([rod(r * .72, LW + 2).translate((0, 0, r * .30))])).translate((s * h, 0, 0))
    return o
def plate(seed):
    """Right hand end plate, end log axis at x 0, printed bed at z -ZC."""
    P = [C.square((X1 - X0, 2 * YH)).translate((X0, -YH)), C.square((X0 + 1, 2 * NECK)).translate((0, -NECK))]; s = C.batch_boolean(P, ADD)
    s -= C.batch_boolean([C.square((SLIT, AY[1] - AY[0] + 1.6)).translate((X1 - ARM - SLIT, y)) for y in (AY[0], -AY[1] - 1.6)] + [C.square((ARM + 1, 1.6)).translate((X1 - ARM - .5, y)) for y in (AY[1], -AY[1] - 1.6)], ADD)
    m = s.extrude(PLATE).translate((0, 0, -ZC)); z = -ZC + 3.4
    for e in (-1, 1): m += M.batch_hull([M.cube((.02, 6.4, 4.4), True).translate((X1 - .3, e * (AY[1] - 3.4), z)), M.cube((.02, 5., .8), True).translate((X1 + BUMP, e * (AY[1] - 3.4), z))])
    g = np.random.default_rng(seed); top = -ZC + PLATE
    m -= M.batch_boolean([M.cylinder(2 * NECK - 2 - g.uniform(0, 9), .6, .6, 4, True).rotate((90, 0, 0)).translate((x, g.uniform(-3, 3), top + .1)) for x in (X0 - 1.2, X0 + 3.2, X0 + 7.6)], ADD)
    m += above(log(2 * NECK, R, seed + 5), -ZC)
    for e in (-1, 1):
        q = log(PH, 5.3, seed + 20 + e).rotate((90, 0, 0)).translate((0, 0, PH / 2)); rope = M.batch_boolean([M.revolve(C.circle(1.15, 14).translate((5.15, 0)), 40).rotate((3.5 * (-1) ** i, 2.5, 0)).translate((0, 0, zz)) for i, zz in enumerate((14.2, 16.2, 18.2, 20.2))], ADD)
        q = q + rope - M.cylinder(30, 1.15, 1.15, 16, True).rotate((0, 90, 0)).translate((0, 0, PH - 6)); m += q.trim_by_plane((0, 0, 1), .5).translate((PX, e * PY, -ZC + .0))
    return m.trim_by_plane((0, 0, 1), -ZC)
def parts():
    ends = [slotted(plate(3).rotate((0, 0, 180)), [0]), slotted(plate(8), [LINKS - 1])]; g = np.random.default_rng(2)
    logs = [slotted(above(log(88 + g.uniform(-4, 2), R + g.uniform(-.15, .1), 40 + i).rotate((0, 0, g.uniform(-.8, .8))), -ZC), [i - 1, i]) for i in range(1, LINKS)]
    return ends, logs, above(link(), -ZC)
def assemble(ends, logs, ln, pose):
    """pose(i) gives (x, z, angle) of log i, linkpose(k) the same for link k."""
    J, K = pose; put = lambda m, p: m.rotate((0, -np.degrees(p[2]), 0)).translate((p[0], 0, p[1])); out = [put(m, J[i]) for i, m in zip([0, LINKS] + list(range(1, LINKS)), ends + logs)]
    return out + [put(ln, K[k]).translate((0, y, 0)) for k in range(LINKS) for y in stations(k)]
def flat(): x = (np.arange(LINKS + 1) - LINKS / 2) * PITCH; return [(a, ZC, 0.) for a in x], [((a + b) / 2, ZC, 0.) for a, b in zip(x, x[1:])]
def hung(slack=1., z=ZC):
    """Resting shape when every joint is pulled to the end of its play."""
    d = PITCH + 2 * GAP * slack; k = np.arange(LINKS) - (LINKS - 1) / 2; lo, hi = 0., .3
    for _ in range(60):
        s = (lo + hi) / 2; w = np.arctan(k * s); lo, hi = (s, hi) if (d * np.cos(w)).sum() > 2 * HANG else (lo, s)
    w = np.arctan(k * s); x = np.r_[0, np.cumsum(d * np.cos(w))] - HANG; h = np.r_[0, np.cumsum(d * np.sin(w))]; J = [(a, z + b, 0. if i in (0, LINKS) else (w[i - 1] + w[i]) / 2) for i, (a, b) in enumerate(zip(x, h))]
    return J, [((x[i] + x[i + 1]) / 2, z + (h[i] + h[i + 1]) / 2, w[i]) for i in range(LINKS)]
if __name__ == '__main__':
    P = parts(); A = assemble(*P, flat()); m = M.batch_boolean(A, ADD); b = m.bounding_box(); n = len(m.decompose())
    print('size', [round(b[k + 3] - b[k], 1) for k in range(3)], 'loose bodies', n, 'of', len(A), 'solid g', round(m.volume() / 1000 * 1.24), 'min z', round(b[2], 2)); save(m, str(HERE.parent / 'STLs/Log_Bridge_One_Piece_v2.stl'))
    J, K = hung(); H = assemble(*P, (J, K)); hit = max((H[i] ^ H[j]).volume() for i in range(len(H)) for j in range(i)); print('sag', round(-min(j[1] for j in J) + ZC, 1), 'steepest', round(float(np.degrees(max(abs(k[2]) for k in K))), 1), 'deg, worst overlap hung', round(hit, 2))
    gap = min(A[i].min_gap(A[j], 2.) for i in range(len(A)) for j in range(i)); print('smallest printed gap', round(gap, 3))
