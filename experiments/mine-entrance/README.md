# Old mine entrance

**Status: checked digitally, not printed.** Mike's idea, Dec 29: a timber border and doors printed separately from the rock, so there is no filament change and the wood parts can run on the A1 Mini.

![Preview](preview.png)

| STL | Size, mm | Notes |
|---|---|---|
| `Mine_Frame` | 166 x 138 x 20 | Clear opening 112 wide x 112 high. Hinge rings on the front |
| `Mine_Doors_Pair` | 139 x 107 x 8 | Two leaves. They swing outward and fold back against the rock |
| `Mine_Boarded_Side_Shaft` | 95 x 88 x 13 | Scenery only |

- Print flat as exported, one color, no supports, 0.2 mm layers, 3 walls, 10% infill. All fit a 180 mm bed.
- Hinge pins are 1.75 mm filament, about 26 mm long, four needed. Melt the ends slightly so they stay in.
- The backs have pockets for 10 x 3 mm magnets: four in the frame, two in the shaft. Glue works too.
- Checked: closed meshes, nothing starts in mid air, opening is clear, doors do not touch the frame from 0 to 175 degrees.
- Not checked: hinge fit, strength, a truck pushing the doors.

**Interface for the mountain (proposed):** a flat face at least 172 wide x 142 high around a 112 x 112 opening, with matching magnet pockets. The bottom of the frame sits on the driving surface. The rock can bulge past the timbers above that face, but it has to leave room for the doors to swing.

Rebuild: `python generate_mine_entrance.py`
