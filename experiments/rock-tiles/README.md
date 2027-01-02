# Off-camber turn and rock steps

State: computer checked only. Not printed or driven. Same feet, 42 mm grid and base fit as the other 4 x 4 tiles.

- `Off_Camber_Turn_4x4_WN10.stl`: a corner. In at the west edge, out at the north edge, both at 10 mm. The rock slab on the inside slopes about 19 degrees sideways, so the truck leans toward the outside of the turn. Turn the tile to use it in any corner.
- `Rock_Steps_4x4_ES10_W52.stl`: from trail level (east and south edges, 10 mm) up uneven ledges at about 21, 31, 43 and 52 mm to the canyon rim (west edge, 52 mm). About 10 mm per step.

Print without supports. Source: `source/generate_rock_tiles.py turn|steps`. Checks: `../x1-window-tile/source/check_x3_tile.py` (its edge check expects 10 mm everywhere, so it flags the 52 mm west edge of the steps on purpose) and `../../source/check_main_tray_canyon.py`.

`STLs/Rock_Steps_4x4_EN10_W52.stl` is `Rock_Steps_4x4_ES10_W52` mirrored front to back (`mesh.mirror((0, 1, 0))`), for Layout 1.

`Rock_Steps_4x4_ES10_W52_v2.stl` and its mirror `Rock_Steps_4x4_EN10_W52_v2.stl`: same climb, but the 52 mm top is about 156 mm wide at the west edge, like the climb and canyon tiles. The first version was only about 117 mm wide there. Built with `steps2`. Replaced by v3.

`Rock_Steps_4x4_ES10_W52_v3.stl` and its mirror `Rock_Steps_4x4_EN10_W52_v3.stl` (use this one in Layout 1): both sides are boulder walls like the climb tile, and the climb is about 120 mm wide at the bottom, widening to the full tile at the top, so it looks finished with nothing beside it. Source: `source/generate_rock_steps_v3.py`. Feet and edge heights are unchanged. Computer checked, not printed.

`STLs/Waterfall_4x4_E10_W52.stl`: a hard swap-in for the rock steps (same 10 and 52 mm edges). Staggered entry boulders, an 18 mm ledge, a leaning shelf, then a near-vertical ledge of about 24 mm, in a winding V gully with a floor about 34 mm wide. Source: `source/generate_waterfall.py`. Computer checked, not printed or driven; the truck may not make the tall ledge.
