"""Spiral_4x4_NESW10: curved rock ridges winding up to a bowl at the top. Terrain tile for a small RC crawler, mm, +Z up.
The large shape is the cloud-top relief in NASA's "Hurricane Katrina" 3D model (https://science.nasa.gov/3d-resources/hurricane-katrina/, made from NOAA GOES-12 images),
with its bands sharpened and made taller (storm_height.npz); the bowl, edges, stones and rock texture are ours. NASA does not endorse this part.
Run: python generate_spiral.py [voxel] [out folder]"""
import sys
from pathlib import Path
E_ = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(E_ / 'log-pile/source'), str(E_ / 'climb/source')]
import generate_climb as C
from generate_climb import *
from scipy.ndimage import map_coordinates
MAP = np.load(Path(__file__).with_name('storm_height.npz'))['h'] / 255.
EYE, RISE, BOWL = (-5.7, 7.7), 19., 26.                                              # bowl centre, height gain above the 10 mm trail, bowl radius
def height(X, Y):
    n = len(MAP); q = map_coordinates(MAP, [(X + 83.75) / 167.5 * n - .5, (Y + 83.75) / 167.5 * n - .5], order=1, mode='nearest'); d = np.hypot(X - EYE[0], Y - EYE[1])
    h = RISE * q + (1.5 * wob(X, Y, .5, 61) + 1.3 * np.abs(wob(X, Y, 1.0, 62)) + .9 * wob(X, Y, 1.9, 63)) * sm(.12, .4, q); ring = np.exp(-((d - BOWL) / 9) ** 2); h = np.maximum(h, 17 * ring) * (.22 + .78 * sm(7, BOWL - 2, d))
    return 10 + np.maximum(h * sm(0, 17, rim(X, Y)), 0)
def rocks():
    return [R_(-62, 66, 24, 15, 12, 13, 20, 9, 31), R_(70, 62, 22, 12, 13, 11, 0, 9, 32), R_(-71, -34, 22, 10, 14, 12, 10, 8, 33), R_(36, -72, 23, 15, 10, 12, -15, 9, 34), R_(72, -30, 21, 9, 12, 11, 5, -8, 35), R_(-30, -72, 20, 11, 9, 11, 30, 9, 36)]
@njit(cache=False, parallel=True)
def carve(F, z0, h, x0, w):
    for i in prange(F.shape[0]):
        for j in range(F.shape[1]):
            e = min(w - abs(x0 + i * h), w - abs(x0 + j * h))
            for n in range(F.shape[2]):
                z = z0 + n * h
                if z > 10.3: F[i, j, n] = smax(F[i, j, n], (z - 10.15 - 1.5 * max(e - 1., 0)) * .55, 1.2)
def build(h):
    o = rrect(2 * W, 2 * W, 3.75); t = T.terrain(h) ^ o.extrude(60).translate((0, 0, Z0 + .3)); t = M.batch_boolean([q for q in t.decompose() if q.volume() > 50], ADD)
    return max((t + o.extrude(SLAB_TOP - 4.73).translate((0, 0, 4.73)) + at(foot(), T.cells(4, 4))).decompose(), key=lambda q: q.volume())
if __name__ == '__main__':
    h = float(sys.argv[1]) if len(sys.argv) > 1 else .35; d = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent / 'STLs'
    RT.step_rocks = rocks; RT.edge_steps = lambda F, z0, h_, x0, w: carve(F, z0, h_, x0, w); RT.HEIGHT['steps'] = height; T.build = build; m = RT.make('steps', h); b = m.bounding_box(); save(m, str(d / 'Spiral_4x4_NESW10.stl')); print([round(b[k + 3] - b[k], 1) for k in range(3)], 'cm3', round(m.volume() / 1000, 1), 'bodies', len([c for c in m.decompose() if c.volume() > 1]))
