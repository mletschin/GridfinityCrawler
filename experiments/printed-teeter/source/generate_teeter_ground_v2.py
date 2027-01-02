"""Teeter_Ground_4x4_WE10_v2: the same teeter ground tile (trough, feet and deck clearance unchanged), but the two outer sides are
natural boulders instead of rocks sliced flat at the tile edge. mm, +Z up. Run: python generate_teeter_ground_v2.py [voxel] [out folder]"""
import sys
from pathlib import Path
E_ = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(E_ / 'climb/source'), str(Path(__file__).resolve().parent)]
from generate_climb import relief
import generate_teeter as G
from generate_teeter import *
@njit(cache=False, parallel=True)
def carve(F, z0, h, x0, w, D):
    for i in prange(F.shape[0]):
        for j in range(F.shape[1]):
            y = x0 + j * h; e = w - abs(y); s = int(y > 0)
            for n in range(F.shape[2]):
                z = z0 + n * h
                if z > 10.3: F[i, j, n] = smax(F[i, j, n], (z - 10.15 - 2.6 * max(e - 1.5 - .9 * D[s, i, n] * min(1., (z - 10.3) / 4), 0)) * .359, .8)
plain = T.keep_edge
def edge(F, z0, h, x0, w):
    plain(F, z0, h, x0, w); carve(F, z0, h, x0, w, np.stack([relief(x0 + h * np.arange(F.shape[0]), z0 + h * np.arange(F.shape[2]), k) for k in (41, 47)]))
T.keep_edge = edge
if __name__ == '__main__':
    h = float(sys.argv[1]) if len(sys.argv) > 1 else .35; d = Path(sys.argv[2]) if len(sys.argv) > 2 else OUTDIR; g = ground(h); D = deck()
    b = g.bounding_box(); save(g, str(d / 'Teeter_Ground_4x4_WE10_v2.stl')); print([round(b[q + 3] - b[q], 1) for q in range(3)], 'cm3', round(g.volume() / 1000), 'bodies', len(g.decompose()))
    print('deck overlap by tilt', {round(q, 1): round((tilt(D, q) ^ g).volume(), 2) for q in np.linspace(-WEST, EAST, 9)}, 'slid 1 mm', round((tilt(D, 0).translate((1, 0, 0)) ^ g).volume()), round((tilt(D, 0).translate((0, 1, 0)) ^ g).volume()))
