"""Old mine entrance for the mountain's lower lane: scenery timbers, two swinging doors, a boarded side shaft. All mm.
Every part prints flat on its back in one colour, no supports, and fits a 180 mm bed. Hinge pins are 1.75 mm filament.
Run: python generate_mine_entrance.py        writes the STLs and runs the checks"""
import sys, numpy as np, manifold3d as m3, trimesh
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'source')); import course as co
M = m3.Manifold; C = m3.CrossSection
OPEN_W, OPEN_H = 112., 112.        # clear opening; the lane needs 110 of height above the driving surface
T, POST = 12., 17.                 # timber depth and post width
HX, HZ, HY = OPEN_W / 2 + 6, T + 4.2, (22., 88.)     # hinge axis, and hinge heights above the floor
MAG_D, MAG_H = 10.3, 3.2           # 10 x 3 magnets in the back

def timber(L, w, t, seed, wear=.8):
    """beam lying along +x from 0 to L: sawn-log grain, split ends, worn edges; flat back at z = 0"""
    s = .5; x = np.linspace(0, L, int(L / s) + 1); y = np.linspace(-w / 2, w / 2, int(w / s) + 1); X, Y = np.meshgrid(x, y, indexing='ij'); f = lambda sx, sy, k, o=3: co.fbm(X / sx, Y / sy, 1., k, o)
    Yw = Y + 1.1 * f(26, 40, seed); grain = .55 * np.sin(Yw * 2.4 + 5 * f(38, 7, seed + 1)) + 1.5 * f(30, 1.7, seed + 2)
    crack = np.exp(-((Yw - (w * .16 * np.sin(seed))) / .55) ** 2) * np.clip(1 - np.minimum(X, L - X) / (L * .3), 0, 1) * 1.8
    edge = np.clip((np.abs(Y) - (w / 2 - 2.2)) / 2.2, 0, 1) ** 2 * (1.6 + 2.2 * np.maximum(f(9, 9, seed + 3), 0)); Z = np.clip(t - .5 + .55 * grain * wear - crack - edge, 1.2, t + .4)
    ye = Y + np.sign(Y) * (np.abs(Y) > w / 2 - .01) * np.clip(.9 * f(11, 99, seed + 4), -.6, .5); a, b = X.shape; n = a * b
    V = np.vstack([np.stack([X, ye, Z], -1).reshape(-1, 3), np.stack([X, ye, 0 * Z], -1).reshape(-1, 3)]); I = np.arange(n).reshape(a, b); q = lambda A, B, D, E: np.concatenate([np.stack([A, B, D], -1).reshape(-1, 3), np.stack([A, D, E], -1).reshape(-1, 3)])
    top = q(I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]); F = [top, top[:, ::-1] + n]
    for k in (I[:, 0], I[-1, :], I[::-1, -1], I[0, ::-1]): F.append(q(k[:-1] + n, k[1:] + n, k[1:], k[:-1]))
    m = M(m3.Mesh(V.astype('f4'), np.concatenate(F).astype('u4'))); assert m.status() == m3.Error.NoError; return m
def place(m, x, y, deg, z=0): return m.rotate((0, 0, deg)).translate((x, y, z))
def bolt(x, y, z, r=2.6): return M.cylinder(1.9, r + .9, r + .7, 24).translate((x, y, z - .9)) + M.cylinder(2.2, r * .8, r * .72, 6).translate((x, y, z))
def union(p): return M.batch_boolean(p, m3.OpType.Add)
def box(x0, x1, y0, y1, z0, z1): return M.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))
def yrod(x, z, y0, y1, r, n=32): return M.cylinder(y1 - y0, r, r, n).rotate((-90, 0, 0)).translate((x, y0, z))
def knuckle(x, z, y, L, down, foot=3.6):         # printable hinge ring: round on top, filled down to whatever it stands on
    return M.batch_hull([yrod(x, z, y - L / 2, y + L / 2, 3.6), box(x - foot, x + foot, y - L / 2, y + L / 2, down, down + .3)])
