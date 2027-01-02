"""Suspension-style bridge that bolts where the V7/V8 rigid slat bridge goes (210.5 x 104.5 mm, same six M4 holes, same 10 mm landings).
The deck is one stiff piece: its top dips 5.5 mm in the middle, its underside is flat, so it takes no height from the route below.
Rope rails print flat, two needed, and their tabs drop into slots in the deck. All mm. Run: python generate_suspension_bridge.py"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'source'))
from course import M, m3, save, np
C = m3.CrossSection; L, W, H, DIP, FLAT = 210.5, 104.5, 10., 5.5, 20.; ADD = m3.OpType.Add
SLOTS = (26, 78, 132.5, 184.5); RT = 4.2      # tab positions, rail thickness

def top(x):
    t = np.clip((x - FLAT) / (L - 2 * FLAT), 0, 1); return H - DIP * np.sin(np.pi * t)
def deck():
    xs = np.linspace(0, L, 120); side = C([[(0, 0), (L, 0)] + [(x, top(x)) for x in xs[::-1]]])
    m = side.extrude(W).rotate((90, 0, 0)).translate((0, W, 0)); rng = np.random.default_rng(4); cut = []; x = FLAT + 1
    while x < L - FLAT:                                                                  # plank joints: V grooves, a little crooked, top only
        a = rng.uniform(-1.2, 1.2); g = M.cylinder(W + 6, 1.15, 1.15, 4).rotate((90, 0, 0)).translate((0, W / 2 + 3, 0)).rotate((0, 0, a)).translate((x, W / 2, top(x) + .1)); cut.append(g)
        for _ in range(2): cut.append(M.cylinder(rng.uniform(25, 60), .45, .45, 4).rotate((90, 0, a)).translate((x + rng.uniform(3, 9), rng.uniform(40, W - 6), top(x + 6) + .12)))
        x += rng.uniform(11.5, 14)
    for hx in (9, L - 9):
        for hy in (W / 2 - 40, W / 2, W / 2 + 40): cut += [M.cylinder(30, 2.3, 2.3, 48).translate((hx, hy, -5)), M.cylinder(9, 4.4, 4.4, 48).translate((hx, hy, H - 4.2))]
    for sx in SLOTS:
        for sy in (3.6, W - 3.6): cut.append(M.cube((10.4, RT + .4, 30), True).translate((sx, sy, 0)))
    return m - M.batch_boolean(cut, ADD)
def rail():
    """Drawn in x along the bridge and y up from the deck underside, printed lying flat."""
    P = []; bar = lambda a, b, w: P.append(m3.CrossSection.batch_hull([C.circle(w / 2, 20).translate(a), C.circle(w / 2, 20).translate(b)]))
    A, B = 26., L - 26.; rope = lambda x: 20 + 36 * ((x - L / 2) / (A - L / 2)) ** 2
    for x in (A, B): bar((x, 14), (x, 60), 7.5); bar((x - 2.6, 61), (x + 2.6, 61), 8)      # towers
    X = np.linspace(A, B, 45); [bar((a, rope(a)), (b, rope(b)), 3.4) for a, b in zip(X, X[1:])]
    bar((A, 56), (6, 14.5), 3.4); bar((B, 56), (L - 6, 14.5), 3.4)                          # back stays
    low = lambda x: top(x) + 2.6; X = np.linspace(4, L - 4, 60); [bar((a, low(a)), (b, low(b)), 4.4) for a, b in zip(X, X[1:])]
    for x in np.arange(A + 13.2, B - 6, 13.2): bar((x, low(x)), (x, rope(x)), 2.2)
    for x in SLOTS: P.append(C.square((10, top(x) + 1.5)).translate((x - 5, 0.4)))
    return C.batch_boolean(P, ADD).extrude(RT)
if __name__ == '__main__':
    d, r = deck(), rail()
    for n, m in (('Suspension_Bridge_Deck', d), ('Suspension_Bridge_Rope_Rail_Print2', r)):
        b = m.bounding_box(); print(n, m.status(), 'solids', len(m.decompose()), [round(b[k + 3] - b[k], 1) for k in range(3)], round(m.volume() / 1000 * 1.24), 'g solid'); assert len(m.decompose()) == 1; save(m, str(HERE / 'STLs' / (n + '.stl')))
    up = r.rotate((90, 0, 0)); fits = [up.translate((0, y + RT / 2, 0)) for y in (3.6, W - 3.6)]
    print('rail into deck overlap', [round((q ^ d).volume(), 2) for q in fits], 'clear width between rails', round(W - 7.2 - RT, 1), 'thinnest deck', round(min(d.slice(z).area() and z for z in (3.5,)), 1), 'steepest', round(float(np.degrees(np.arctan(np.abs(np.gradient(top(np.linspace(0, L, 400)), L / 399)).max()))), 1), 'deg')
