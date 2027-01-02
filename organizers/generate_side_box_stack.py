"""Grid for the 10 x 6 square side box top as one snap-apart stack: four 3x4 and two 3x2 frames. Same frames as Drawer_Base_Stack_One_7x8_Drawer."""
from generate_organizers import *
from pathlib import Path
q = base_stack([(3, 4)] * 4 + [(3, 2)] * 2); H = 6 * 4.2 - .2
post = M.cylinder(H, 6, 6, 64).translate((0, 21, 0)); assert max((post ^ b).volume() for b in q) < 1e-6
assert max((q[i] ^ q[j]).volume() for i in range(6) for j in range(i)) < 1e-6
for a, b in zip(q, q[1:]): u = b.slice(b.bounding_box()[2] + .1) - a.project().offset(.3); assert u.area() < .5, u.area()
m = union(q + [post]); b = m.bounding_box(); save(m, str(Path(__file__).parent / 'Side_Box_Base_Stack_10x6.stl')); print([round(b[k + 3] - b[k], 1) for k in range(3)], 'pieces', len(m.decompose()))
