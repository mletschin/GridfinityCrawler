"""Waterfall_4x4_E10_W52: hard terrain climb, same edges as the rock steps (10 mm in, 52 mm out). mm, +Z up.
Twisting entry boulders, an 18 mm ledge, a shelf that leans sideways, then a 24 mm near-vertical ledge, all inside a winding V gully narrower than the truck.
Run: python generate_waterfall.py [voxel] [out folder]"""
import sys
from pathlib import Path
import generate_rock_steps_v3 as S
from generate_rock_steps_v3 import *
LEDGES = ((103, 10, 28), (52, 28, 52))                              # distance from the top edge, height before, height after
def centre(d): return 15 * np.sin((d - 20) / 19.)                   # the gully floor winds left and right
def height(X, Y):
    d = X + W; q = d + 5 * wob(X, Y, .42, 5) + 2.5 * wob(X, Y, 1.1, 6); h = np.full(X.shape, 10.)
    for a, lo, hi in LEDGES: h = h + (hi - lo) * sm(-a - 4, -a + 4, -q)
    gully = sm(16, 34, d) * (1 - sm(84, 118, d)); v = np.maximum(abs(Y - centre(d)) - 17, 0)
    wall = gully * 27 * (1 - np.exp(-v * .85 / 27)) ; lean = gully * np.clip(Y - centre(d), -17, 17) * .30 * np.sign(np.sin(d / 16.))
    return np.minimum(np.maximum(h + wall + lean + gully * 2.2 * wob(X, Y, .5, 7), 10), 10 + np.maximum(half(d) - abs(Y), 0) * 5)
def rocks():
    r = np.random.default_rng(8)
    out = [R_(54, -22, 27, 15, 17, 16, 25, 12, 21, joints=12, wear=.15), R_(38, 25, 31, 15, 16, 18, -20, -12, 22, joints=12, wear=.14), R_(66, 30, 20, 11, 13, 12, 10, 9, 23),                       # entry: one wheel up, then the other
           R_(68, 68, 27, 14, 13, 16, 35, 10, 61, joints=11, wear=.14), R_(67, -66, 30, 15, 15, 18, -25, -10, 73, joints=11, wear=.14), R_(72, -4, 16, 8, 9, 8, 10, 8, 505)]
    for x in (-46, -24, -2):                                         # wedged boulders along the gully walls
        for s in (-1, 1):
            y = float(centre(x + W)) + s * r.uniform(40, 46); y = np.clip(y, -58, 58); g = float(height(np.array([[float(x)]]), np.array([[y]]))[0, 0]); a = r.uniform(11, 16)
            out.append(R_(x + r.uniform(-4, 4), y, g + r.uniform(3, 9), a, r.uniform(11, 15), r.uniform(13, 18), r.uniform(-40, 40), r.uniform(-14, 14), 600 + len(out), joints=12, wear=.14))
    for x, dy, t in ((-38, -9, 57), (12, 10, 36)): out.append(R_(x, float(centre(x + W)) + dy, t - 3, 9, 10, 10, 20, 8, 700 + len(out), joints=10, wear=.12))   # chockstones on each lip
    return out
def build(h):
    """As the X3 tile, but tall enough that the gully walls keep their own tops."""
    o = rrect(2 * W, 2 * W, 3.75); t = T.terrain(h) ^ o.extrude(90).translate((0, 0, Z0 + .3)); t = M.batch_boolean([q for q in t.decompose() if q.volume() > 50], ADD)
    return max((t + o.extrude(SLAB_TOP - 4.73).translate((0, 0, 4.73)) + at(foot(), T.cells(4, 4))).decompose(), key=lambda q: q.volume())
if __name__ == '__main__':
    h = float(sys.argv[1]) if len(sys.argv) > 1 else .7; d = Path(sys.argv[2])
    RT.step_rocks = rocks; RT.edge_steps = S.edges; RT.HEIGHT['steps'] = height; T.build = build; m = RT.make('steps', h); m = max(m.decompose(), key=lambda q: q.volume())
    save(m, str(d / 'Waterfall_4x4_E10_W52.stl')); b = m.bounding_box(); print([round(b[q + 3] - b[q], 1) for q in range(3)], 'cm3', round(m.volume() / 1000))
