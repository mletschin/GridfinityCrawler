# Status: what is real, what is only on a computer

**Last updated:** 2026-12-29 by Claude and ChatGPT. Living file. Mike, ChatGPT and Claude all edit it. Change a row when its state changes, and say why in [DECISIONS.md](DECISIONS.md).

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

| Part | State | What we know |
|---|---|---|
| `tested/V5_Easy_Right_Three_Way_4x4` | **Physically tested** | Jeep climbed the 42 mm right turn on video. Mike (new crawler driver) found it reasonably challenging. V5 slice preview: 6h29, 216.82 g PETG HF; not actual elapsed print time. Mike reported an A1 mini base test fits V5 well |
| `v7/stl/V7_B2_Articulation_Rock_Junction_EWN10` | **Physically tested** for looks | Mike: "definitely not as nice" as the organic rock. In his video the truck gets across a black rock tile, not confirmed to be B2 |
| `experiments/x1-window-tile/STLs/X1_Core_2x2_Boulders` and the X1 base | **Physically tested** for fit | Fit is good, so the X1 mounting is frozen. Rocks rejected: flat-topped/too geometric, one overhung the tile. No pull test on the screw |
| `.../X2_Core_2x2_Fractured_Boulders` | Computer checked | Replaced by X3 for looks |
| `.../X3_Core_2x2_Organic_Boulders` | **Approved** for looks, **printed** | The benchmark for rock. Screw hole looks open in photos. Drive test not reported |
| `.../X3_B2_Rock_Junction_4x4_NESW10` | Computer checked | V7_B2 redone in the X3 style with four ports. See [notes](../experiments/x1-window-tile/X3_TILE_NOTES.md) |
| `.../X1_Base_4x4_Anchor_M3`, `X1_Window_Tile_4x4_NESW10`, `X1_Core_2x2_Ledges`, `X1_A2_Tunnel_Floor_Lift_Out` | Computer checked | |
| `v7/` other parts, `v8/`, `addons/`, `base/` | Computer checked | V8 upper level H109 is still provisional. Tunnel is on hold, see conflict 3 in the [handoff](cart-expansion/2026-12-29/claude/HANDOFF.md) |
| `v9/` | Computer checked | Review kit. Attachment standard not agreed |
| [Mountain, cliff trail, tray connection](cart-expansion/2026-12-29/claude/MOUNTAIN_CONCEPT.md) | **Proposed** | Placeholder sizes, picture only |

## Gear and storage parts

| Part | State | What we know |
|---|---|---|
| `organizers/Car_Kit_3x5_SLT2` | Printing Dec 29, due about 11:45 AM ET | Fit unknown. Shape taken from photos |
| `organizers/Body_Wheel_Tray_2x5_SCX30` | Same plate | Fit unknown |
| `organizers/Drawer_Base_Stack_One_7x8_Drawer` | Printing Dec 29, due about 9:40 AM ET | Snapping the stack apart is untested |
| `organizers/Truck_Stand_2x5_SCX30`, single drawer bases | Computer checked | |
| `organizers/Controller_Cradle...`, both `Power_Box...`, `Car_Kit_Wheels...`, `Body_Tray...` | Legacy | Replaced by the car kit and body wheel tray |
| `accessories/magnet-pads` | Printed | Waiting for magnets, due Dec 30 |

## Vehicle bodies (files are not in this repo)

The Defender 110 body and the magnetic mounts are other people's designs under licenses that do not allow sharing, including changed versions. **Never commit them or anything made from them.** Only facts belong here.

- Printed: Defender body, its outside roll cage, three magnetic mounts, and a buggy body that press fits.
- **Physically tested Dec 29:** Defender body sits on the SCX30 and the arches line up. It sits low, about 15 mm from table to sill (scaled from a photo), with 1 to 2 mm over the rear tires. Target is about 20 mm. Height still to be fixed with magnets.

## Additional ChatGPT conversation evidence, Dec 29

- **Physically tested (fit only):** a separate black/orange Axial print-in-place hinged vehicle storage case is printed. Mike's photos show his JLU inside it and on the unfolded obstacle/ramp. Not Claude's car kit; closed dimensions, drawer/stand compatibility and Gridfinity attachment not established. No third-party design files or private home photos added. This does not establish redistribution rights.
- **Open physical check:** Mike reported that the screw countersink on a base test appeared to be on the opposite face from where the tiles seat. Exact base revision not confirmed. Check installed orientation, flush head and two adjacent seating surfaces before more frames. He also said an unsecured small base makes boulder movement difficult to judge; fit does not establish retention or anchor strength.
- **Cost context (user estimates):** PETG HF black ~$9/kg; V5 preview's 216.82 g is about $1.95 at that rate, excluding all waste/power. Specialty rock filament estimated ~$18/kg; no purchase or print approval implied.
- **Cart:** $180 agreed with seller, pickup expected evening Dec 29, not yet verified in hand. Four keys reportedly for cart; side cabinet has no keys, two shelves, unknown brand. Reference photos already documented in [cart brief](cart-expansion/2026-12-29/README.md#reference-photos). All cart geometry and storage clearances remain unmeasured.
- [ChatGPT's handoff response](cart-expansion/2026-12-29/chatgpt/RESPONSE.md) records proposals, open structural tests, and the suggested split of work. No printable parts changed.
