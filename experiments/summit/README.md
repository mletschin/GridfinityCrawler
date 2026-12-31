# Summit, 6 x 6, for the side box

**State: computer checked only.** Not printed or driven.

Turn-around at 109 mm, printed as four 3 x 3 quarters (125.5 mm square, up to 130 mm tall, fits the A1 Mini). The front four squares of the east edge meet the west end of `Climb_4x4_E52_W109`. The back row has sockets for three 1 x 2 pieces; their floor is at 99 mm, so a piece or a flat meets the road at 109.

| Quarter | Slicer, 0.28 mm, 2 walls, Lightning 10%, 3 top layers |
|---|---|
| Front_Left | 3 h 40 min, 114 g |
| Front_Right | 3 h 20 min, 114 g |
| Back_Left | 3 h 15 min, 117 g |
| Back_Right | 3 h 10 min, 117 g |

Checks (`source/check_summit.py [part]`): closed meshes, seats in the grid, quarters do not touch, joins the climb at 109, 1 x 2 pieces drop in and rest, nothing starts in mid air. Not known: how many moves it takes to turn round.

Build: `python source/generate_summit.py`
