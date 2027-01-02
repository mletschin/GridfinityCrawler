# Status: what is real, what is only on a computer

**Last updated:** 2026-12-29 by Claude. Living file. Mike, ChatGPT and Claude all edit it. Change a row when its state changes, and say why in [DECISIONS.md](DECISIONS.md).

| Label | Meaning |
|---|---|
| **Approved** | Mike said yes to it. The row says what the approval covers |
| **Physically tested** | Printed, and Mike reported the result |
| **Printed** | Exists in plastic, result not reported |
| **Computer checked** | Mesh, fit or clearance calculated only |
| **Proposed** | An idea or a drawing. Do not print or build on it |
| **Legacy** | Kept for history |

A part can be approved for looks and still be untested for driving.

## Course parts

**Every terrain part printed so far is a PETG test print, not a final part** (Mike, Dec 29). "Printed", "tested" and "approved" below describe the shape, not a finished piece.

| Part | State | What we know |
|---|---|---|
| `tested/V5_Easy_Right_Three_Way_4x4` | **Physically tested** | Jeep climbed the 42 mm right turn on video. About a 6 h print |
| `v7/stl/V7_B2_Articulation_Rock_Junction_EWN10` | **Physically tested** for looks | Mike: "definitely not as nice" as the organic rock. In his video the truck gets across a black rock tile, not confirmed to be B2 |
| `experiments/x1-window-tile/STLs/X1_Core_2x2_Boulders` and the X1 base | **Physically tested** for fit | Fit is good, so the X1 mounting is frozen. Rocks rejected: too geometric, one overhung the tile. No pull test on the screw |
| `.../X2_Core_2x2_Fractured_Boulders` | Computer checked | Replaced by X3 for looks |
| `.../X3_Core_2x2_Organic_Boulders` | **Approved** for looks, **printed** | The benchmark for rock. Screw hole looks open in photos. Drive test not reported |
| `.../X3_B2_Rock_Junction_4x4_NESW10` | Computer checked | V7_B2 redone in the X3 style with four ports. See [notes](../experiments/x1-window-tile/X3_TILE_NOTES.md) |
| `.../X1_Base_4x4_Anchor_M3`, `X1_Window_Tile_4x4_NESW10`, `X1_Core_2x2_Ledges`, `X1_A2_Tunnel_Floor_Lift_Out` | Computer checked | |
| `v7/` other parts, `v8/`, `addons/`, `base/` | Computer checked | V8 upper level H109 is still provisional. Not in the current main tray proposal. The low road under the A2 roof fits the Jeep, not the caged Defender, see conflict 3 in the [handoff](cart-expansion/2026-12-29/claude/HANDOFF.md) |
| `experiments/canyon-bridge/` canyon tile, one-piece log bridge, click test | Computer checked | Proposed. Print the click test first |
| `experiments/log-pile/` pile, its ground tile, 1x2 big log | Computer checked | Proposed. The pile takes the log spot in the main tray |
| `experiments/log-jam/` ground tile and nine loose logs | Computer checked | Swap-in. Mike thinks it may crawl the same as rocks |
| `experiments/suspension-bridge/` deck and rope rail | Computer checked | Set aside Dec 29: rigid, Mike wants a bridge that moves |
| `v9/` | Computer checked | Review kit. Attachment standard not agreed |
| `experiments/mine-entrance/` frame, doors, side shaft | Computer checked | Scenery for the mountain's lower lane. Does not depend on cart size |
| [Mountain, cliff trail, tray connection](cart-expansion/2026-12-29/claude/MOUNTAIN_CONCEPT.md) | **Proposed** | Placeholder sizes, picture only |

## Gear and storage parts

| Part | State | What we know |
|---|---|---|
| `organizers/Car_Kit_3x5_SLT2` | **Physically tested, does not fit** | Printed Dec 29. The controller head sits up on the rims: 123 mm inside, about 128 needed. Replaced by the 4x5 |
| `organizers/Car_Kit_4x5_SLT2` | Computer checked | Wait for the cabinet compartment size before printing |
| `organizers/Body_Wheel_Tray_2x5_SCX30` | **Physically tested, being replaced** | Printed Dec 29. Holds the Jeep body, a cell longer than needed, and the wheel rack blocks the buggy body |
| `organizers/Body_Tray_2x4_SCX30`, `Wheel_Cup_1x1_SCX30`, `Truck_Stand_2x4_SCX30` | Computer checked | Round 2 replacements |
| `organizers/Drawer_Base_Stack_One_7x8_Drawer` | **Physically tested** for separating | Printed Dec 29 on the A1 Mini, about 2.5 h, 66 g. Mike: it worked for the 4x4 and 4x3. Fits the small drawers (Dec 30) with a gap on two sides, needs tape to stop sliding |
| `organizers/Truck_Stand_2x5_SCX30`, single drawer bases | Computer checked | |
| `organizers/Controller_Cradle...`, both `Power_Box...`, `Car_Kit_Wheels...`, `Body_Tray...` | Legacy | Replaced by the car kit and body wheel tray |
| `accessories/magnet-pads` | Printed | Waiting for magnets, due Dec 30 |

