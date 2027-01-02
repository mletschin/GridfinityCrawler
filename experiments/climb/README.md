# Climb, 52 to 109 mm

**Computer checked. Not printed or driven.** `STLs/Climb_4x4_E52_W109.stl`, 167.5 x 167.5 x 115 mm, same feet and grid as the other 4 x 4 tiles.

- Used twice: main tray up to the crossing, then on the side cabinet up to the summit.
- 57 mm of climb, about 22 degrees on average. Local steps reach about 35 degrees over 20 mm, so steeper in places than the V5 climb. Lane narrows to about 95 mm at the top.
- Four 5.4 mm holes, 9 mm deep, take the pegs of the log crossing deck (not designed yet).
- Print without supports, 3 walls, **Lightning infill at 15 %**: about 8.6 h and 208 g by the slicer. The usual 15 % grid infill needs about 490 g.
- Stands above the tray wall, so it lifts out before the lid closes.

Source: `source/generate_climb.py [voxel]`, checks `source/check_climb.py`.

`STLs/Climb_Drive_Test_2x4.stl` is the middle 83.5 mm of the tile, for testing the slope before the full print: about 3 h and 94 g by the slicer at 0.28 mm layers, 2 walls, Lightning 10 %.

Slicer times for the full tile, Lightning infill: 0.20 mm and 3 walls 7.5 to 8.6 h; 0.28 mm and 2 walls 5.7 h, 160 g. An early test with hollow cells inside was slower (12.6 h, 469 g with grid infill): the time is in the rough shell, not the infill.
