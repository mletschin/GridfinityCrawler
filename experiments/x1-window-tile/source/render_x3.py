"""Renders of the core STLs in one plain matte material: every mark is real geometry, no bump or colour maps.
Run: python render_x3.py VIEW SAMPLES WIDTH OUT.png [STL]    VIEW: perspective, overhead, side, low, compare  (needs bpy)"""
import bpy, sys
from mathutils import Vector
from pathlib import Path
S = Path(__file__).resolve().parent.parent / 'STLs'; view, samples, width, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
X1, X2, X3 = S / 'X1_Core_2x2_Boulders.stl', S / 'X2_Core_2x2_Fractured_Boulders.stl', Path(sys.argv[5]) if len(sys.argv) > 5 else S / 'X3_Core_2x2_Organic_Boulders.stl'
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
def mat(c, r):
    m = bpy.data.materials.new('m'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = r; return m
stone, floor = mat((.20, .19, .175), .7), mat((.60, .62, .65), .9)
def add(p, x=0):
    bpy.ops.wm.stl_import(filepath=str(p)); o = bpy.context.object; o.location.x = x; o.data.materials.clear(); o.data.materials.append(stone); bpy.ops.object.shade_smooth_by_angle(angle=.52); return o   # blends facets under 30 degrees, on all three alike
wide = view == 'compare'
if wide: [add(p, x) for p, x in ((X1, -98), (X2, 0), (X3, 98))]
else: add(X3)
bpy.ops.mesh.primitive_plane_add(size=5000, location=(0, 0, -.02)); bpy.context.object.data.materials.append(floor)
def area(l, s, e, t=(0, 0, 10)):
    bpy.ops.object.light_add(type='AREA', location=l); o = bpy.context.object; o.data.size = s; o.data.energy = e; o.rotation_euler = (Vector(t) - o.location).to_track_quat('-Z', 'Y').to_euler()
k = 2.2 if wide else 1
area((-250 * k, 110 * k, 150 * k), 60 * k, 3.2e6 * k * k); area((260 * k, -200 * k, 220 * k), 220 * k, 7e5 * k * k)
C = bpy.context.scene; C.world = C.world or bpy.data.worlds.new('w'); C.world.use_nodes = True; bg = C.world.node_tree.nodes['Background']; bg.inputs[0].default_value = (.82, .88, 1, 1); bg.inputs[1].default_value = .25
loc, aim, lens, ratio = {'perspective': ((-95, -165, 125), (0, -2, 11), 62, .72), 'overhead': ((0, 0, 300), (0, 0, 0), 100, 1.), 'side': ((0, -330, 34), (0, 0, 13), 118, .42),
                         'low': ((70, -120, 42), (0, 0, 13), 50, .6), 'compare': ((0, -330, 270), (0, -3, 6), 46, .42)}[view]
bpy.ops.object.camera_add(location=loc); c = bpy.context.object; c.rotation_euler = (Vector(aim) - c.location).to_track_quat('-Z', 'Y').to_euler(); c.data.lens = lens; c.data.clip_end = 9000; C.camera = c
if wide: c.data.type = 'ORTHO'; c.data.ortho_scale = 305     # parallel view, so all three are seen at the same scale and angle
C.render.engine = 'CYCLES'; C.cycles.samples = samples; C.cycles.use_denoising = True; C.render.resolution_x = width; C.render.resolution_y = int(width * ratio); C.view_settings.view_transform = 'AgX'; C.view_settings.look = 'AgX - Medium High Contrast'
C.render.filepath = str(Path(out).resolve()); bpy.ops.render.render(write_still=True)
