"""Small test: one corner of the tile pocket and one end of the bridge with two logs. Print before the full parts."""
from generate_canyon_tile import *
from generate_x1 import load
HERE = Path(__file__).resolve().parent; S = HERE.parent / 'STLs'; ends, logs, ln = B.parts(); J, K = B.flat(); f = lambda m: m.trim_by_plane((0, 1, 0), 12)
A = B.assemble(ends, logs, ln, (J, K)); n = B.LINKS; use = [1, n, n - 1] + [2 + n - 1 + 2 * k + 1 for k in (n - 1, n - 2)]      # end plate, last two logs, the links on the +y side
m = M.batch_boolean([f(A[i]) for i in use], ADD); m -= M.cube((40, 40, 60)).translate((J[-1][0] + 7.5, 40, 18)); m = m.translate((-J[-1][0], 0, 0)); D = [q for q in m.decompose() if q.volume() > 20]; m = M.batch_boolean(D, ADD); print('bodies', len(D), [round(q.volume()) for q in D], 'g', round(m.volume() * 1.24e-3)); save(m, str(S / 'Click_Test_Bridge_End_v2.stl'))
t = load(S / (NAME + '_v2.stl')) ^ M.cube((26, 60, 14.01)).translate((58.5, 8, 38)); t = max(t.decompose(), key=lambda q: q.volume()); print('pocket g', round(t.volume() * 1.24e-3), t.bounding_box()); save(t, str(S / 'Click_Test_Pocket_v2.stl'))
