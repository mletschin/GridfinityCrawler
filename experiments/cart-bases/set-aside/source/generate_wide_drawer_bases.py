"""Grids for the two full-width drawers of the same cart, as two stacks of six. mm, +Z up.
One drawer: 651 x 355.6 mm, 15 x 8 full cells in six 5 x 4 pieces, open strips of 10.5 mm at the sides and 9.8 mm front and back.
The MakerWorld grid (see README) is 660.4 wide. Mike's tape and a buyer both say 25 3/4 in, 654 mm, so the side strips are narrower here.
Run: python generate_wide_drawer_bases.py [out folder]"""
from generate_cart_bases import *
SX, SY = 10.5, 9.8
def wide(side=0, nx=5, ny=4):
    """Strip at y = 0, rows follow. side -1 or 1 adds the side strip."""
    xs = ([(-SX / 2, SX)] if side < 0 else []) + [(P * (i + .5), P) for i in range(nx)] + ([(nx * P + SX / 2, SX)] if side > 0 else []); ys = [(SY / 2, SY)] + [(SY + P * (j + .5), P) for j in range(ny)]
    a, b = xs[0][0] - xs[0][1] / 2, xs[-1][0] + xs[-1][1] / 2; H = SY + ny * P; O = {(w, d): opening(w, d) for _, w in xs for _, d in ys}
    return rrect(b - a, H, 3).extrude(TOP).translate(((a + b) / 2, H / 2, 0)) - union([O[w, d].translate((x, y, 0)) for x, w in xs for y, d in ys])
def pile(side): return stack([[wide(side)]] * 4 + [[wide()]] * 2)
WIDE = dict(Wide_Drawer_Stack_A_of_6=-1, Wide_Drawer_Stack_B_of_6=1)
if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / 'STLs'
    for n, s in WIDE.items():
        q = [l[0] for l in pile(s)]; m = union(q + [post(P * 2.5, SY + P * 1.5, 6)]); b = m.bounding_box(); save(m, str(out / (n + '.stl'))); print(n, [round(b[i + 3] - b[i], 2) for i in range(3)], 'bodies', len(m.decompose()), 'g PETG', round(m.volume() * 1.27e-3))
