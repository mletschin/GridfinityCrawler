"""Checks on the exported summit quarters. Run: python check_summit.py [Front_Left|Front_Right|Back_Left|Back_Right|all]"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parents[1] / 'x1-window-tile/source'), str(HERE.parents[2] / 'source')]
from generate_x1 import *
from course import base
HERE = Path(__file__).resolve().parent                       # generate_x1 has its own HERE
import trimesh
E = HERE.parents[1]; S = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE.parent / 'STLs'; S = S.resolve(); Q = dict(Front_Left=(-63, -63), Front_Right=(63, -63), Back_Left=(-63, 63), Back_Right=(63, 63)); bad = 0
def say(ok, *a): global bad; bad += not ok; print('PASS' if ok else 'FAIL', *a, flush=True)
def raw(k): t = trimesh.load(str(S / f'Summit_6x6_{k}.stl')); return t
hit = lambda a, b: round((a ^ b).volume(), 3)
L = lambda k: load(str(S / f'Summit_6x6_{k}.stl'))
what = sys.argv[1] if len(sys.argv) > 1 else 'all'
if what == 'all':
    P_ = {k: L(k) for k in Q}; B = base(6, 6); C = load(E / 'climb/STLs/Climb_4x4_E52_W109.stl').translate((210, -42, 0)); R_ = E / 'risers/STLs'
    def h(m, x, y): q = m ^ M.cube((.3, .3, 300), True).translate((x, y, 150)); return q.bounding_box()[5]
    for k, m in P_.items(): say(hit(m, B) < .05 and hit(m.translate((0, 0, -.4)), B) > 5, k, 'seats in the base grid'); say(max(abs(v) for v in m.bounding_box()[:2] + m.bounding_box()[3:5]) <= 125.76, k, 'inside the outline')
    say(max(hit(P_[a], P_[b]) for a in P_ for b in P_ if a < b) == 0, 'quarters do not touch'); say(max(hit(m, C) for m in P_.values()) == 0, 'clear of the climb beside it')
    e = [(round(h(P_['Front_Right'] if y < 0 else P_['Back_Right'], 124.8, y), 1), round(h(C, 127, y), 1)) for y in (-90, -70, -50, -30, -10, 10)]; say(max(abs(a - b) for a, b in e) < .8, 'summit and climb heights at the joint', e)
    s = [round(abs(h(P_['Front_Left'], -1, y) - h(P_['Front_Right'], 1, y)), 1) for y in range(-85, -4, 10)] + [round(abs(h(P_['Front_Left'], x, -1) - h(P_['Back_Left'], x, 1)), 1) for x in range(-85, -4, 10)] + [round(abs(h(P_['Back_Right'], x, 1) - h(P_['Front_Right'], x, -1)), 1) for x in range(5, 120, 10)]; say(sorted(s)[-3] < 1.5 and max(s) < 4, 'height change over 2 mm at the seams: median, then the largest, where a stone crosses', sorted(s)[len(s) // 2], sorted(s)[-4:])
    A = P_['Back_Left'] + P_['Back_Right']
    for f in ('Boulders_1x2', 'Tree_Stump_1x2', 'Crossed_Logs_1x2', 'Riser_1x2_Up_21_v2'):
        o = load(R_ / (f + '.stl')).rotate((0, 0, 90)); r = [(hit(o.translate((x, 105, 99.)), A), hit(o.translate((x, 105, 98.6)), A)) for x in (-84, 0, 84)]; say(all(a < .5 < b for a, b in r), f, 'drops into all three spots and rests at 99', r)
else:
    m = L(what); t = raw(what); say(t.is_watertight and len(m.decompose()) == 1, what, 'one watertight solid', t.extents.round(1).tolist()); prev = None; mid = []; worst = (0, 0)
    for z in np.arange(8.3, m.bounding_box()[5], .4):
        s = m.slice(float(z))
        if prev is not None:
            a = (s - prev.offset(.9, m3.JoinType.Round)).area(); worst = max(worst, (round(a, 1), round(float(z), 1))); mid += [(round(float(z), 1), round(q.area(), 1)) for q in s.decompose() if q.area() > .05 and (q ^ prev).area() < 1e-6]
        prev = s
    say(not mid, what, 'nothing starts in mid air', mid[:5]); print('     most area stepping out over 0.9 mm in 0.4 mm of height', worst)
sys.exit(bad)