PIN = 2.1

def frame():
    H = OPEN_H; p = []
    for s in (-1, 1):
        cx = s * (OPEN_W / 2 + POST / 2 + .6); p.append(place(timber(H + 3, POST, T, 11 + s), cx, 0, 90))
        b = place(timber(30, 9, T - 1.5, 31 + s), s * (OPEN_W / 2 + 4), H - 19, 90 + s * 38)    # short knee brace, trimmed out of the opening below
        p.append(b); p += [bolt(cx, 8, T - .3), bolt(cx, H - 9, T - .3)]
    p.append(place(timber(166, 19, T + 2.5, 5), -83, H + 10, .6)); p.append(place(timber(150, 8, T - 3, 8), -74, H + 22.2, -1.)); m = union(p)
    m += union([bolt(s * 66, H + 10 + s * .7, T + 2.1, 3) for s in (-1, 1)])
    m -= box(-OPEN_W / 2, OPEN_W / 2, -5, H, -5, 60)                                           # guarantees the clear opening
    for s in (-1, 1):
        for y in HY:
            for d in (-6.6, 6.6): m += knuckle(s * HX, HZ, y + d, 6, T - 3)
            m -= yrod(s * HX, HZ, y - 14, y + 14, PIN / 2, 20)
        for y in (16, 100): m -= M.cylinder(MAG_H + 1, MAG_D / 2, MAG_D / 2, 48).translate((s * (OPEN_W / 2 + POST / 2 + .6), y, -1))
    return m ^ box(-90, 90, 0, 200, 0, 60)

def door(side):
    """one leaf, hinge axis at x = 0, leaf runs toward +x. Bottom edge is 2 mm above the floor in the frame"""
    W, H = HX - .8, OPEN_H - 5; n = 5; w = W / n; p = [box(1.5, W - .3, 1, H - 1, 0, 2.2)]; r = np.random.default_rng(7 + side)
    for i in range(n): L = H - r.uniform(0, 3.5); p.append(place(timber(L, w - .7, 4., 60 + 10 * side + i, .8), 1 + w * (i + .5), r.uniform(0, H - L), 90))
    for y in (15, H - 18): p.append(place(timber(W - 5, 9, 2.6, 80 + int(y) + side, .6), 3, y, 0, 3.0))
    a = np.array([7., 20.]); b = np.array([W - 7, H - 23]); d = b - a; p.append(place(timber(float(np.hypot(*d)), 8, 2.4, 95 + side, .6), a[0], a[1], float(np.degrees(np.arctan2(d[1], d[0]))), 3.0))
    m = union(p) ^ box(.8, W, 0, H, 0, 20)
    m -= union([box(1 + w * i - .5, 1 + w * i + .5, -1, H + 1, -1, .8) for i in range(1, n)])          # plank lines on the back, seen when the doors stand open
    for y in HY:
        y -= 2; m -= box(-9, 4.6, y - 10.2, y + 10.2, -1, 20)                                   # room for the frame's knuckles
        m += knuckle(0, 3.7, y, 6.4, 0, 1.3) + box(0, 34, y - 3.2, y + 3.2, 0, 3.5) + M.batch_hull([box(4, 5, y - 3, y + 3, 3.4, 5.9), M.cylinder(2.5, 2.2, 2.2, 24).translate((32, y, 3.4))])
        m += union([bolt(x, y, 5.8, 1.3) for x in (11, 21, 31)]); m -= yrod(0, 3.7, y - 9, y + 9, PIN / 2, 20)
    ring = M.revolve(C.circle(1.2, 20).translate((4.6, 0)), 40).translate((W - 9, H / 2, 5.4)); m += (ring + M.cylinder(4.5, 2.4, 1.9, 20).translate((W - 9, H / 2 + 4.4, 2.6))) ^ box(0, W, 0, H, 0, 30)
    m += box(W - 15, W - 3, H / 2 - 7, H / 2 + 7, 1, 4.8)
    return m if side == 0 else m.mirror((1, 0, 0))

