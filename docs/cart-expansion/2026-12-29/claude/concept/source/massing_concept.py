"""PROPOSED CONCEPT ONLY: a massing model of the side-cabinet mountain, cliffside log trail and tray connection.
Placeholder sizes, not cart measurements. Not printable, not a release. Change the block below when real numbers arrive.
Run:  python massing_concept.py numbers      (route sums, no extra packages)
      python massing_concept.py hero|plan|rear SAMPLES WIDTH OUT.png     (needs bpy, manifold3d, trimesh)"""
import sys, math
import numpy as np
from pathlib import Path
# ---- PLACEHOLDERS, all mm. x runs left to right with the cabinet at x < 0, front of cart is -y, z = 0 is the cabinet grid plane
SIDE_NX, SIDE_NY = 10, 6      # cabinet top, cells
GAP = 60                      # grid edge to grid edge, across both tray lips
DROP = 30                     # main grid plane above the cabinet grid plane
# ---- interface numbers already in DESIGN_RULES
P, L, MID, H = 42, 10, 52, 109
LANE_Y, LANE_W = 84, 100      # lanes on the centre lines of two rows of 4x4 tiles
W, D = SIDE_NX * P, SIDE_NY * P
CLIFF_X0, CLIFF_Z0, CLIFF_Z1 = -290, 45, H + DROP
LOG_D, PITCH = 12, 14.5
WHEELBASE = 99
sys.dont_write_bytecode = True

def numbers():
    a = math.degrees(math.atan2(CLIFF_Z1 - CLIFF_Z0, -CLIFF_X0))
    print(f'cliff trail: {CLIFF_Z0} to {CLIFF_Z1} mm over {-CLIFF_X0} mm = {a:.1f} deg')
    print(f'low crossing: {L + DROP} to {L} mm over {GAP + 84} mm = {math.degrees(math.atan2(DROP, GAP + 84)):.1f} deg')
    print(f'high bridge: level at {H + DROP} mm, open span {GAP} mm between grids')
    for s in (25, 30, 35):
        r = WHEELBASE / math.tan(math.radians(s)); print(f'steering {s} deg: centre-line radius {r:.0f} mm, U-turn without reversing needs {2 * r + LANE_W:.0f} mm of depth')
    for tyre in (33, 36):
        for miss in (0, 1, 2):
            c = PITCH * (miss + 1); R = tyre / 2 + LOG_D / 2        # wheel resting on two round logs
            print(f'{tyre} mm tyre, {miss} logs missing in a row: gap {c - LOG_D:.1f} mm, wheel drops', 'THROUGH' if c - LOG_D >= tyre else f'{R - math.sqrt(R * R - c * c / 4):.1f} mm')
if sys.argv[1] == 'numbers': numbers(); sys.exit()

import trimesh, manifold3d as m3, bpy, tempfile
from mathutils import Vector
M = m3.Manifold; ROOT = Path(__file__).resolve().parents[6]; sys.path.insert(0, str(ROOT / 'source')); import course as co
view, samples, width, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
T = Path(tempfile.mkdtemp()); parts = []
def put(m, colour):
    f = T / f'{len(parts)}.stl'; co_min = m.bounding_box()[2] if isinstance(m, M) else None
    if isinstance(m, M):
        g = m.to_mesh(); m = trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts))
    m.export(f); parts.append((f, colour))
def box(x0, x1, y0, y1, z0, z1): return M.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))
def rod(a, b, r, n=20):
    a, b = np.array(a, float), np.array(b, float); return M.batch_hull([M.sphere(r, n).translate(tuple(a)), M.sphere(r, n).translate(tuple(b))])
def smooth(t): t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)
def cliff_z(x): return CLIFF_Z0 + (CLIFF_Z1 - CLIFF_Z0) * np.clip((x - CLIFF_X0) / -CLIFF_X0, 0, 1)

# ---- mountain: one height field, then the lower lane is cut through it
def rock(X, Y, seed):
    X, Y = X - X.mean(), Y - Y.mean()          # the helper lays its stones around zero
    f, o = co.facet(X, Y, 44, seed, .55); f2, o2 = co.facet(X, Y, 17, seed + 5, .4); return f + 9 * o + .8 * f2 + 3 * o2 + 10 * co.fbm(X, Y, 60, seed + 3) + 3 * co.fbm(X, Y, 9, seed + 8)
