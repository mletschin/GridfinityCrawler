"""Checks on the exported riser parts: mesh, base fit, stacking, heights, screws, printing. Run: python check_risers.py [part name]"""
import sys, numpy as np, trimesh, manifold3d as m3
from pathlib import Path
R = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(R / 'source')); from course import base
S = Path(__file__).resolve().parent.parent / 'STLs'; A = m3.OpType.Add; bad = 0
def L(n, d=S): t = trimesh.load(d / (n + '.stl')); t.merge_vertices(); assert t.is_watertight, n; m = m3.Manifold(m3.Mesh(t.vertices.astype('f4'), t.faces.astype('u4'))); b = m.bounding_box(); return m.translate((-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, -b[2]))
def say(ok, *a): global bad; bad += not ok; print('PASS' if ok else 'FAIL', *a)
LOG = L('Big_Log_1x2', R / 'experiments/log-pile/STLs'); N = ['Riser_1x2_Up_21_v2', 'Riser_1x2_Up_42_v2', 'Boulders_1x2', 'Ledge_Step_1x2_W10_E20', 'Tree_Stump_1x2', 'Crossed_Logs_1x2']
def printing(n):
    m = L(n); b = m.bounding_box(); say(len(m.decompose()) == 1, n, 'one solid, watertight', [round(b[k + 3] - b[k], 1) for k in range(3)]); prev = None; new = []; worst = (0, 0)
    for z in np.arange(4.9, b[5], .2):
        s = m.slice(float(z))
        if prev is not None:
            o = prev.offset(.45, m3.JoinType.Round); a = (s - o).area(); worst = max(worst, (round(a, 1), round(float(z), 1))); new += [round(float(z), 1) for q in s.decompose() if q.area() > .02 and (q ^ prev).area() < 1e-6]
        prev = s
    say(not new, n, 'no layer starts in mid air', new[:5]); say(worst[0] < 6, n, 'largest area more than 0.45 mm past the layer below', worst)
if len(sys.argv) > 1: printing(sys.argv[1]); sys.exit(bad)
P = {n: L(n) for n in N}; B = L('Riser_Base_4x4_M3_Nuts'); hit = lambda p, q: round((p ^ q).volume(), 2)
for n, m in P.items(): say(max(hit(m.translate((21, 0, 0)), B), hit(m.translate((-21, 42, 0)), base(4, 4))) < .1, n, 'seats in the riser base and a plain base'); say(hit(m, LOG.translate((42, 0, 0))) == 0 and max(hit(m, q.translate((42, 0, 0))) for q in P.values()) == 0, n, 'clears its neighbours')
for r, H in (('Riser_1x2_Up_21_v2', 21), ('Riser_1x2_Up_42_v2', 42)):
    for n, m in list(P.items()) + [('Big_Log_1x2', LOG)]: say(hit(P[r], m.translate((0, 0, H))) < .1 and hit(P[r], m.translate((0, 0, H - .3))) > 1, n, 'sits on', r, 'raised by', H)
for r, H in (('Riser_1x2_Up_21_v2', 21), ('Riser_1x2_Up_42_v2', 42)):
    for lab, d in (('west', (-1, 0)), ('east', (1, 0)), ('north', (0, 1)), ('south', (0, -1))):
        v = (P[r] ^ P['Boulders_1x2'].translate((d[0], d[1], H)))  ; tall = v.bounding_box()[5] - H if v.volume() > 0 else 0; say(v.volume() > 8 and tall > 1.5, r, 'socket stops a push', lab, round(v.volume(), 1), 'mm3, wall height used', round(tall, 1))
screw = m3.Manifold.cylinder(10, 1.5, 1.5, 32).translate((0, 0, .4)) + m3.Manifold.cylinder(3, 2.75, 2.75, 32).translate((0, 0, 10.4)) + m3.Manifold.cylinder(70, 3.0, 3.0, 32).translate((0, 0, 13.4)); nut = m3.Manifold.cylinder(2.4, 5.5 / 3 ** .5, 5.5 / 3 ** .5, 6).translate((0, 0, .1))
for r in N[:2]:
    q = P[r].translate((21, 0, 0)); s = screw.translate((0, 42, 0)); under = (m3.Manifold.cylinder(.2, 2.75, 2.75, 32).translate((0, 42, 10.1)) ^ q).volume() / .2
    say(hit(q, s) < .05, r, 'M3 x 10 screw, head and driver clear'); say(under > 1.5, r, 'screw head bears on', round(under, 1), 'mm2 of each riser corner')
say(hit(B, nut.translate((0, 42, 0))) < .05, 'nut fits the base pocket')
edge = lambda m, x: round((m ^ m3.Manifold.cube((.1, 60, 90), True).translate((x, 0, 45))).bounding_box()[5], 1)
print('edge heights west, east:', {n: (edge(P[n], -20.6), edge(P[n], 20.6)) for n in N[2:]}); sys.exit(bad)
