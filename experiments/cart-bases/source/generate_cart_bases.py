"""Main tray grid for the U.S. General 30 in 4-drawer cart, as two stacks that print flat and snap apart. mm, +Z up.
Piece sizes, edge strips and the two bracket cutouts follow "U.S. GENERAL 30 in., 4-Drawer Tech Cart Gridfinity" by Gomer746
(https://makerworld.com/en/models/3005497, CC BY-SA). The frames themselves are rebuilt with our own profile, without its clip slots.
Assembled, from the front: 680 x 406 mm, 16 x 9 full cells, 14 mm strips front and back, 4 mm left and right.
  front: L5 M6 R5, five rows each      back: L5 M6 R5, four rows each, cutouts in L and R
Run: python generate_cart_bases.py [out folder]"""
import sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(R / 'source'))
from course import M, m3, P, frust, rrect, save, np
CS = m3.CrossSection; ADD = m3.OpType.Add; TOP, GAP, STRIP, SIDE = 4., .2, 14., 4.
union = lambda q: M.batch_boolean(list(q), ADD)
CUT = (81.2, 54.2)                               # bracket cutout, from the inner back corner of L and R

def opening(w, d):
    """Same socket walls as the drawer bases, for a cell of any size."""
    from course import hole
    h = hole(); s = []
    for z in np.r_[0, .7, 2.5, TOP]:             # socket half width at the profile's corners, read off the tested one
        b = h.slice(float(min(max(z, .001), 4.64))).bounds(); s.append((z, (b[2] - b[0]) / 2))
    s[0] = (-.01, s[0][1]); s[-1] = (TOP + .01, s[-1][1]); out = []
    for (z0, a), (z1, b) in zip(s, s[1:]):
        t = [rrect(w - P + 2 * q, d - P + 2 * q, min(4 - (P / 2 - q), min(w, d) / 2 - .8)).extrude(.001).translate((0, 0, z)) for z, q in ((z0, a), (z1 - .001, b))]
        out.append(M.batch_hull(t))
    return union(out)

def piece(nx, ny, side=0, cut=False):
    """Lattice columns start at x = 0; the 14 mm strip is y 0 to 14, rows follow. side: -1 or 1 adds the 4 mm border there."""
    x0, x1 = (-SIDE if side < 0 else 0), nx * P + (SIDE if side > 0 else 0); H = STRIP + ny * P
    b = rrect(x1 - x0, H, 3).extrude(TOP).translate(((x0 + x1) / 2, H / 2, 0)); o, s = opening(P, P), opening(P, STRIP)
    b -= union([o.translate((P * (i + .5), STRIP + P * (j + .5), 0)) for i in range(nx) for j in range(ny)] + [s.translate((P * (i + .5), STRIP / 2, 0)) for i in range(nx)])
    return b - cutbox(nx, side) if cut else b

def cutbox(nx, side):
    """The cutout sits at the joint with the middle piece, on the side away from the border."""
    return M.cube((*CUT, 20)).translate((nx * P - CUT[0] if side < 0 else 0, 0, -5))

def seat(p, below):
    """Cut the underside back so it starts on the ribs below and widens at 45 degrees."""
    s = p.slice(TOP - .01) ^ below.slice(TOP - .01).offset(.02, m3.JoinType.Miter, 2); n = 20
    return p ^ union([(s.offset(.2 * i, m3.JoinType.Miter, 4)).extrude(.2 if i < n else 1).translate((0, 0, .2 * i)) for i in range(n + 1)])

def stack(levels):
    """levels: lists of loose bodies that share a height. The first body of each is the part, the others are scrap."""
    out, below = [], None
    for k, q in enumerate(levels):
        q = [seat(b, below) for b in q] if below else q; below = union(q); out.append([b.translate((0, 0, k * (TOP + GAP))) for b in q])
    return out

def ends():
    # Back pieces are turned half way round, so their strip is at y = 0 too and the border changes sides.
    # Left and right borders alternate, so no two wide borders lie on each other and stick.
    lb, rb = piece(5, 4, 1, True), piece(5, 4, -1, True); plug = piece(5, 4, -1) ^ M.cube((CUT[0] - .6, CUT[1] - .6, 20)).translate((5 * P - CUT[0] + .6, 0, -5))
    return stack([[piece(5, 5, -1)], [piece(5, 5, 1)], [rb, plug], [lb]])
def middle():
    row = piece(6, 5) ^ M.cube((999, 999, 20)).translate((-9, STRIP + 4 * P + .5, -5)); return stack([[piece(6, 5)], [piece(6, 4), row]])
post = lambda x, y, n: M.cylinder(n * (TOP + GAP) - GAP, 6, 6, 64).translate((x, y, 0))   # loose; slicers refuse a layer with nothing in it
SETS = dict(Cart_Tray_Ends_Stack_of_4=(ends, 4, 5), Cart_Tray_Middle_Stack_of_2=(middle, 2, 6))
if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / 'STLs'
    for n, (f, k, nx) in SETS.items():
        q = [b for l in f() for b in l]; m = union(q + [post(P * 2.5, STRIP + P * 1.5, k)]); b = m.bounding_box(); save(m, str(out / (n + '.stl')))
        print(n, [round(b[i + 3] - b[i], 2) for i in range(3)], 'bodies', len(m.decompose()), 'expected', len(q) + 1, 'g PETG', round(m.volume() * 1.27e-3), 'each cm3', [round(x.volume() / 1e3, 1) for x in q])
