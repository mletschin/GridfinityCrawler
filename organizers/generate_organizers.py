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

PARTS = {'Truck_Stand_2x5_SCX30': (truck_stand, 2, 5), 'Body_Tray_2x5_SCX30': (body_tray, 2, 5)}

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
        save(m, str(HERE / (n + '.stl')))
