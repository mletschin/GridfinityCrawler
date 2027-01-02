"""Hollow Gridfinity drawer organizers for the SCX30. Original parts, all mm, +Z up.
Run: python generate_organizers.py   (numpy, manifold3d). Prints flat, no supports. Hollow feet, so no magnets."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / 'source'))
from course import M, m3, P, base, cells, foot, frust, rrect, save, np
ADD = m3.OpType.Add; T = 1.26        # three 0.42 mm lines

def union(ms): return M.batch_boolean(ms, ADD)

def tray(nx, ny, top, floor=1.0):
    """Thin open tray: hollow feet joined by low ribs, walls up to z = top."""
    W, H = nx * P - .5, ny * P - .5; at = lambda m: union([m.translate((x, y, 0)) for x, y in cells(nx, ny)])
    outer = at(foot(False)) + rrect(W, H, 3.75).extrude(top - 4.73).translate((0, 0, 4.73))
    s = 1.7                          # sideways offset: about 1.2 mm thick on the 45 degree faces
    cup = frust(35.6 - 2 * s, .6, 37.2 - 2 * s, .8, floor, floor + .8) + frust(37.2 - 2 * s, .8, 37.2 - 2 * s, .8, floor + .799, 2.6) + frust(37.2 - 2 * s, .8, 41.5 - 2 * s, 2.2, 2.599, 4.75) + rrect(41.5 - 2 * s, 41.5 - 2 * s, 2.2).extrude(1.8).translate((0, 0, 4.749))
    return outer - at(cup) - rrect(W - 2 * T, H - 2 * T, 3.75 - T).extrude(top).translate((0, 0, 6.5))

def inside(nx, ny):
    """Outer shape of the feet and body: anything added is trimmed to it, so it still drops into the grid."""
    return union([foot(False).translate((x, y, 0)) for x, y in cells(nx, ny)]) + rrect(nx * P - .5, ny * P - .5, 3.75).extrude(60).translate((0, 0, 4.73))

def bar(y, x0, x1, z0, z1, t=2.1):
    """Upright plate across the tray with a rounded top edge for a tyre to rest on."""
    a = M.cube((x1 - x0, t, z1 - t / 2 - z0)).translate((x0, y - t / 2, z0))
    return a + M.cylinder(x1 - x0, t / 2, t / 2, 32).rotate((0, 90, 0)).translate((x0, y, z1 - t / 2))

WB, GRIP, REST = 99., 12.5, 7.0     # wheelbase, half the gap between the two bars, bar height
def truck_stand():
    """Each axle's tyres drop between two bars, so the truck cannot roll in a drawer and nothing touches the body.
    Five cells long on purpose: the ribs then miss the tyres, so the truck sits almost on the drawer floor."""
    m = tray(2, 5, 12.); w = 2 * P / 2 - .25 - T / 2
    bars = [bar(s * WB / 2 + d, -w, w, .5, REST) for s in (-1, 1) for d in (-GRIP, GRIP)]
    return m + (union(bars) ^ inside(2, 5))

def body_tray():
    """A spare body sits on the ribs with its sides outside a low centre frame, so it cannot slide or tip."""
    m = tray(2, 5, 8.2); frame = rrect(46, 56, 4).extrude(23.5).translate((0, 0, .5)) - rrect(46 - 2 * T, 56 - 2 * T, 4 - T).extrude(40).translate((0, 0, 0))
    return m + (frame ^ inside(2, 5))

# Spektrum SLT2 lying on its side, wheel up: outline traced from photos with a tape, so good to about 5 mm. Loose on purpose.
SLT2 = [
    (-63.1, -64.9), (-63.3, -63.3), (-60.8, -43), (-59.3, -40.7), (-7.7, -35.1), (-4.9, -33.6), (-2.7, -30), (-2.3, -27.6), (-3.4, -20.5), (-11.3,
    -13.2), (-11.9, -10.7), (-7.2, -5), (0.5, -1.4), (2.5, 0.8), (15.1, 54.5), (14.6, 58.1), (7.8, 70), (5.6, 71.2), (-3.7, 72.9), (-5.6, 74.8),
    (-5.7, 77.3), (-0.9, 89.1), (1.5, 90.2), (14.5, 90), (61.7, 78.5), (63.3, 77.6), (64.1, 76.5), (64.4, 74.8), (62.5, 64.9), (52.4, 51.1), (46.9,
    21.7), (38.1, -1.9), (34.8, -22.6), (36, -27.4), (38.6, -32.4), (40.8, -33.4), (49.4, -34.7), (59.8, -44.8), (63.2, -60.8), (62.8, -62.2), (58.3,
    -67.7), (56.8, -68.7), (-10.6, -86.8), (-50.2, -87.6), (-51.6, -87.3), (-52.8, -86.2)]
def controller_cradle():
    """The controller lies flat inside a low wall that follows its shape. Slats keep the head and grip base from dropping between the feet."""
    W, H = 3 * P - .5, 5 * P - .5; room = m3.CrossSection([SLT2[::-1]]) ^ rrect(W - 2 * T, H - 2 * T, 3.75 - T)
    wall = (room.offset(T, m3.JoinType.Round) - room).extrude(19.5).translate((0, 0, .5))
    slat = [M.cube((T, H, 6)).translate((x - T / 2, -H / 2, .5)) for x in (-P, 0, P)] + [M.cube((W, T, 6)).translate((-W / 2, y - T / 2, .5)) for y in np.arange(-2, 3) * P]
    return tray(3, 5, 12.) + ((wall + (union(slat) ^ room.extrude(10))) ^ inside(3, 5))

def power_box():
    """Open bin for the USB charger and its cable, 15 upright slots for the SCX30 packs (42 x 15 x 9 mm) and 16 for AA cells (four sets for an SLT2).
    Solid base, meant to be sliced with 10 percent infill."""
    W, H, F, Z = 3 * P - .5, 3 * P - .5, 5.6, 32.; iw = W - 2 * T; x0, y1 = -iw / 2, iw / 2
    body = union([foot(False).translate((x, y, 0)) for x, y in cells(3, 3)]) + rrect(W, H, 3.75).extrude(Z - 4.73).translate((0, 0, 4.73))
    hole = lambda x, y, w, d, r=.8: rrect(w, d, r).extrude(Z).translate((x + w / 2, y + d / 2, F))
    aw = 15.5; bw = (iw - 4 * (aw + T)) / 3 - T; deep = 4 * (aw + T); bh = deep / 5 - T
    holes = [hole(x0 + i * (bw + T), y1 - (j + 1) * bh - j * T, bw, bh) for i in range(3) for j in range(5)]
    holes += [hole(x0 + 3 * (bw + T) + i * (aw + T), y1 - (j + 1) * aw - j * T, aw, aw) for i in range(4) for j in range(4)]
    room = rrect(iw, iw, 3.75 - T).extrude(Z).translate((0, 0, F)); return body - (union(holes) ^ room) - (hole(x0, -iw / 2, iw, iw - deep) ^ room)

def body_wheel_tray():
    """Body tray whose centre frame is also a rack: four spare wheels stand in it, inside the body, so they take no extra room.
    The label strip marks the rear end; the rack sits under the cabin, not under the bonnet."""
    m = tray(2, 5, 8.2); n, pitch, w = 4, 16., 46.; L = n * pitch + 3 * T; y0 = 8 - L / 2; h = 5 * P / 2 - .25
    frame = rrect(w, L + 2 * T, 3).extrude(23.5).translate((0, 8, .5)) - rrect(w - 2 * T, L, 3 - T).extrude(40).translate((0, 8, 0))
    div = [M.cube((w - 1, T, 19)).translate((-(w - 1) / 2, y0 + i * pitch + (i - 1) * T, .5)) for i in (1, 2, 3)]
    strip = M.cube((90, 18, 7.7)).translate((-45, h - 17.5, .5)); label = rrect(76, 13, 1).extrude(5).translate((0, h - 9, 7.6))
    return m + (union([frame, strip] + div) ^ inside(2, 5)) - label

def flare(w, d, r, z0, top, f):
    """Slot from z0 to top whose mouth widens by f on every side."""
    return rrect(w, d, r).extrude(top - z0 + 1).translate((0, 0, z0)) + M.batch_hull([rrect(w, d, r).extrude(.01).translate((0, 0, top - f)), rrect(w + 2 * f, d + 2 * f, r + f).extrude(.01).translate((0, 0, top))])

def power_box_three_cars():
    """For three cars: 6 packs in 16 x 10 mm slots, 12 AA in 15 mm round holes, 3 USB-A sockets (no electrics) that hold the chargers
    upright, and a trough for their cables. Solid base and blocks, meant for 10 percent infill."""
    W, F, Z, ZU = 3 * P - .5, 5.6, 28., 25.2; e = W / 2; deep, usb = 57., 25.
    m = union([foot(False).translate((x, y, 0)) for x, y in cells(3, 3)]) + rrect(W, W, 3.75).extrude(Z - 4.73).translate((0, 0, 4.73))
    packs = [flare(16, 10, .6, F, Z, 1.5).translate((-e + 14 + 23 * i, -e + 10.5 + 18 * j, 0)) for i in range(2) for j in range(3)]
    aa = [(M.cylinder(40, 7.5, 7.5, 96).translate((0, 0, F)) + M.cylinder(1.01, 7.5, 8.5, 96).translate((0, 0, Z - 1))).translate((e - 10.5 - 18.5 * i, -e + 10 + 18.5 * j, 0)) for i in range(4) for j in range(3)]
    ports = [flare(12.6, 5.1, .4, F, ZU, 1).translate((41 * i, e - usb / 2, 0)) for i in (-1, 0, 1)]
    step = M.cube((W + 2, usb + 1, 20)).translate((-e - 1, e - usb, ZU)); trough = rrect(W - 2 * T, W - deep - usb, 2.5).extrude(40).translate((0, (deep - usb) / 2, F))
    return m - union(packs + aa + ports + [step, trough])

# Room for the SLT2 including its trigger, 2.5 to 4.5 mm outside the traced outline
SLT2_ROOM = [
    (-64.6, -62.2), (-64.9, -60.5), (-62.2, -38.4), (-61, -34.5), (-60.1, -33.3), (-45.3, -21.6), (-44.1, -19.6), (-43.6, -16.5), (-42.8, -15),
    (-40.9, -14.2), (-31, -13.6), (-29.1, -12.6), (-26.8, -9.9), (-25.5, -9.2), (-17.7, -9.1), (-15.9, -8.6), (-14, -7.4), (-8.1, -0.8), (-1.1, 2.5),
    (1.3, 5.2), (13.6, 57.9), (12.9, 61.8), (7.2, 71.9), (4.6, 73.4), (-4.1, 75), (-5.6, 76), (-6.6, 77.4), (-6.7, 80.6), (-1.6, 92.8), (1.3, 94.1),
    (14.6, 94), (61.9, 82.4), (63.9, 81.4), (65, 79.9), (65.4, 78), (63.6, 68), (55, 56.2), (54, 54.3), (48.4, 24.4), (39.6, 0.7), (36.4, -19.4),
    (37.4, -24), (38.6, -26.5), (39.7, -27.8), (42.3, -29.1), (50, -30.2), (61.3, -41.3), (64.9, -58.2), (64.4, -59.6), (59.2, -66), (57.6, -67),
    (-10.3, -85.2), (-51.4, -86.2), (-52.8, -85.7), (-53.8, -84.7)]
def car_kit(wheels=False):
    """Everything for one car: SLT2 lying flat, USB charger with its cable, 2 packs, 4 AA, and a 110 x 13 mm recess for a name label.
    wheels=True stands the charger on its long edge and adds a 38 mm well for a stack of four spare wheels.
    Solid, meant for the lowest infill that prints well (5 to 8 percent)."""
    W, H, F, Z = 3 * P - .5, 5 * P - .5, 5.6, 24.; e, h = W / 2, H / 2
    m = union([foot(False).translate((x, y, 0)) for x, y in cells(3, 5)]) + rrect(W, H, 3.75).extrude(Z - 4.73).translate((0, 0, 4.73))
    ro = lambda x0, y0, x1, y1: rrect(x1 - x0, y1 - y0, 2.5).translate(((x0 + x1) / 2, (y0 + y1) / 2))
    room = m3.CrossSection([SLT2_ROOM if m3.CrossSection([SLT2_ROOM]).area() > 0 else SLT2_ROOM[::-1]]); inner = rrect(W - 2 * T, H - 2 * T, 3.75 - T)
    if wheels:
        bins = ro(-e + T, -16, -43.5, h - T) + ro(-50, -16, 0, 15)
        packs = [flare(16, 10, .6, F, Z, 1).translate((x, 58.2, 0)) for x in (-33.5, -14.5)]; axs, ays = (-33.5, -15.5), (25, 42.7)
    else:
        bins = ro(-e + T, -16, -31.5, h - T) + ro(-e + T, 77.5, -2, h - T) + ro(-40, -16, 0, 17)
        packs = [flare(10, 16, .6, F, Z, 1).translate((x, 65.5, 0)) for x in (-24.5, -11.5)]; axs, ays = (-21, -3.5), (28, 45.8)
    bins = (bins - room.offset(T, m3.JoinType.Round)).offset(-1, m3.JoinType.Round).offset(1, m3.JoinType.Round)
    if wheels: bins = bins + m3.CrossSection.circle(19, 128).translate((-25.6, 84.4))
    pocket = ((room ^ inner) + (bins ^ inner)).extrude(40).translate((0, 0, F))
    aa = [(M.cylinder(40, 7.5, 7.5, 96) + M.cylinder(1.01, 7.5, 8.5, 96).translate((0, 0, Z - F - 1))).translate((x, y, F)) for x in axs for y in ays]
    label = rrect(110, 13, 1).extrude(5).translate((0, -h + 8.7, Z - .6))
    sides = M.cube((W + 2, 66, 20)).translate((-e - 1, -83, 18))     # lower rim beside the wide part of the head
    return m - union([pocket, label, sides] + packs + aa)

def stack_base(nx, ny, top=4.0):
    """Drawer base for printing in a stack. The rib tops are cut flat (1.5 mm wide) and the undersides start at that same width and
    widen at 45 degrees, so each base is carried by the one below and only touches it along narrow lines."""
    g = base(nx, ny); full = rrect(nx * P, ny * P, 4); crest = g.slice(top - .01); n = 12
    cone = union([(crest.offset(.2 * i, m3.JoinType.Miter, 4) ^ full).extrude(.2 if i < n else 9).translate((0, 0, .2 * i)) for i in range(n + 1)])
    return (g ^ cone) - M.cube((999, 999, 9), True).translate((0, 0, top + 4.5))

def base_stack(sizes, gap=.2):
    """Bases on top of each other with one empty 0.2 mm layer between. Smaller ones go on top, lined up with the grid below."""
    n0 = sizes[0][0]; return [stack_base(*q).translate(((q[0] - n0) * P / 2, 0, i * (4. + gap))) for i, q in enumerate(sizes)]

PARTS = {'Truck_Stand_2x5_SCX30': (truck_stand, 2, 5), 'Body_Tray_2x5_SCX30': (body_tray, 2, 5),
         'Body_Wheel_Tray_2x5_SCX30': (body_wheel_tray, 2, 5), 'Controller_Cradle_3x5_SLT2': (controller_cradle, 3, 5),
         'Power_Box_3x3_LiPo_AA_USB': (power_box, 3, 3),
         'Power_Box_3x3_6LiPo_12AA_3USB': (power_box_three_cars, 3, 3),
         'Car_Kit_3x5_SLT2': (car_kit, 3, 5),
         'Car_Kit_Wheels_3x5_SLT2': (lambda: car_kit(True), 3, 5)}

if __name__ == '__main__':
    for n, (f, nx, ny) in PARTS.items():
        m = f(); assert m.status() == m3.Error.NoError and len(m.decompose()) == 1, n
        b = m.bounding_box(); g = base(nx, ny); R = 17.
        print(n, [round(b[k + 3] - b[k], 2) for k in range(3)], 'mm,', round(m.volume() / 1000, 1), 'cm3, about', round(m.volume() * 1.27 / 1000), 'g PETG; overlap with base', round((m ^ g).volume(), 3))
        prev = None; bad = []
        for z in np.arange(.1, b[5], .2):
            s = m.slice(z)
            if prev is not None:
                a = (s - prev.offset(.45, m3.JoinType.Round)).area()
                if a > .5: bad.append((round(z, 1), round(a, 1)))
            prev = s
        print('  layers reaching past the one below:', bad)
        # truck: 33 to 36 mm tyres, 14 wide, 54 track, 99 wheelbase; body envelope above the sill
        for D in (32, 34, 36) if 'Truck' in n else ():
            r = D / 2; zc = (REST - 1.05) + np.sqrt((r + 1.05) ** 2 - GRIP ** 2)
            ty = union([M.cylinder(14, r - .02, r - .02, 96).translate((0, 0, -7)).rotate((0, 90, 0)).translate((x, y, zc)) for x in (-27, 27) for y in (-49.5, 49.5)])
            print(f'  {D} mm tyres: bottom {zc - r:.1f} mm, sinks {REST - (zc - r):.1f} below the bars, overlap {(ty ^ m).volume():.3f}, clear of the hub ribs')
            sill = zc - r + 20; body = M.cube((74, 164.4, 50)).translate((-37, -82.2, sill)); print(f'     Defender sill at {sill:.1f}, wall top 12, overlap {(body ^ m).volume():.3f}, total height about {zc - r + 82:.0f}')
        if 'Controller' in n: assert b[5] > 19.9 and m.slice(15).num_contour() == 2, 'wall missing or broken'
        if 'Power' in n:
            c = m.slice(20).to_polygons(); b2 = sorted(tuple(np.round(np.ptp(q, 0), 1)) for q in c); print('  openings:', {k: b2.count(k) for k in set(b2)}, '; about', round((m.volume() * .35 + m.surface_area() * .5) / 1000 * 1.27), 'g at 10% infill (rough)')
        save(m, str(HERE / (n + '.stl')))
    for nx, ny in ((4, 4), (3, 4)): save(base(nx, ny), str(HERE / f'Drawer_Base_{nx}x{ny}.stl'))     # thin open frames
    for name, sizes in (('Drawer_Base_Stack_One_7x8_Drawer', [(4, 4), (4, 4), (3, 4), (3, 4)]), ('Drawer_Base_Stack_4x4_Four', [(4, 4)] * 4)):
        q = base_stack(sizes); H = len(sizes) * 4.2 - .2; m = union(q + [M.cylinder(H, 6, 6, 64).translate((21, 21, 0))])     # loose post in one opening: slicers refuse fully empty layers
        feet = union([foot(False).translate((x, y, 0)) for x, y in cells(4, 4)])
        assert len(m.decompose()) == len(sizes) + 1 and (q[0] ^ feet).volume() < .01, name
        prev, bad = None, []
        for z in np.arange(.1, m.bounding_box()[5], .2):
            c = m.slice(z)
            assert c.area() > 50
            if c.area() < 200: continue                                              # gap layer, only the post
            if prev is not None:
                a = (c - prev.offset(.25, m3.JoinType.Round)).area()
                if a > .5: bad.append((round(z, 1), round(a, 1)))
            prev = c
        print(name, 'pieces', len(sizes), 'height', round(m.bounding_box()[5], 1), 'mm,', round(m.volume() * 1.24 / 1000), 'g PLA, touching area per joint', round(q[0].slice(3.99).area()), 'mm2, unsupported layers', bad)
        save(m, str(HERE / (name + '.stl')))