## Vehicle bodies (files are not in this repo)

The Defender 110 body and the magnetic mounts are other people's designs under licenses that do not allow sharing, including changed versions. **Never commit them or anything made from them.** Only facts belong here.

- Printed: Defender body, its outside roll cage, three magnetic mounts, and a buggy body that press fits.
- **Physically tested Dec 29:** Defender body sits on the SCX30 and the arches line up. It sits low, about 15 mm from table to sill (scaled from a photo), with 1 to 2 mm over the rear tires. Target is about 20 mm. Height still to be fixed with magnets. The roll cage fits over it, about 90 mm from table to top.

## Rock tiles and printed teeter, Dec 29 (afternoon)

| Part | State | Notes |
|---|---|---|
| `experiments/rock-tiles/STLs/Off_Camber_Turn_4x4_WN10` | Computer checked | Corner with a 19 degree side slope |
| `experiments/rock-tiles/STLs/Waterfall_4x4_E10_W52` | Computer checked | Hard swap-in for the rock steps: V gully, 18 and 24 mm ledges |
| `experiments/printed-teeter/STLs/Teeter_Ground_4x4_WE10_v2` | Computer checked | Rock outer sides; trough and deck fit unchanged; used in Layout 1 |
| `experiments/rock-tiles/STLs/Rock_Steps_4x4_EN10_W52_v2` (and `ES10_W52_v2`) | Computer checked | Full-width top, flat sides; replaced by v3 |
| `experiments/rock-tiles/STLs/Rock_Steps_4x4_EN10_W52_v3` (and `ES10_W52_v3`) | Computer checked | Boulder sides, narrower bottom, full-width top; used in Layout 1 |
| `experiments/rock-tiles/STLs/Rock_Steps_4x4_EN10_W52` | Computer checked | Replaced by v2: top too narrow for the climb |
| `experiments/rock-tiles/STLs/Rock_Steps_4x4_ES10_W52` | Computer checked | Uneven ledges, 10 to 52 mm, meets the canyon rim |
| `experiments/canyon-bridge/STLs/*_v2` | Computer checked | v1 click test printed Dec 30: hinges **physically tested** and work, click failed. v2 has longer spring tabs. **v2 click test printed Dec 30 in PETG, clicks (physically tested).** Full bridge not printed or driven |
| `experiments/log-parking/STLs/` deck, brackets, rim gauge | Proposed, computer checked | Truck display shelf that hooks on the cart rim; rim width needed |
| `experiments/summit/STLs/` four quarters | Computer checked | Side box turn-around at 109 mm, sockets for three 1x2 pieces |
| `experiments/climb/STLs/Climb_4x4_E52_W109` | Computer checked | 52 to 109 mm. Needs Lightning infill. Peg holes for the crossing deck. **Middle strip printed and driven Dec 31, "easy" (physically tested)** |
| `experiments/printed-teeter/STLs/Teeter_Ground_4x4_WE10`, `Teeter_Deck_Print_Top_Down` | Computer checked | No rod. Replaces the V7 teeter in the layout; V7 files kept |
| `experiments/risers/STLs/` two risers (v2), boulders, ledge step, tree stump, crossed logs, riser base | Computer checked | 1 x 2 pieces that stack. M3 x 10 screws hold the risers |
| `experiments/cart-bases/makerworld-stacks/` main tray and wide drawer grids | Main tray (`Main_Tray_All_6`) printed Dec 30, all six pieces separated cleanly. **Physically tested** Dec 30: fits the main tray (16 x 9 squares, posts in the back row). Wide drawers: computer checked | Unchanged MakerWorld pieces by Gomer746, CC BY-SA, stacked. `set-aside/` is not used |
