"""Static fit checks for V9 and X1 on the exported STLs. Overlaps are in cubic mm; 0 means the parts do not collide."""
from generate_x1 import *
STL = OUT; V9 = ROOT / 'v9/STLs'
one = lambda folder, prefix: load(next(folder.glob(prefix + '*.stl')))
hit = lambda a, b: round((a ^ b).volume(), 2)

def centred(m):
    b = m.bounding_box(); return m.translate((-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, 0))

frame = one(STL, 'X1_Base_4x4'); tile = one(STL, 'X1_Window')
cores = {'X1 ledges': one(STL, 'X1_Core_2x2_Ledges'), 'X1 boulders': one(STL, 'X1_Core_2x2_Boulders'),
         'existing Trail_2x2': centred(load(ROOT / 'addons/Trail_2x2.stl')), 'existing Filler_Broken_Rock_2x2': centred(load(ROOT / 'addons/fillers/Filler_Broken_Rock_2x2.stl'))}
nuts = at(M.cylinder(2.4, 5.5 / np.sqrt(3), 5.5 / np.sqrt(3), 6), ANCHORS)
print('ANCHOR FRAME')
print(' window tile / frame', hit(tile, frame), '| M3 nuts / frame', hit(nuts, frame), '| M3 nuts / window tile', hit(nuts, tile))
print(' plastic left above each nut', round(4.65 - NUT_POCKET, 2), 'mm')
wells = at(M.cylinder(8, 1.5, 1.5, 32), ANCHORS)
print(' M3 x 8 shank / frame', hit(wells, frame))
for p in sorted((ROOT / 'v8').glob('V[78]_[AB]?_*.stl')) + [ROOT / 'tested/V5_Easy_Right_Three_Way_4x4.stl', V9 / 'V9_T01_Low_Rock_Trail_NS10_4x4.stl']:
    if any(k in p.name for k in ('Roof', 'Slat')): continue
    m = centred(load(p)); print('  existing', p.stem, '/ frame', hit(m, frame), '/ nuts', hit(m, nuts))
print('CORES IN THE WINDOW')
for n, c in cores.items():
    turns = [hit(c.rotate((0, 0, 90 * k)), tile) for k in range(4)]
    lift = [hit(c.translate((0, 0, z)), tile) for z in (1, 3, 6, 12)]
    print(' ', n, '/ tile at 0-90-180-270 deg', turns, '| while lifting out', lift, '| / frame', hit(c, frame), '| / nuts', hit(c, nuts))
print('LIFT-OUT TUNNEL FLOOR')
f = one(STL, 'X1_A2'); pts = [(x, y) for x in (-67.75, 67.75) for y in (-67.75, 67.75)]
m4 = at(M.cylinder(3.2, 7 / np.sqrt(3), 7 / np.sqrt(3), 6).translate((0, 0, .2)), pts)
rods = at(M.cylinder(30, 2, 2, 48), pts)
print('  floor / frame', hit(f, frame), '| M4 nuts / floor', hit(m4, f), '| M4 nuts / frame', hit(m4, frame), '| M4 rods / floor', hit(rods, f), '| rods / frame', hit(rods, frame))
heads = at(M.cylinder(3.2, 2.85, 2.85, 32).translate((0, 0, M3_SEAT)), ANCHORS); print('  M3 heads / floor', hit(heads, f))
print('ANCHOR POINTS THAT LINE UP when a 4x4 obstacle moves by whole cells')
lattice = {(x + 168 * i, y + 168 * j) for x, y in ANCHORS for i in range(-2, 3) for j in range(-2, 3)}
for dx in range(4): print('  shift x', dx, [sum((x + 42 * dx, y + 42 * dy) in lattice for x, y in ANCHORS) for dy in range(4)], '(y shift 0-3)')
print('V9 A01'); a01 = one(V9, 'V9_A01'); scr = base_screw().translate((0, 0, 6.5))
print('  carrier / frame', hit(a01, scr), '| bite of a #4 x 1/2 in screw into the board', round(12.7 - 6.5 - 2.5, 1), 'mm, 3/4 in', round(19.05 - 9, 2), 'mm, without carrier 1/2 in', round(12.7 - 2.5, 1), 'mm')