def field(x0, x1, y0, y1, fn, s=1.6):
    xs, ys = np.arange(x0, x1 + s, s), np.arange(y0, y1 + s, s); X, Y = np.meshgrid(xs, ys, indexing='ij'); Z = np.maximum(fn(X, Y), 1.); a, b = X.shape; n = a * b
    V = np.vstack([np.stack([X, Y, Z], -1).reshape(-1, 3), np.stack([X, Y, 0 * Z - 4], -1).reshape(-1, 3)]); I = np.arange(n).reshape(a, b)
    q = lambda A, B, C, E: np.concatenate([np.stack([A, B, C], -1).reshape(-1, 3), np.stack([A, C, E], -1).reshape(-1, 3)])
    top = q(I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]); F = [top, top[:, ::-1] + n]
    for k in (I[:, 0], I[-1, :], I[::-1, -1], I[0, ::-1]): F.append(q(k[:-1] + n, k[1:] + n, k[1:], k[:-1]))
    m = M(m3.Mesh(V.astype('f4'), np.concatenate(F).astype('u4'))); assert m.status() == m3.Error.NoError; return m
def mountain(X, Y):
    n = rock(X, Y, 61); ground = 10 + .30 * n
    hump = lambda cx, cy, rx, ry, h: h * (1 - np.clip(np.hypot((X - cx) / rx, (Y - cy) / ry), 0, 1) ** 2.3)
    z = np.maximum(hump(-120, 38, 170, 105, 205), hump(-235, 45, 95, 95, 135)); wall = smooth((Y + 40) / 16)      # near-vertical face behind the log trail
    z = ground + z * wall + n * np.clip(z / 60, 0, 1) * wall * .9
    basin = smooth((X + 300) / 26); lane = 8 + 40 * smooth((-(Y) - 10) / 90) + .22 * n                              # turning basin climbs from the low lane to the trail start
    z = z * basin + lane * (1 - basin); rim = smooth((-X - W + 30) / 16) * 34 + smooth((Y - 105) / 14) * 26 * (1 - basin); return z + rim * (1 + .5 * co.fbm(X, Y, 40, 77))
m = field(-W + 1, -1, -D / 2 + 1, D / 2 - 1, mountain)
arch = M.batch_hull([box(-330, 20, LANE_Y - 55, D / 2 + 30, L, L + 74), box(-330, 20, LANE_Y - 36, D / 2 + 30, L, L + 100)])
piers = [M.batch_hull([M.cylinder(1, 21, 21, 7).translate((x, D / 2 - 8, 4)), M.cylinder(1, 14, 14, 7).translate((x + 5, D / 2 - 10, 112))]) for x in (-60, -190)]   # two rock legs, open between them so a stuck truck can be reached
clip = box(-W, 0, -D / 2, D / 2, -10, 400); m = m - arch
for q in piers: m = m + (q ^ box(-W, 0, D / 2 - 26, D / 2, 0, 200))
put(m, 'rock'); put(field(-300, 0, LANE_Y - 52, D / 2 - 2, lambda X, Y: L + .5 + 5 * co.fbm(X, Y, 12, 4) + .12 * rock(X, Y, 9)), 'ground')

# ---- cliff log trail: two notched beams on rock pillars, loose logs
for y in (-LANE_Y - 30, -LANE_Y + 30):
    put(rod((CLIFF_X0 - 6, y, CLIFF_Z0 - 17), (0, y, CLIFF_Z1 - 17), 6), 'beam')
rng = np.random.default_rng(5); x = CLIFF_X0 + 4; i = 0
while x < -2:
    if i not in (7, 13):                       # two logs lifted out, never two in a row
        z = cliff_z(x) - LOG_D / 2; e = rng.uniform(-3, 3); put(rod((x, -LANE_Y - 54 + e, z), (x, -LANE_Y + 50 + e, z + rng.uniform(-.4, .4)), LOG_D / 2), 'log' if i % 3 else 'log2')
    x += PITCH; i += 1