def shaft():
    ow, oh = 58., 74.; p = []
    for s in (-1, 1): p.append(place(timber(oh + 4, 12, 9, 120 + s), s * (ow / 2 + 6), 0, 90 - s * 1.5))
    p.append(place(timber(94, 14, 11, 125), -47, oh + 7, -2.2)); r = np.random.default_rng(3)
    for i, (y, a) in enumerate(((9, 3), (24, -5), (38, 4), (52, -2), (65, 9))): L = 80 - r.uniform(0, 5); p.append(place(timber(L, 11, 3.6, 130 + i), -L / 2 * np.cos(np.radians(a)), y - L / 2 * np.sin(np.radians(a)), a, 7.2))
    m = union(p)
    # boards bridge between the posts, so give them a printable back: thin planks that start on the bed
    m += union([place(timber(oh - 1, 13.2, 7.8, 140 + i, .4), x, 0, 90) for i, x in enumerate((-22, -7.4, 7.4, 22))])
    m += union([bolt(s * 34, y, 10.3, 1.3) for s in (-1, 1) for y in (9 + 1.5 * s, 24 - 3 * s, 38 + 2 * s, 52 - s)])
    for s in (-1, 1): m -= M.cylinder(MAG_H + 1, MAG_D / 2, MAG_D / 2, 48).translate((s * 35, 60, -1))
    return m ^ box(-60, 60, 0, 120, 0, 40)

def tm(m): g = m.to_mesh(); return trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts))
def seated(m, side, deg): s = 1 if side == 0 else -1; m = m.translate((0, 0, -3.7)).rotate((0, s * deg, 0)); return m.translate((-HX if side == 0 else HX, 2, HZ))
def main():
    F, A, B, S = frame(), door(0), door(1), shaft(); ok = True
    plate = union([A.rotate((0, 0, 0)).translate((-66, 0, 0)), B.translate((66, 0, 0))])
    for n, m, k in (('Mine_Frame', F, 1), ('Mine_Doors_Pair', plate, 2), ('Mine_Boarded_Side_Shaft', S, 1)):
        parts = [q for q in m.decompose() if q.volume() > .5]; m = union(parts); t = tm(m); e = t.extents; good = t.is_watertight and len(parts) == k and max(e[:2]) < 176; ok &= good
        m2 = m.translate((-t.bounds.mean(0)[0], -t.bounds.mean(0)[1], -t.bounds[0][2])); co.save(m2, str(HERE / 'STLs' / f'{n}.stl'))
        prev = m.slice(.1); z = .3; worst = 0                                                   # anything starting in mid air, 0.2 mm layers
        while z < e[2]: cur = m.slice(z); worst = max(worst, sum(i.area() for i in cur.decompose() if (i ^ prev.offset(.3)).area() < .01)); prev = cur; z += .2
        print(f'{n}: watertight {t.is_watertight}, pieces {len(parts)}, size {e.round(1)}, {m.volume() / 1e3:.0f} cm3 solid, mid-air starts {worst:.2f} mm2', 'OK' if good and worst < .3 else 'CHECK'); ok &= worst < .3
    b = F ^ box(-OPEN_W / 2 + .01, OPEN_W / 2 - .01, .01, OPEN_H - .01, -1, 60); print('opening blocked by', round(b.volume(), 3), 'mm3'); ok &= b.volume() < .01
    for d in range(0, 176, 5):
        v = [(F ^ seated(m, s, -d)).volume() for s, m in ((0, A), (1, B))]
        if max(v) > .5: print('door', d, 'deg hits frame', [round(x, 1) for x in v]); ok = False
    v = (seated(A, 0, 0) ^ seated(B, 1, 0)).volume(); print('closed doors overlap', round(v, 2)); ok &= v < .01
    print('ALL PASSED' if ok else 'FAILED'); return F, A, B, S
if __name__ == '__main__': (HERE / 'STLs').mkdir(exist_ok=True); main()
