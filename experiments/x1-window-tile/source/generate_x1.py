"""X1 experiment: swappable centre tile, M3 anchor frame and lift-out tunnel floor. All mm, +Z up.

Run from anywhere: python generate_x1.py   (needs numpy and manifold3d)
Reads two existing files (source/course.py and the V7 tunnel floor STL) and changes neither.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = HERE.parent / 'STLs'
sys.path.insert(0, str(ROOT / 'source'))
import numpy as np
import manifold3d as m3
from manifold3d import Manifold as M
from course import (P, EDGE, STEP, base, cells, foot, fbm, facet, gravel, rockat, rrect, save)
from base_screw import base_screw

ADD = m3.OpType.Add

# --- anchor standard -------------------------------------------------------
NUT_AF, NUT_POCKET = 5.8, 2.6        # M3 hex nut is 5.5 across flats, 2.4 high
M3_BORE, M3_HEAD, M3_SEAT = 3.4, 6.5, 8.0   # M3 x 8 screw, head seat 8 mm above the foot plane
ANCHORS = [(0, 0), (P, 0), (-P, 0), (0, P), (0, -P)]   # wood screws keep (+-42, +-42)
M4_AF, M4_POCKET = 7.4, 3.6

def hexagon(af, h):
    return M.cylinder(h, af / np.sqrt(3), af / np.sqrt(3), 6)   # corners point along X, down a rib

def nut_trap():
    return hexagon(NUT_AF, NUT_POCKET + 1).translate((0, 0, -1)) + M.cylinder(8, M3_BORE / 2, M3_BORE / 2, 48).translate((0, 0, -1))

def screw_well(top=120):
    return M.cylinder(top, M3_BORE / 2, M3_BORE / 2, 48) + M.cylinder(top, M3_HEAD / 2, M3_HEAD / 2, 48).translate((0, 0, M3_SEAT))

def at(m, spots):
    return M.batch_boolean([m.translate((x, y, 0)) for x, y in spots], ADD)

def anchor_frame():
    return base_screw() - at(nut_trap(), ANCHORS)

def anchor_frame_2x2():
    return base(2, 2) - nut_trap()

# --- terrain ---------------------------------------------------------------
WINDOW = 2 * P + .5                  # 84.5 opening for an 83.5 core: 0.5 seam, same as tile to tile

def solid_from_height(nx, ny, height, keep):
    """Closed heightfield body on feet, for the cells where keep(x, y) is true."""
    W, H = nx * P, ny * P
    xs = np.arange(-W / 2 - 1, W / 2 + 1 + STEP, STEP); ys = np.arange(-H / 2 - 1, H / 2 + 1 + STEP, STEP)
    X, Y = np.meshgrid(xs, ys, indexing='ij'); Z = height(X, Y)
    a, b = X.shape; n = a * b; top = np.stack([X, Y, Z], -1).reshape(-1, 3); bot = top.copy(); bot[:, 2] = 4.2
    I = np.arange(n).reshape(a, b)
    quad = lambda A, B, C, E: np.concatenate([np.stack([A, B, C], -1).reshape(-1, 3), np.stack([A, C, E], -1).reshape(-1, 3)])
    T = quad(I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]); F = [T, T[:, ::-1] + n]
    for L in (I[:, 0], I[-1, :], I[::-1, -1], I[0, ::-1]):
        F.append(quad(L[:-1] + n, L[1:] + n, L[1:], L[:-1]))
    block = M(m3.Mesh(np.vstack([top, bot]).astype('f4'), np.concatenate(F).astype('u4')))
    assert block.status() == m3.Error.NoError
    body = block ^ rrect(W - .5, H - .5, 3.75).extrude(200).translate((0, 0, 4.73))
    return body, at(foot(), [c for c in cells(nx, ny) if keep(*c)])

ease = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))

def window_height(X, Y):
    """Four L10 ports around an open 2 x 2 centre. Corners are shoulders, ports stay readable."""
    S = 4 * P; r = np.maximum(abs(X), abs(Y)); Z = gravel(X, Y, 61) * 1.1
    corners = [(-64, -62, 21, 17, 17, .5), (62, -66, 18, 22, 13, 1.1), (66, 60, 17, 23, 19, .2), (-60, 66, 23, 16, 14, 2.4),
               (-69, -30, 11, 9, 6, .7), (31, 69, 9, 12, 7, .2), (70, 27, 11, 8, 5, 1.6), (-28, -70, 9, 11, 5, .9)]
    for i, (x, y, a, b, h, t) in enumerate(corners):
        Z = np.maximum(Z, rockat(X, Y, x, y, a, b, h, t, 300 + i))
    outer = np.minimum(S / 2 - .25 - abs(X), S / 2 - .25 - abs(Y))
    Z = EDGE + np.maximum(Z, -1.6) * ease(outer / 8)
    inner = np.maximum(r - WINDOW / 2, 0)              # stay below the overhanging lip of the core
    return np.minimum(Z, EDGE + .4 + .8 * inner)

def window_tile():
    body, feet = solid_from_height(4, 4, window_height, lambda x, y: max(abs(x), abs(y)) > P)
    return body - rrect(WINDOW, WINDOW, .5).extrude(200) + feet     # near-square corners: the existing fillers have square bodies

def lip_space(w):
    """Where core rock may go: inside its own footprint, or outside it above a 45 degree plane."""
    r = 3.75
    return rrect(w, w, r).extrude(6.2).translate((0, 0, 4.8)) + M.batch_hull([
        rrect(w, w, r).extrude(.01).translate((0, 0, 10.99)), rrect(w + 40, w + 40, r + 20).extrude(.01).translate((0, 0, 31))])

def slab(x, y, w, d, z, h, turn, tilt, seed):
    """One angular shale slab: a hull of two jittered rings, tilted along its bedding."""
    r = np.random.default_rng(seed); n = 9; a = np.sort(r.uniform(0, 2 * np.pi, n) * .35 + np.linspace(0, 2 * np.pi, n, False)); k = r.uniform(.86, 1.08, n)
    c, s = np.cos(a), np.sin(a); f = (abs(c) ** 3.2 + abs(s) ** 3.2) ** (-1 / 3.2) * k
    ring = lambda q, zz: np.stack([w / 2 * c * f * q, d / 2 * s * f * q, np.full(n, zz)], 1)
    m = M.hull_points(np.vstack([ring(1.0, -8), ring(1.0, h * .7), ring(.88, h)]))
    return m.rotate((tilt, tilt * .4, turn)).translate((x, y, z))

def core(slabs, seed, relief=1.0):
    def height(X, Y):
        e = np.minimum(P - .25 - abs(X), P - .25 - abs(Y)); return EDGE + np.maximum(gravel(X, Y, seed) * relief, -1.6) * ease(e / 6)
    body, feet = solid_from_height(2, 2, height, lambda x, y: True)
    rocks = M.batch_boolean([slab(*s, seed * 10 + i) for i, s in enumerate(slabs)], ADD) ^ lip_space(2 * P - .5)
    m = body + rocks + feet
    m = m - screw_well()
    return m

#        x    y    w   d   z   h  turn tilt
LEDGES = [(-6, 10, 88, 46, 9, 8, 6, 3), (-24, 22, 44, 34, 15, 8, 14, 3), (30, 24, 26, 30, 9, 13, -12, -5), (30, -24, 26, 22, 9, 5, 35, 4), (-31, -27, 20, 18, 9, 4, 20, -4)]
BOULDERS = [(-25, -22, 42, 40, 9, 13, 20, 7), (26, 20, 44, 42, 9, 17, -25, -8), (-24, 27, 34, 32, 9, 10, 50, 9), (28, -27, 34, 30, 9, 8, 10, -6), (24, 18, 24, 22, 23, 6, 35, -9)]

# --- lift-out tunnel floor -------------------------------------------------
def load(path, offset=(0, 0, 0)):
    D = np.dtype([('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')])
    t = np.fromfile(path, D, offset=84)['v']; v, i = np.unique(t.reshape(-1, 3), axis=0, return_inverse=True)
    m = M(m3.Mesh(v, i.reshape(-1, 3).astype('u4'))); assert m.status() == m3.Error.NoError, path
    return m.translate(offset)

def tunnel_floor():
    """V7 A2 floor, terrain untouched, plus M4 nut pockets under the four post holes and M3 anchor wells."""
    a = 151.5 - 83.75; b = 16 - 83.75
    f = load(ROOT / 'v7/stl/V7_A2_Tunnel_Floor_SE10.stl', (-83.75, -83.75, 0))
    return f - at(hexagon(M4_AF, M4_POCKET + 1).translate((0, 0, -1)), [(x, y) for x in (a, b) for y in (a, b)]) - at(screw_well(), ANCHORS)

PARTS = {
    'X1_Base_4x4_Anchor_M3': anchor_frame,
    'X1_Base_2x2_Anchor_Coupon': anchor_frame_2x2,
    'X1_Window_Tile_4x4_NESW10': window_tile,
    'X1_Core_2x2_Ledges': lambda: core(LEDGES, 71),
    'X1_Core_2x2_Boulders': lambda: core(BOULDERS, 83),
    'X1_A2_Tunnel_Floor_Lift_Out': tunnel_floor,
}

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for name, build in PARTS.items():
        m = build(); big = [q for q in m.decompose() if q.volume() > 1]
        assert m.status() == m3.Error.NoError and len(big) == 1, (name, m.status(), [q.volume() for q in m.decompose()])
        save(big[0], str(OUT / (name + '.stl'))); b = big[0].bounding_box()
        print(name, 'size', [round(b[k + 3] - b[k], 1) for k in range(3)], 'cm3', round(big[0].volume() / 1000, 1))