for px in (-222, -128, -30):
    top = float(cliff_z(px)) - 24; r = np.random.default_rng(int(-px)); pts = [M.cylinder(3, 27 - 9 * t, 25 - 9 * t, 9).rotate((0, 0, r.uniform(0, 40))).translate((px + r.uniform(-3, 3), -LANE_Y - 4 + r.uniform(-3, 3), 4 + (top - 7) * t)) for t in (0, .35, .7, 1)]
    for a, b in zip(pts, pts[1:]): put(M.batch_hull([a, b]), 'rock')

# ---- high crossing: hung log bridge, fixed at the main course end, sliding at the mountain end
z0 = H + DROP; X0, X1 = -4, GAP + 14
for k in range(int((X1 - X0) / PITCH) + 1): xx = X0 + 6 + k * PITCH; sag = -4 * math.sin(math.pi * (xx - X0) / (X1 - X0)); put(rod((xx, -LANE_Y - 50, z0 - 6 + sag), (xx, -LANE_Y + 50, z0 - 6 + sag), 5.6), 'log')
for y in (-LANE_Y - 56, -LANE_Y + 56):
    for xx in (X0 - 4, X1 + 2): put(rod((xx, y, z0 - 20), (xx, y, z0 + 44), 4.2), 'beam')
    c = [(X0 - 4 + (X1 - X0 + 6) * t, y, z0 + 40 - 22 * math.sin(math.pi * t)) for t in np.linspace(0, 1, 9)]
    for a, b in zip(c, c[1:]): put(rod(a, b, 1.3, 10), 'rope')
    for a in c[1:-1]: put(rod(a, (a[0], y, z0 - 8), .8, 8), 'rope')
# ---- low crossing: ramp in the rear row
g = m3.CrossSection([[(-84, L - 6), (GAP + 1, L + DROP - 6), (GAP + 1, L + DROP), (-84, L)]]).extrude(100).rotate((90, 0, 0)).translate((0, LANE_Y + 50, .8)); put(g, 'ground')
# ---- trays, catch net, grids
def tray(x0, x1, y0, y1, z, lip): return box(x0 - 3, x1 + 3, y0 - 3, y1 + 3, z - 60, z + lip) - box(x0 - 1, x1 + 1, y0 - 1, y1 + 1, z - 6, z + 200)
put(tray(-W - 6, 4, -D / 2 - 6, D / 2 + 6, -4.65, 26), 'metal'); MX1 = GAP + 168 * 2 + 4
main = tray(GAP - 8, MX1, -D / 2 - 48, D / 2 + 48, DROP - 4.65, 28) - box(GAP - 20, GAP + 1, -LANE_Y - 56, -LANE_Y + 56, DROP + 4, 300) - box(GAP - 20, GAP + 1, LANE_Y - 56, LANE_Y + 56, DROP + 4, 300); put(main, 'metal')
net = box(-300, 0, -D / 2 - 92, -D / 2 - 9, 6, 9); net = net - M.batch_boolean([box(-296 + 12.2 * i, -287 + 12.2 * i, -D / 2 - 88 + 12.2 * j, -D / 2 - 79 + 12.2 * j, 0, 20) for i in range(24) for j in range(6)], m3.OpType.Add); put(net, 'net'); put(box(-300, 0, -D / 2 - 95, -D / 2 - 91, 6, 30), 'net')
# ---- existing tiles standing in for the first two columns of the main course
def tile(path, x, y, rot=0, mirror=False, colour='tile'):
    t = trimesh.load(ROOT / path); t.apply_translation(-np.array([*t.bounds.mean(0)[:2], t.bounds[0][2]]))
    if mirror: t.apply_transform(np.diag([1, -1, 1, 1.])); t.fix_normals()
    t.apply_transform(trimesh.transformations.rotation_matrix(math.radians(rot), [0, 0, 1])); t.apply_translation((x, y, DROP)); put(t, colour)
