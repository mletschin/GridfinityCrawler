"""Stack printability, assembled size, bracket cutouts, and real tiles seated on the assembled grid."""
import trimesh; from generate_cart_bases import *
bad = 0
def ok(t, c, *a):
    global bad; bad += not c; print('PASS' if c else 'FAIL', t, *a)
for n, (f, k, nx) in SETS.items():
    L = f(); q = [b for l in L for b in l]
    ok(n + ': pieces never touch', max((q[i] ^ q[j]).volume() for i in range(len(q)) for j in range(i)) < 1e-3)
    for i, l in enumerate(L[1:], 1):
        z = i * (TOP + GAP); up, dn = union(l), union(L[i - 1]); foot = up.slice(z + .02); crest = dn.slice(z - GAP - .02)
        ok(f'{n}: level {i + 1} rests on level {i}', (foot - crest.offset(.06)).area() < 1, 'contact cm2', round(foot.area() / 100, 1))
        worst = max((up.slice(z + .1 + .2 * j) - up.slice(z - .1 + .2 * j).offset(.23)).area() for j in range(1, 20)); ok(f'{n}: level {i + 1} no overhang past 45 degrees', worst < 1, round(worst, 2), 'mm2')
    ok(n + ': every piece is one solid', all(len(b.decompose()) == 1 for b in q))
# assembled, x from the left edge, y from the front
down = lambda l, k: l[0].translate((0, 0, -k * (TOP + GAP))); turn = lambda m, w: m.rotate((0, 0, 180)).translate((w, STRIP * 2 + 9 * P, 0))
E, D = ends(), middle(); A = dict(L_front=down(E[0], 0).translate((4, 0, 0)), R_front=down(E[1], 1).translate((466, 0, 0)), R_back=turn(down(E[2], 2), 676), L_back=turn(down(E[3], 3), 214), M_front=down(D[0], 0).translate((214, 0, 0)), M_back=turn(down(D[1], 1), 466))
N = list(A); ok('assembled pieces do not overlap', max((A[a] ^ A[b]).volume() for i, a in enumerate(N) for b in N[:i]) < .01); g = union(A.values()); b = g.bounding_box()
ok('assembled size', abs(b[3] - b[0] - 680) < .3 and abs(b[4] - b[1] - 406) < .1, [round(v, 2) for v in b])
for x in (133, 466): w = g ^ M.cube((80.8, 54, 9)).translate((x + .2, 352.2, -1)); ok(f'cutout open at x {x} to {x + 81}, back 54 mm', w.volume() < 1, round(w.volume(), 2))
def tile(f): t = trimesh.load(R / f); t.merge_vertices(); m = m3.Manifold(m3.Mesh(t.vertices.astype('f4'), t.faces.astype('u4'))); b = m.bounding_box(); return m.translate((-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, -b[2]))
T = [tile('experiments/x1-window-tile/STLs/X3_B2_Rock_Junction_4x4_NESW10.stl'), tile('v8/V7_B3_Deep_Rut_Junction_EWN10.stl')]
for r in range(2):
    ok(f'8 tile spots, front row {r + 1}: tiles seat without touching', max((T[(i + r) % 2].translate((4 + 168 * i + 84, STRIP + 168 * r + 84, .0)) ^ g).volume() for i in range(4)) < .01)
print('failed', bad); g.to_mesh(); save(g, '/tmp/w/mws/asm.stl') if Path('/tmp/w/mws').exists() else None
