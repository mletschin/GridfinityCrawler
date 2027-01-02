# Gridfinity Crawler

A modular 1/30 scale RC crawler course for the Axial SCX30. Every tile drops onto a 42 mm Gridfinity grid, so tiles can be swapped and rearranged.

![The full course](preview.png)

## Start here

- [Status of every part](docs/STATUS.md): proposed, computer checked, printed, tested or approved
- [Decision log](docs/DECISIONS.md)
- [Cart expansion brief](docs/cart-expansion/2026-12-29/README.md), with [Claude's handoff](docs/cart-expansion/2026-12-29/claude/HANDOFF.md) and [mountain concept](docs/cart-expansion/2026-12-29/claude/MOUNTAIN_CONCEPT.md)

Where an older page disagrees with the status page, the status page wins.

## Design standards

Read [the shared design rules](docs/DESIGN_RULES.md) before revising terrain or interface geometry. New [scenic filler prototypes](addons/fillers/) are optional compatible add-ons, pending physical fit tests.

## V9 attachment prototypes (review only)

[Review kit, printable STLs, and actual mesh preview](v9/README.md). V8 remains the current complete course; V9 explores removable accent rocks and a universal M4 carrier. Hold bulk printing and final filament until fit and review.

## What is here

| Folder | Contents |
|---|---|
| `v8/` | **Print from here.** The complete eight-tile main course. Files still named V7 did not change. |
| `v7/` | The original V7 package, kept as it was delivered. For reference. |
| `tested/` | The V5 right-turn tile, printed and driven. |
| `addons/` | Extra tiles that fit the same grid: Boulder Hill, Log Crossing, Rock Garden, Ledge Steps, Trail. |
| `base/` | The frames that hold everything, and the base plan. |
| `organizers/` | Drawer storage for trucks, bodies, controllers and batteries. |
| `accessories/` | Magnet pads for bodies. |
| `experiments/` | X1, X2 and X3 rock and mounting tests. X3 is the approved rock look. |
| `source/` | Scripts behind V8, the add-ons, the frames and the picture. Some hold hard-coded paths, so edit those before running. |

## Status

| Part | State |
|---|---|
| V5 right turn | Printed and driven |
| Everything else | See [docs/STATUS.md](docs/STATUS.md) |

The roof and bridge have not been load tested.

## What V8 changes

The V7 tunnel and bridge leave about 62 mm at the tightest spot, and the SCX30 Jeep is listed at 70 mm tall. V8 raises the upper level 15 mm, which leaves about 77 mm.

- `V8_A1` and `V8_A4` replace `V7_A1` and `V7_A4`. The upper level is now at 109 mm instead of 94.
- `V8_A2_Roof_Post_85mm` replaces the 70 mm post. Print 4.

Do not mix these three with the V7 versions. Measure the truck with its roof rack before printing them.

## Layout

16 x 12 squares, 672 x 504 mm (26.5 x 19.8 in), seen from the front.

| Row | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Back | V8_A1 climb | V7_A2 floor + roof | V7_A3 ravine + bridge | V8_A4 descent |
| Middle | V7_B1 | V7_B2 | V7_B3 | V7_B4 |
| Front | Boulder Hill | V5 right turn | second V7_B1, turned a quarter turn left | Log Crossing + Rock Garden |

## Base

![Base plan](base/base-plan.png)

The frames screw to one board, so they need no connectors between them. The tiles sit in the frames by their own weight.

1. Cut 1/2 in plywood to 30 x 24 in.
2. Print **one** `Base_4x4_Screw.stl` first to test fit; the planned full board uses 12 frames, pending the structural anchor prototype. It has four countersunk holes that keep the screw heads below the tiles.
3. Lay out the frames with a `Trail_2x2` tile seated across each joint to line them up, then screw them down.
4. **Hold before drilling tunnel holes or printing all 12 frames.** For the modular build, develop reusable structural anchor points integrated with reinforced Gridfinity frames or a detachable anchor subplate. See [GF-03A](docs/DESIGN_RULES.md#modular-structural-anchoring-gf-03a). The four T-nuts shown in the diagram are the legacy fixed-position installation, not the intended modular solution.

### Hardware

| Item | Quantity | Use |
|---|---|---|
| #4 x 1/2 in flat head wood screw | 48 | Frames to board |
| M4 threaded rod, about 125 mm | 4 | Tunnel roof; length and reusable anchor interface TBD |
| M4 T-nut | 4 | Legacy fixed-position option only; hold purchase for modular version |
| M4 nut and washer | 4 | Top of each rod |
| M4 x 20 button head screw, washer and nut | 3 | Bridge to roof |
| M4 x 16 button head screw and washer | 3 | Bridge to A4 |
| M4 heat-set insert | 3 | In A4. The holes are 5.1 mm and may need opening up to suit the insert. |

Lengths are worked out from the models, so check them against the printed parts before cutting.

## Printing

PLA or PETG, 0.2 mm layers, 3 walls, 8 to 12% infill. Use more walls on the bridge, roof and posts. Print at 100% scale.

## Credit

The grid is [Gridfinity](https://www.printables.com/model/417152-gridfinity-specification) by Zack Freedman.
