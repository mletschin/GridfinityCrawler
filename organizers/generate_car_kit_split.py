"""Car_Kit_4x5_SLT2 (RC controller and battery drawer tray) cut into a 4 x 3 and a 4 x 2 piece, so it prints on an A1 Mini (180 mm bed).
Same pocket and feet as the one-piece kit. The cut runs between two rows of feet; the halves butt together on the grid and can be glued.
Run: python generate_car_kit_split.py"""
from generate_organizers_v2 import *
m = car_kit(); cut = -P / 2; g = .075
parts = {'Car_Kit_4x5_SLT2_A1Mini_Top_4x3': m.trim_by_plane((0, 1, 0), cut + g), 'Car_Kit_4x5_SLT2_A1Mini_Bottom_4x2': m.trim_by_plane((0, -1, 0), -cut + g)}
for n, q in parts.items():
    b = q.bounding_box(); d = q.decompose(); print(n, [round(b[k + 3] - b[k], 2) for k in range(3)], 'bodies', len(d), 'grid clash', round((q ^ base(4, 5)).volume(), 3)); assert len(d) == 1
    save(q, str(HERE / (n + '.stl')))
print('joint face cm2', round(m.trim_by_plane((0, 1, 0), cut).volume() and (m.trim_by_plane((0, 1, 0), cut) - m.trim_by_plane((0, 1, 0), cut + .1)).volume() / 10, 1), 'lost', round(m.volume() - sum(q.volume() for q in parts.values())))
