# X3 rock junction, 4x4

**Status: checked digitally, not printed, waiting for Mike's review.** `STLs/X3_B2_Rock_Junction_4x4_NESW10.stl` is the V7_B2 articulation tile redone in the X3 organic boulder style. V7_B2 is unchanged.

![Perspective](x3-preview/X3_B2_perspective.png)

![Overhead](x3-preview/X3_B2_overhead.png)

- 167.5 x 167.5 x 32.5 mm, 361 cm³ if solid (V7_B2 is 462). Feet and outline come from `generate_x1.py`. No screw well, it lifts out like V7_B2.
- All four sides are open at port L, 10 mm. V7_B2 had three.
- `python source/check_x3_tile.py`: watertight, one solid, seats in `Base_4x4_Screw` and `X1_Base_4x4_Anchor_M3`, no overlap with neighbours, edges 10.01 to 10.02 mm, no layer starts in mid air, no supports needed.
- Driving estimate on a 0.5 mm draft of the same layout with fewer small stones, straight lines, worst case: belly clearance 16.5 mm (V7_B2 21.6), pitch 9.7° (14.3), side tilt 13.7° (12.1), wheel twist 27.4 mm (30.0). Geometry only, not a drive test. Slightly gentler than V7_B2.
- Not verified: slicer preview, print, grip, real belly clearance.

Suggested print: PETG HF, 0.4 mm nozzle, 0.2 mm layers, 3 walls, 10% gyroid, supports off. Rebuild: `python source/generate_x3_tile.py`.