cx = GAP + 84
tile('v8/V8_A4_Ledge_Descent_W109_S52.stl', cx, -LANE_Y, 0, True); tile('v7/stl/V7_B1_OffCamber_Climb_E10_N52.stl', cx, LANE_Y, 180)
tile('experiments/x1-window-tile/STLs/X3_B2_Rock_Junction_4x4_NESW10.stl', cx + 168, -LANE_Y); tile('v7/stl/V7_B3_Deep_Rut_Junction_EWN10.stl', cx + 168, LANE_Y)
# ---- plain toy-like truck for scale: 152 x 70 mm
def truck(x, y, z, pitch=0, yaw=0):
    b = [(M.batch_hull([box(-62, 62, -28, 28, 24, 34), box(-58, 58, -27, 27, 34, 47)]), 'paint'), (M.batch_hull([box(-60, 14, -27, 27, 46, 48), box(-56, 4, -23, 23, 48, 69)]), 'glass'), (M.batch_hull([box(-57, 5, -24, 24, 67, 69), box(-55, 3, -22, 22, 69, 72)]), 'paint')]
    b += [(M.cylinder(13, 17, 17, 40, True).rotate((90, 0, 0)).translate((a, s * 28, 17)), 'tyre') for a in (-WHEELBASE / 2, WHEELBASE / 2) for s in (-1, 1)]
    for g, c in b: put(g.rotate((0, -pitch, 0)).rotate((0, 0, yaw)).translate((x, y, z)), c)
truck(-120, -LANE_Y, float(cliff_z(-120)) - 1, math.degrees(math.atan2(CLIFF_Z1 - CLIFF_Z0, -CLIFF_X0)))

# ---- picture
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
COL = dict(rock=(.27, .255, .23), ground=(.15, .13, .09), tile=(.30, .29, .27), log=(.23, .115, .05), log2=(.30, .16, .07), beam=(.13, .065, .03), rope=(.42, .33, .2), metal=(.012, .012, .014), net=(.55, .20, .03), paint=(.55, .13, .02), glass=(.02, .025, .03), tyre=(.015, .015, .015)); mats = {}
for k, c in COL.items():
    q = bpy.data.materials.new(k); q.use_nodes = True; b = q.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = .3 if k in ('metal', 'glass', 'paint') else .8; mats[k] = q
for f, c in parts:
    bpy.ops.wm.stl_import(filepath=str(f)); o = bpy.context.object; o.data.materials.clear(); o.data.materials.append(mats[c]); bpy.ops.object.shade_smooth_by_angle(angle=.52)
bpy.ops.mesh.primitive_plane_add(size=9000, location=(0, 0, -70)); q = bpy.data.materials.new('f'); q.use_nodes = True; q.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.55, .57, .6, 1); bpy.context.object.data.materials.append(q)
def area(l, s, e, t=(0, 0, 40)):
    bpy.ops.object.light_add(type='AREA', location=l); o = bpy.context.object; o.data.size = s; o.data.energy = e; o.rotation_euler = (Vector(t) - o.location).to_track_quat('-Z', 'Y').to_euler()
k = -1 if view == 'rear' else 1; area((-800, -500 * k, 900), 260, 3.0e7); area((700, -900 * k, 700), 700, 7e6)
C = bpy.context.scene; C.world = C.world or bpy.data.worlds.new('w'); C.world.use_nodes = True; g = C.world.node_tree.nodes['Background']; g.inputs[0].default_value = (.82, .88, 1, 1); g.inputs[1].default_value = .4
loc, aim, lens, ratio = {'hero': ((-420, -900, 520), (-20, -10, 55), 40, .56), 'plan': ((-10, 0, 3000), (-10, 0, 0), 50, .52), 'rear': ((330, 900, 470), (-70, 20, 45), 42, .56)}[view]
bpy.ops.object.camera_add(location=loc); c = bpy.context.object; c.rotation_euler = (Vector(aim) - c.location).to_track_quat('-Z', 'Y').to_euler() if view != 'plan' else (0, 0, 0); c.data.lens = lens; c.data.clip_end = 9000; C.camera = c
if view == 'plan': c.data.type = 'ORTHO'; c.data.ortho_scale = 960
C.render.engine = 'CYCLES'; C.cycles.samples = samples; C.cycles.use_denoising = True; C.render.resolution_x = width; C.render.resolution_y = int(width * ratio); C.view_settings.view_transform = 'AgX'; C.view_settings.look = 'AgX - Medium High Contrast'
C.render.filepath = str(Path(out).resolve()); bpy.ops.render.render(write_still=True)
