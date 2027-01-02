"""Checks on the exported canyon tile and log bridge. Run: python check_canyon.py [tile|bridge|layers]"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parents[1] / 'x1-window-tile/source'), str(HERE)]
from generate_x1 import *
import generate_log_bridge as B, struct
HERE = Path(__file__).resolve().parent; S = HERE.parent / 'STLs'; fails = []; what = sys.argv[1:] or ['tile', 'bridge', 'layers']; W = 83.75
def say(ok, *a): print('PASS' if ok else 'FAIL', *a, flush=True); ok or fails.append(a[0])
def tris(p): return np.fromfile(p, np.dtype([('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')]), offset=84)['v']
def watertight(p):
    v, i = np.unique(tris(p).reshape(-1, 3), axis=0, return_inverse=True); f = i.reshape(-1, 3); e = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]).astype(np.int64); a = np.sort(e[:, 0] * len(v) + e[:, 1]); return (np.diff(a) > 0).all() and (a == np.sort(e[:, 1] * len(v) + e[:, 0])).all()
tile = load(S / 'Canyon_4x4_WE52_v2.stl'); hit = lambda a, b: round((a ^ b).volume(), 2)
def layers(m, name, z0):
    prev, new, worst, wz = None, [], 0, 0
    for z in np.arange(z0, m.bounding_box()[5], .2):
        s = m.slice(z)
        if prev is not None:
            x = s - prev.offset(.45, m3.JoinType.Round); new += [round(float(z), 1) for q in s.decompose() if q.area() > .02 and (q ^ prev).area() < 1e-6]
            if x.area() > worst: worst, wz = x.area(), z
        prev = s
    print('    ', name, 'layers starting in mid air', new, '; most area stepping out over 0.45 mm in one layer', round(worst, 1), 'mm2 at z', round(float(wz), 1)); return new, worst
if 'tile' in what:
    b = tile.bounding_box(); say(watertight(S / 'Canyon_4x4_WE52_v2.stl') and len(tile.decompose()) == 1, 'tile is one watertight solid', [round(b[k + 3] - b[k], 1) for k in range(3)])
    say(max(abs(b[k]) for k in (0, 1, 3, 4)) <= W + 1e-3 and abs(b[2]) < 1e-3, 'outline inside 167.5 mm, sits flat'); say(hit(tile, base_screw()) < .05, 'seats in the 4x4 base')
    c = (-W, -W, 0); v5 = load(ROOT / 'tested/V5_Easy_Right_Three_Way_4x4.stl', c); b4 = load(ROOT / 'v8/V7_B4_Staggered_Descent_N52_W10.stl', c).rotate((0, 0, 90)); say(hit(tile, v5.translate((-168, 0, 0))) == 0 and hit(tile, b4.translate((168, 0, 0))) == 0, 'no overlap with V5 on the west or V7_B4 on the east')
    for n, m, x in (('west rim', tile, -W + .6), ('east rim', tile, W - .6), ('V5 east edge', v5, W - .6), ('B4 edge', b4, -W + .6)):
        z = [round(m.trim_by_plane((0, 0, 1), 20).__xor__(M.cube((.05, .05, 200), True).translate((x, y, 0))).bounding_box()[5], 2) for y in (-40, -20, 0, 20, 40)]; say(max(abs(q - 52) for q in z) < .5, n, 'height across the lane', z)
if 'bridge' in what:
    p = B.parts(); A = B.assemble(*p, B.flat()); H = [q.translate((0, 0, 44)) for q in B.assemble(*p, B.hung())]; say(watertight(S / 'Log_Bridge_One_Piece_v2.stl') and len(load(S / 'Log_Bridge_One_Piece_v2.stl').decompose()) == 28, '28 separate moving bodies, watertight')
    say(min(A[i].min_gap(A[j], 2.) for i in range(28) for j in range(i)) > .3, 'every joint has at least 0.3 mm of air as printed')
    say(max(hit(H[i], H[j]) for i in range(28) for j in range(i)) < .05, 'nothing jams when it hangs'); o = [hit(q, tile) for q in H]; say(max(o) < .3, 'hung bridge clear of the rock', max(o))
    for g in (-1.4, 1.4): sw = [q.translate((0, 0, 0)).rotate((g * 0, 0, 0)).translate((0, g * (1 if 1 < i < 10 or i > 9 else 0), 0)) for i, q in enumerate(H)]; print('     swayed', g, 'mm sideways, rock overlap', max(hit(q, tile) for q in sw[2:]))
    e = H[1]; print('     end plate against tile while lifting: ', {z: hit(e.translate((0, 0, z)), tile) for z in (0, .5, 1, 2, 3, 5, 8, 12)}, 'mm3 (bump catches, then free)'); print('     pulled 1 mm toward the canyon:', hit(e.translate((-1, 0, 0)), tile), 'mm3 of shoulder contact')
    truck = M.cube((40, 78, 60), True).translate((0, 0, 34)); print('     78 mm wide body between posts', max(hit(q, M.cube((400, 78, 60)).translate((-200, -39, 54))) for q in H[:2]))
if 'layers' in what: say(not layers(tile, 'tile', 8.3)[0], 'tile prints without supports')
if 'bridge' in what: layers(load(S / 'Log_Bridge_One_Piece_v2.stl'), 'bridge', .1)
print('ALL PASSED' if not fails else ('FAILED', fails))
