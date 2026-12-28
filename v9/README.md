# V9 modular scenery and structural anchor review kit

**2026-12-28 | Review prototype, not a replacement for V8.** Eight original printable STLs, source and mesh preview. Black PETG HF is the test material. Do not order or commit to production rock filament or a full baseplate run until the attachment tests and Mike/Claude review are complete.

![Actual mesh preview](V9_Actual_Mesh_Preview.png)

Preview left: T01 plus the 1×1 Gridfinity accent and two-pin rock. Center: raised D01 deck with an installed accent and another lifted to show the socket. Right: structural subplate (sits BELOW Claude's existing 4×4 screw frame). Front: pin cluster, two pins and tolerance coupon. Color is illustrative, not simulated Overture gradient. The straight trail is a new low-level test module, not a complete V9 route.

## Files
| STL | Purpose and dimensions (mm) |
|---|---|
| V9_T01_Low_Rock_Trail_NS10_4x4 | 167.5 × 167.5 × 27.8; N/S L10 ports, one local 1×1 socket and one pin shelf |
| V9_D01_Raised_Deck_3x3_Top_2x2 | 125.5 × 125.5 × 20; 3×3 bottom, centered 2×2 top socket bank at 42 pitch; experimental accessory carrier, NOT a standard H109 drive module |
| V9_F01_Gridfinity_Shale_1x1 | 41.5 × 41.5 × 23.26; existing standard-foot style |
| V9_F02_Pin_Rock_Cluster | 30 × 28 × 17.7; flat-printing removable accent with two underside holes |
| V9_P01_Pin_Fit_Coupon_4p15_4p30_4p45 | 60 × 24 × 7; hole diameters left to right, from smallest to largest |
| V9_P02_Locating_Pin_4x8_Print2 | 4 × 8 nominal pin, chamfered, print two for F02; nominal fit not yet calibrated |
| V9_P03_Gridfinity_Pocket_Fit_Coupon | 52 × 52 × 15; same socket as T01, flat bottom, inexpensive fit check |
| V9_A01_Anchor_Subplate_4x4_M4 | 168 × 168 × 6.5; mechanically retained M4 nut pockets beneath ordinary screw frame |

## Attachment standards (proposed)
- **GF-09A**: 42 mm existing pitch; receiving socket profile 36.3 mm bottom, 37.7 mm intermediate, 41.8 mm mouth, 4.65 mm depth, top corner radius 3.9 mm. T01 pocket center (26,26) mm relative to its SW mesh corner, intentionally local offset for perimeter wall; accent bottom Z10.35. Deck four pocket axes (41.75,41.75), (41.75,83.75), (83.75,41.75), (83.75,83.75); floor Z15.30. Actual multi-cell insert seats on deck rim at about Z15.37 (0.07 mm above cavity bottom); verify physical tolerance. 1×1, 1×2 and 2×2 standard-foot parts can be tested there, but don't imply all variants are tested.
- **GF-09B**: two 4 mm diameter removable pins, 14 mm center spacing, 8 mm long. T01 shelf nominal Z16; pin sockets centered (19,141.5) and (33,141.5), nominal bore 4.30 mm. F02 matching underside holes; flat print, no hanging peg supports. The digital assembly used 0.25 mm separation between rock and shelf for an interference check; seat physically and adjust pin lengths/fit if needed. These are scenery attachments, not bridge anchors. Plain PETG pins are preferable to brittle rock PLA pins. Coupon tests 4.15/4.30/4.45 mm holes.
- **GF-09C**: new A01 carrier sits on board, Claude's existing 4×4 screw frame sits on carrier, terrain sits in frame. Wood screw passages remain ±42, ±42 mm. Four M4 threaded nut pockets centered ±67.75,±67.75 mm matching existing V8 floor and posts, with 7.4 mm across-flat hex recess from underside to Z3.5 and 4.5 mm rod bores. Standard M4 steel hex nuts inserted from underside, captive once mounted to carrier backing; verify actual nuts before assembly. Rods from above engage nuts without penetrating plywood. Use identical anchor-ready positions throughout board OR matching 6.5 mm spacer frames in nonstructural positions; in both cases grid planes must stay coplanar. Existing screw holes remain separate from M4 structural anchors. For a 1/2 in plywood board, trial longer flat-head screws after verifying actual seated head depth and penetration (e.g. #4 × 3/4 in, not guaranteed). All structural assemblies require physical pull/lateral and bridge load testing, no rating assumed. Placement repeatability currently at aligned 4×4 locations, not arbitrary 1-cell shifts. For cart use, retain the carrier mechanically, avoid lid/strut conflicts, and account for extra 6.5 mm rise.
- **GF-09D**: primary continuous drive surface Fossil Rock, local removable small accents Alpine Forest, black PETG mechanical pieces. Alpine Forest is a repeating filament gradient and adjacent parts' hue cannot be guaranteed. Do not add colored bands across the whole tile or change colors repeatedly with AMS just for scenery. Do not order final filament until physical fit and appearance approved.

## Print order
1. P01, two P02 pins, and P03 + F01 (black PETG HF, existing tuned P1S 0.4mm profile, 0.2 mm layers, 3 walls). Check pin fit and pocket seating repeatedly with no force. P01 holes from 4.15 to 4.45; P02 nominal 4 mm. A snug, removable fit is ideal. Test F02 underside fit.
2. Existing Base_4x4_Screw plus already printed V5 and V7 B2. Test seating. T01 is only a follow-up once the small coupons pass; drive it with and without accents, check tire clearance. Do not need to print D01 or A01 until concept review.
3. Test D01 with existing 1×1 or 2×2 fillers. A01 with four actual M4 nuts, existing screw frame, V8 floor, and measured vehicle/tunnel hardware. Check flatness, screw clearance and anchor load retention. Do not yet print all carriers or elevated terrain.
4. After review, propagate approved standardized pockets and selected pin locations into new variants of V8 terrain (especially non-driving shoulders), preserve previous files, render a valid full layout and confirm required material and print time in Bambu Studio. Do not switch the entire kit to production filament yet.

## Digital verification
Blender mesh checks: all eight each have one closed component, zero non-manifold edges, positive volumes. Exported STL recheck on first seven: zero bad edges or duplicate-vertex triangles at 5 decimal rounding. A01 / existing frame, T01 / frame, F01 / T01 / D01 / coupon, F02 at 0.25mm lift / T01, 4mm peg and sockets, previous 2×2 filler / D01 (at Z15.37), plus four nominal 4mm rod cylinders at each anchor axis through carrier/frame/V7 A2 floor each: zero calculated intersection volume. Exact coplanar seating of multi-cell filler initially showed 3.48 mm³ overlap at Z15.30; 0.07 mm lift clears it. These are static nominal digital checks only. No physical print, retention, road test, insertion tolerance, roof clearance or weight rating claimed. A01 adds height; the actual Jeep's roof rack remains unmeasured.

Review questions for Claude: inspect socket lip and multi-cell seating, evaluate pin wear and pin length tolerances, check nut capture/washer/wood-screw load path and ability to swap the whole tunnel assembly between standardized locations, confirm whether the extra subplate height is acceptable in the cart, suggest ways to blend the visible rectangular insert/pad seams into the Appalachian terrain without obstructing port and wheel clearance. Compare STL and source; a rendered image alone is not CAD evidence.

Run with Blender: `blender -b -P v9/source/generate_v9.py` (uses existing V7 grid_tools file); `blender -b -P v9/source/check_v9.py`; `blender -b -P v9/source/render_v9.py`. Render shows actual STL geometry. Environment variables V9_STLS, V9_FRAME, V9_FLOOR support alternate paths. 
