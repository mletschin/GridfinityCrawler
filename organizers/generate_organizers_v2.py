"""Second round of drawer organizers, after Mike's fit test on Dec 29. All mm, +Z up. The first round is unchanged.
Run: python generate_organizers_v2.py"""
from generate_organizers import M, m3, P, T, HERE, SLT2, SLT2_ROOM, bar, base, cells, flare, foot, inside, np, rrect, save, tray, union
C = m3.CrossSection; ccw = lambda q: C([q]) if C([q]).area() > 0 else C([q[::-1]])

GAP = 4.; DX = 12.8      # extra room all round the controller, and how far it moves toward the +X wall
def car_kit():
    """4 x 5 car kit. The 3 x 5 one was 123 mm wide inside and the controller needs about 128, so its head sat up on the rims."""
    W, H, F, Z = 4 * P - .5, 5 * P - .5, 5.6, 24.; e, h = W / 2, H / 2
    m = union([foot(False).translate((x, y, 0)) for x, y in cells(4, 5)]) + rrect(W, H, 3.75).extrude(Z - 4.73).translate((0, 0, 4.73))
    ro = lambda x0, y0, x1, y1: rrect(x1 - x0, y1 - y0, 2.5).translate(((x0 + x1) / 2, (y0 + y1) / 2))
    room = (ccw(SLT2_ROOM) + ccw(SLT2)).offset(GAP, m3.JoinType.Round).translate((DX, 2)); inner = rrect(W - 2 * T, H - 2 * T, 3.75 - T)
    assert (room - inner).area() < .01, 'controller room touches the wall'
    keep = ro(-37, 16, 10, 79)                                    # block that holds packs and AA cells
    bins = ro(-e + T, -12, 12, h - T) - keep
    side = ro(-e + T, -80, -57, -14)                              # small tools, beside the head
    bins = ((bins + side) - room.offset(T, m3.JoinType.Round)).offset(-1.5, m3.JoinType.Round).offset(1.5, m3.JoinType.Round)
    packs = [flare(10, 16, .6, F, Z, 1).translate((x, 67, 0)) for x in (-29, -16)]
    aa = [(M.cylinder(40, 7.5, 7.5, 96) + M.cylinder(1.01, 7.5, 8.5, 96).translate((0, 0, Z - F - 1))).translate((x, y, F)) for x in (-27, -9.2) for y in (28, 46)]
    pocket = (room + (bins ^ inner)).extrude(40).translate((0, 0, F)); label = rrect(130, 13, 1).extrude(5).translate((0, -h + 8.7, Z - .6))
    return m - union([pocket, label] + packs + aa)

def body_tray():
    """One cell shorter and no wheel rack: a low open tray with a small centre block that keeps a body from sliding sideways.
    The block is 30 mm wide, so it also fits inside narrow cabs such as the buggy."""
    return tray(2, 4, 8.2) + ((rrect(30, 20, 3).extrude(13.5).translate((0, 0, .5)) - rrect(30 - 2 * T, 20 - 2 * T, 3 - T).extrude(40)) ^ inside(2, 4))

def wheel_cup():
    """Four spare wheels stacked flat in one cell, with finger gaps and a flat front for a label. Tyres up to 38 mm."""
    w = P - .5; Z = 46.; m = foot(False) + rrect(w, w, 3.75).extrude(Z - 4.73).translate((0, 0, 4.73))
    m -= rrect(w - 2 * T, w - 2 * T, 3.75 - T).extrude(Z).translate((0, 0, 5.6))
    slot = M.batch_hull([M.cube((w + 2, 16, 1)).translate((-w / 2 - 1, -8, Z)), M.cube((w + 2, 16, 1)).translate((-w / 2 - 1, -8, 26))])
    return m - slot

def truck_stand():
    """One cell shorter. The rib at 42 mm would lift the tyres, so the bars are 4 mm taller than on the 2 x 5 stand."""
    w = P - .25 - T / 2; return tray(2, 4, 12.) + (union([bar(s * 49.5 + d, -w, w, .5, 11.2) for s in (-1, 1) for d in (-12.5, 12.5)]) ^ inside(2, 4))

PARTS = {'Car_Kit_4x5_SLT2': (car_kit, 4, 5), 'Body_Tray_2x4_SCX30': (body_tray, 2, 4), 'Wheel_Cup_1x1_SCX30': (wheel_cup, 1, 1), 'Truck_Stand_2x4_SCX30': (truck_stand, 2, 4)}
if __name__ == '__main__':
    for n, (f, nx, ny) in PARTS.items():
        m = f(); assert m.status() == m3.Error.NoError and len(m.decompose()) == 1, n
        b = m.bounding_box(); hit = (m ^ base(nx, ny)).volume(); assert hit < .01, (n, hit)
        prev, bad = None, []
        for z in np.arange(.1, b[5], .2):
            s = m.slice(z)
            if prev is not None:
                a = (s - prev.offset(.45, m3.JoinType.Round)).area()
                if a > .5: bad.append((round(z, 1), round(a, 1)))
            prev = s
        print(n, [round(b[k + 3] - b[k], 2) for k in range(3)], 'mm; full solid', round(m.volume() * 1.27 / 1000), 'g; at 8% infill about', round((m.volume() * .2 + m.surface_area() * .45) / 1000 * 1.27), 'g; layers past the one below', bad)
        if 'Kit' in n:
            c = ccw(SLT2).translate((DX, 2)); v = m.slice(20)
            for g in np.arange(0, 8, .5):
                if (c.offset(g, m3.JoinType.Round) ^ v).area() > .5: print('  controller clearance to walls about', g - .5, 'mm'); break
        if 'Stand' in n:
            for D in (32, 34, 36):
                r = D / 2; zc = 10.15 + np.sqrt((r + 1.05) ** 2 - 12.5 ** 2)
                ty = union([M.cylinder(14, r - .03, r - .03, 96).translate((0, 0, -7)).rotate((0, 90, 0)).translate((x, y, zc)) for x in (-27, 27) for y in (-49.5, 49.5)])
                print('  tyre', D, 'bottom at', round(zc - r, 1), 'overlap', round((ty ^ m).volume(), 3))
        save(m, str(HERE / (n + '.stl')))
