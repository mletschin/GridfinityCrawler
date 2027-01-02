# Canyon tile and swinging log bridge

**State: computer checked only. Nothing here is printed, driven or load tested.**

Mike's request (Dec 29): a bridge that moves, across a full 4x4 tile, with canyon walls as high as one 4x4 climb reaches, printed in wood as one piece whose ends click in. The walls are 52 mm, the top of the V5 and V7_B1 climbs. He doesn't need trucks to drive over it.

- `STLs/Log_Bridge_One_Piece.stl`: prints flat, already assembled, no supports, 156 x 125 x 40 mm. Nine link joints with 0.35 mm of air. Work them loose by hand, don't twist. Hangs about 11 mm lower in the middle.
- `STLs/Canyon_4x4_WE52.stl`: 4x4 tile, no supports, X3-style rock. West and east edges are 52 mm, the creek edges are 10 mm.
- `STLs/Click_Test_Bridge_End.stl` and `Click_Test_Pocket.stl`: print these first, about 25 g together. They test the joints and the click before the full parts.

Each end drops in from above. The shoulders take the pull of the bridge and two spring tabs click under the rock. Lift by the posts to take it out. A 2.3 mm hole through each post takes real twine for a hand rope.

The posts leave 90 mm clear, so a truck fits, but the bridge's strength is unknown.

Scripts in `source/`: `generate_log_bridge.py`, `generate_canyon_tile.py`, `generate_click_test.py`, `check_canyon.py`.

## v2 click, Dec 30

Mike printed the v1 click test in PETG: **the hinges work, the click does not.** The v1 test pocket is open on one side, so nothing pressed the tab into its groove, and the 0.95 mm bump was small. Use the `_v2` files; the v1 files are kept.

- The spring tabs now run along the outer edge of the end plate (22 mm long, 2 mm thick, 1.6 mm bump) and push the plate against the shoulders.
- Print `Click_Test_Both_v2.stl` first (17 g, about 40 min). **Mike printed it Dec 30 in PETG: it clicks.** Not tested in wood filament or under a truck.
- `Log_Bridge_One_Piece_v2` and `Canyon_4x4_WE52_v2` belong together; do not mix v1 and v2.
