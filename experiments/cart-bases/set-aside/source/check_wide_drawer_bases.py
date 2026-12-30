"""Stack printability and one drawer assembled from both stacks."""
from generate_wide_drawer_bases import *
bad = 0
def ok(t, c, *a):
    global bad; bad += not c; print('PASS' if c else 'FAIL', t, *a)
S = {s: [l[0] for l in pile(s)] for s in (-1, 1)}
for s, q in S.items():
    ok(f'{s}: pieces never touch, each solid', all((q[i] ^ q[i + 1]).volume() < 1e-3 for i in range(5)) and all(len(b.decompose()) == 1 for b in q))
    for i in range(1, 6):
        z = i * (TOP + GAP); f = q[i].slice(z + .02); c = q[i - 1].slice(z - GAP - .02); w = max((q[i].slice(z + .1 + .2 * j) - q[i].slice(z - .1 + .2 * j).offset(.23)).area() for j in range(1, 20)); ok(f'{s}: level {i + 1} rests on level {i}, no overhang past 45', (f - c.offset(.06)).area() < 1 and w < 1, round(f.area() / 100, 1), 'cm2 contact')
d = lambda s, k: S[s][k].translate((0, 0, -k * (TOP + GAP))); D = 2 * SY + 8 * P; t = lambda m, w: m.rotate((0, 0, 180)).translate((w, D, 0))
A = [d(-1, 0).translate((SX, 0, 0)), d(-1, 4).translate((SX + 210, 0, 0)), d(1, 1).translate((SX + 420, 0, 0)), t(d(1, 0), SX + 210), t(d(1, 5), SX + 420), t(d(-1, 1), SX + 630)]
ok('one drawer: no overlap', max((A[i] ^ A[j]).volume() for i in range(6) for j in range(i)) < .01); g = union(A); b = g.bounding_box(); ok('one drawer: size 651 x 355.6', abs(b[3] - b[0] - 651) < .1 and abs(b[4] - b[1] - 355.6) < .1, [round(v, 2) for v in b])
import trimesh
m = trimesh.load(R / 'organizers/Body_Tray_2x4_SCX30.stl'); m.merge_vertices(); m = m3.Manifold(m3.Mesh(m.vertices.astype('f4'), m.faces.astype('u4'))); c = m.bounding_box(); m = m.translate((-c[0], -c[1], -c[2])); w, h = (round((c[i + 3] - c[i]) / P) for i in (0, 1))
ok(f'a real {w} x {h} tray seats across the seams', all((m.translate((SX + P * i + .25, SY + P * j + .25, 0)) ^ g).volume() < .01 for i in range(0, 16 - w, 2) for j in range(9 - h)))
print('failed', bad)
