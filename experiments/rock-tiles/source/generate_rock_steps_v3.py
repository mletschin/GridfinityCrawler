"""Rock_Steps_4x4_ES10_W52_v3 and its mirror EN10: terrain climb tile, ledges from 10 mm up to 52 mm at the west edge. mm, +Z up.
v3: both sides are boulder walls like the climb tile, and the climb is about 120 mm wide at the bottom, widening to the full tile at the top,
so it looks finished next to the climb or canyon with nothing beside it. Feet, 42 mm grid and edge heights are unchanged.
Run: python generate_rock_steps_v3.py [voxel] [out folder]"""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[2] / 'climb/source')]
import generate_climb as C
from generate_climb import *
NARROW = 23.                                                        # each side steps in this much by the bottom of the climb
def half(d): return W - NARROW * sm(6, 92, d)
def height(X, Y):
    d = X + W; b = sm(14, 70, d); q = d + b * (.62 * np.maximum(-14 - Y, 0) + .30 * np.maximum(Y - 34, 0)) + 6.5 * wob(X, Y, .42, 5) + 3.2 * wob(X, Y, 1.1, 6); h = np.full(X.shape, 10.)
    for (a, z), (_, z0) in zip(RT.STEP[1:], RT.STEP): h = h + (z - z0) * sm(-a - 3.0, -a + 3.0, -q)
    tread = 1.5 * wob(X, Y, .5, 7) * sm(12, 22, h) * sm(0, 14, d)
    return np.minimum(h + tread, 10 + np.maximum(half(d) - abs(Y), 0) * 5)
def top(x, y): return float(height(np.array([[float(x)]]), np.array([[float(y)]]))[0, 0])
def rocks():
    r = np.random.default_rng(12); out = [R_(66, 66, 27, 16, 15, 16, 35, 10, 61, joints=11, wear=.14), R_(66, -62, 28, 16, 18, 16, -25, -10, 73, joints=11, wear=.14), R_(72, 28, 17, 9, 10, 9, 10, 10, 77),
        R_(48, -20, 16.5, 10, 12, 9, 30, 9, 501), R_(40, 28, 17, 11, 9, 9, -20, -9, 503), R_(16, -58, 16.5, 9, 10, 8, 15, 10, 505)]
    for k, (d, z) in enumerate(RT.STEP[1:]):                        # broken slabs along every ledge
        y = -34 - 8 * k + r.uniform(-4, 4)
        while y < 62:
            b = r.uniform(9, 15); f = min(d / 70, 1); x = -W + d - 5 - f * (.62 * max(-14 - (y + b), 0) + .30 * max(y + b - 34, 0)) + r.uniform(-4, 4); a = r.uniform(9, 14); t = z + r.uniform(-1.5, 4.2) if k < 3 else z + r.uniform(-1.2, .8)
            if x - a > -W + 9 or k == 3: out.append(R_(max(x, -W + a + 11), y + b, t, a, b, r.uniform(9, 13), r.uniform(-22, 22), r.uniform(-7, 7), 400 + len(out), wear=r.uniform(.05, .10)))
            y += 2 * b * r.uniform(.8, 1.05)
    for s, end in ((-1, 2.), (1, 26.)):                             # low guard rocks along both rims
        x = -60.
        while x < end:
            a = r.uniform(8, 12); y = s * (float(half(x + W)) - 9 + r.uniform(-1, 1)); g = top(x, y * .86)
            if g > 16: out.append(R_(x, y, g + r.uniform(4, 8), a, r.uniform(7, 9), r.uniform(11, 15), r.uniform(-25, 25), r.uniform(-9, 9), 700 + len(out), joints=11, wear=.13))
            x += a * r.uniform(2.0, 2.9)
    return out
