"""Side box frames laid flat on the plate instead of stacked (the six-high stack failed on the A1 Mini, Dec 31). Same frames as the stack."""
from generate_organizers import *
from pathlib import Path
H = Path(__file__).parent; a = stack_base(3, 4); b = stack_base(3, 2)
pair = union([b.translate((0, -P - 1.5, 0)), b.translate((0, P + 1.5, 0))])
for n, m, k in (('Side_Box_Base_Flat_3x4', a, 1), ('Side_Box_Base_Flat_3x2_Pair', pair, 2)):
    q = m.bounding_box(); s = [round(q[i + 3] - q[i], 1) for i in range(3)]; assert len(m.decompose()) == k and max(s[:2]) < 176; save(m, str(H / (n + '.stl'))); print(n, s)