def talus():
    """Loose boulders at the foot of the side walls, on the green ground."""
    r = np.random.default_rng(5); out, p = [], []; tries = 0
    while len(out) < 46 and tries < 9000:
        tries += 1; a = r.choice([r.uniform(4.5, 7.5), r.uniform(2, 4)], p=[.35, .65]); x = r.uniform(-50, 48); s = r.choice([-1, 1]); y = float(half(x + W)) + r.uniform(-1, 15)
        if y + a > W - 1.5 or any(np.hypot(x - u, s * y - v) < .8 * (a + b) for u, v, b in p): continue
        p.append((x, s * y, a)); out.append(Big(x, s * y, 10 + a * r.uniform(.6, 1.1), a, a * r.uniform(.65, .95), a * r.uniform(.6, .9), r.uniform(0, 180), r.uniform(-22, 22), 3000 + len(out), joints=int(r.integers(8, 12)), wear=r.uniform(.1, .17), scars=int(a > 3), flakes=int(a > 3), cracks=0, rough=min(1., a / 5)))
    return out
@njit(cache=False, parallel=True)
def walls(F, z0, h, x0, w, D, hw):
    """Side walls: packed boulders, stepping back from a flush west face. Fades out past the lowest ledge."""
    for i in prange(F.shape[0]):
        x = x0 + i * h; f = x + w; off = 60 * max(0., min(1., (f - 100) / 22))
        for j in range(F.shape[1]):
            y = x0 + j * h; e = hw[i] - abs(y); s = int(y > 0)
            for n in range(F.shape[2]):
                z = z0 + n * h
                if z > 10.3: F[i, j, n] = smax(F[i, j, n], (z - 10.15 - off - 5.0 * max(e - .5 - D[s, i, n] * min(1., (z - 10.3) / 5) * min(1., max(f, 0) / 5), 0)) * .196, .5)
@njit(cache=False, parallel=True)
def outer(F, z0, h, x0, w):
    """Nothing may pass the tile outline; west edge is a 52 mm face with a clear lane on top."""
    for i in prange(F.shape[0]):
        x = x0 + i * h; f = x + w; t = min(max((f - 40) / 50, 0.), 1.); 
        for j in range(F.shape[1]):
            y = x0 + j * h; k = 1.6 if w - x < w - abs(y) else 8.6 - 7 * t * t * (3 - 2 * t)
            for n in range(F.shape[2]):
                z = z0 + n * h; e = min(w - x, w - abs(y))
                if z > 10.3: F[i, j, n] = smax(F[i, j, n], (z - 10.15 - k * max(e - .5, 0)) / np.sqrt(1 + k * k), .5)
                if z > 52.3: F[i, j, n] = smax(F[i, j, n], (z - 52.1 - .55 * max(f - 9, 0)) * .8, .5)
CALLS = [0]
def edges(F, z0, h, x0, w):
    ax = x0 + h * np.arange(F.shape[0]); CALLS[0] += 1
    if CALLS[0] == 2:                                               # after the ground is in: carve the walls, then put the loose boulders at their feet
        walls(F, z0, h, x0, w, np.stack([relief(ax, z0 + h * np.arange(F.shape[2]), k) for k in (79, 61)]), half(ax + w))
        for b in talus(): b.into(F, x0, h)
    outer(F, z0, h, x0, w)
if __name__ == '__main__':
    h = float(sys.argv[1]) if len(sys.argv) > 1 else .35; d = Path(sys.argv[2]) if len(sys.argv) > 2 else RT.OUTDIR
    RT.step_rocks = rocks; RT.edge_steps = edges; RT.HEIGHT['steps'] = height; m = RT.make('steps', h)
    m = max(m.decompose(), key=lambda q: q.volume())
    for n, q in (('ES10', m), ('EN10', m.mirror((0, 1, 0)))): save(q, str(d / f'Rock_Steps_4x4_{n}_W52_v3.stl'))
    b = m.bounding_box(); print([round(b[q + 3] - b[q], 1) for q in range(3)], 'cm3', round(m.volume() / 1000), 'bodies', len(m.decompose()))
