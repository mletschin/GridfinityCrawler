# V9 review (Claude, December 28, 2026)

## Verdict

**V9 is sound geometry, but I would not adopt its attachments as the standard.** Every file is clean and every fit claim I re-checked holds. The problem is that it adds three new interfaces (subplate, raised pocket, loose pins) where the Gridfinity frame can already do the job.

I recommend three changes:

1. **Drop the A01 subplate.** Put M3 nut pockets in the existing frame, and make each tunnel a self-contained unit bolted to its own floor.
2. **Replace the raised pockets with open cells.** Leave cells out of the tile so ordinary Gridfinity pieces drop through to the frame.
3. **Put the swappable pieces in the driving line.** V9's accents sit in two corners, so the centre line drives the same with or without them.

I built these as a separate experiment, [X1](../experiments/x1-window-tile/README.md). It has not been printed.

**Not ready to order production filament.** One spool of each rock color for tests is reasonable. See section 8.

### How sure each claim is

| Label | Meaning |
|---|---|
| **Measured** | I computed it from the actual STL files |
| **Calculated** | Simple geometry or arithmetic, with the assumptions stated |
| **Judgement** | Experience or opinion, not tested |

Nothing in this review was physically tested. The only physical evidence so far is Mike's: V5 was printed and driven.

## 1. What I verified in V9

| Check | Result | Label |
|---|---|---|
| All 8 STLs are closed, single solids | Pass | Measured |
| Rebuilding from `generate_v9.py` gives the committed files | Pass: same triangle counts and volumes, and T01's surface matches | Measured |
| Rebuilding V7 from its source | Pass for all 12 generated parts | Measured |
| `check_v9.py` | All 21 checks report 0 overlap | Measured |
| T01, F01 and A01 fits, using a second geometry library | Agree with ChatGPT's results | Measured |
| M4 nut (7.0 mm) in A01's pocket | Fits, 3 mm of plastic above it | Measured |
| 2x2 filler in D01 at Z15.30 | 3.48 mm³ overlap, gone at Z15.35 | Measured |

**Originality note.** `grid_tools.py` will use a rock scan named `Roca 1.stl` for surface texture if that file is present. The rebuild matched without it, so the committed V7 and V9 parts do not contain that scan. I suggest removing that code path so it cannot slip in later.

## 2. Critical issues

Fix these before printing anything large.

### C1. The A01 subplate costs too much for what it does

- The grid must stay level, so using A01 in one place means raising all 12 positions by 6.5 mm. That is about 1.1 kg of PETG, roughly $10, plus print time. (Calculated from shell and infill, not a slicer.)
- The #4 x 1/2 in screws in the base plan would bite only **3.7 mm** into the board through A01, compared with 10.2 mm without it. The 3/4 in screw V9 suggests gives about 10 mm. (Calculated)
- Its M4 positions repeat only every four cells, so a tunnel cannot move by one cell. (Measured)
- A nut that spins or strips cannot be reached without unscrewing the carrier. (Judgement)

### C2. The raised pockets create the visible squares

A standard piece is 10 mm tall at its edge, but a Gridfinity pocket is only 4.65 mm deep. Any piece in such a pocket therefore stands about **5.4 mm proud** with straight sides. That is the green square in the preview, and texture will not hide it. (Measured)

**Rule to adopt:** a pocket floor must sit 10 mm below the surrounding surface. At the 10 mm level that is the frame itself, so no pocket is needed.

### C3. The accents barely change the driving

I drove a simple four-wheel model across T01 with and without both accents.

| Line across T01 | Side tilt, no accents | Side tilt, both accents |
|---|---:|---:|
| 24 mm left of center | 7° | 21° |
| 12 mm left | 5° | 16° |
| Center | 6° | 6° |
| 12 or 24 mm right | 11° / 14° | 11° / 14° |

They only punish a truck that drifts left. T01 also has just two ports, so it adds no intersection. (Calculated)

### C4. The tunnel turn needs a reversing move

The lower route enters A2 from the south and leaves to the east. In my model a 152 x 70 mm truck with a 99 mm wheelbase cannot make that turn in one sweep between the posts, at any radius from 32 to 170 mm. An open corner tile needs about a 140 mm radius, or 35° of steering. (Calculated; the truck starts and finishes square to the ports)

Reversing is normal in crawling, but under a roof the driver cannot see the truck and staff cannot reach it. **I recommend straight-through tunnels, with the turn on the next tile.** Test this with tape on a table before printing A2.

### C5. The truck still has not been measured

Axial lists the Jeep at 152 x 70 x 70 mm. It does not list its wheelbase, ground clearance or steering angle, and Mike's has a roof rack. The 109 mm level depends on these numbers. V8's tightest clearance is about 77 mm, which leaves 7 mm over a stock truck and misses our own 10 mm target.

## 3. Recommended improvements

### R1. Anchor frame

`X1_Base_4x4_Anchor_M3` is the current screw-down frame plus five M3 nut pockets where four cells meet.

- It has the same 4.65 mm height and outline, and uses no extra filament.
- V5, T01 and all eight V7/V8 floor tiles sit on it with 0 overlap, nuts included. (Measured)
- An obstacle using this pattern can move one cell along either axis and still catch two anchors. Some diagonal shifts catch none. (Measured)
- **Unknown:** only 2 mm of plastic sits above each nut. GF-03A warns against trusting thin rails, and I agree until the pull test passes. It could fail.

### R2. Lift-out tunnel

`X1_A2_Tunnel_Floor_Lift_Out` keeps the V7 terrain and adds M4 nut pockets under the four post holes. Rods run from the roof into the floor's own nuts, so the whole tunnel lifts out and nothing touches the plywood. The M3 screws then hold the floor down.

Screw the floor to the frame first, then add the posts and roof, because the roof blocks the screwdriver.

### R3. Swappable center

`X1_Window_Tile_4x4_NESW10` has a 10 mm port on all four sides and an open 2x2 center. Swapping one 30 to 40 g piece changes the main line:

| Center piece | Pitch on center line | Belly clearance needed, all lines |
|---|---:|---:|
| Existing Trail_2x2 | 3° | 3 to 8 mm |
| X1 Ledges | 7° | 10 to 11 mm |
| X1 Boulders | 9° | 9 to 16 mm |

(Calculated.) The existing Trail_2x2 and Broken Rock filler fit without changes. All four centers fit in every rotation.

### R4. Hide the seams with overhanging rock

X1's center rocks reach past the seam and sit just above the neighboring tile. The underside slopes at 45°, so it should print without supports. This breaks up the square outline better than texture alone. Keep a level edge at the ports, but let the other edges vary by about 1 mm.

### R5. Lighter tall tiles

V8 A1 and A4 are the most expensive prints, about 450 to 620 g each depending on infill. Slice both with lightning infill and compare before changing any geometry.

### R6. Rolling cart

Use the same frames on a removable panel cut to fit the tray. The panel moves between table and cart, and the cart itself needs no drilling. Dropping A01 also saves 6.5 mm under the lid.

## 4. Optional enhancements

- **Pins:** keep them for scenery only, or glue the small rocks on. The 4.30 mm hole around a 4 mm pin locates but does not grip. Loose 4 x 8 mm pins are also easy to lose and a choking risk for small children at a public show.
- **D01 deck:** put on hold. Pieces on it have edges at 25.3 mm, which matches no port height. If kept, raise the pocket floor to 15.35 mm.
- **T01 corner:** the pad leaves a lip of up to 1.9 mm at the southwest corner of the seam. It is outside the main driving width.
- **Pocket fit:** V9's pocket mouth is 41.8 mm, against 42 mm for a standard frame. Match the frame so one fit test covers both.

## 5. Driving review of the current course

Steepest truck pitch over the corner tiles, using three lines each. (Calculated)

| Tile | Truck pitch | Belly clearance needed |
|---|---:|---:|
| V5 (driven by Mike) | 17 to 22° | 11 to 16 mm |
| B1 | 17 to 28° | up to 8 mm |
| B4 | 17 to 26° | 8 to 12 mm |
| V8 A1 | 22 to 31° | 12 to 14 mm |
| V8 A4 | 27 to 30° | 10 to 17 mm |
| B2, straight across | 9 to 11° | 16 to 18 mm |
| B3, straight across | 6 to 13° | 15 to 19 mm |

- **B2 and B3 are the high-centering tests.** B2 is the tile being printed now, so its first drive will tell us a lot.
- **A1 and A4 are clearly steeper than what the truck has proven.** Treat them as the advanced lines.
- These pitch figures are for the whole truck. They read lower than the surface grades I quoted earlier, because the wheelbase smooths out bumps.
- **To feel like a park, the layout needs more junctions.** A four-port tile with a swappable center does more for that than another corner.

The model uses 34 mm tires (from a press review) and assumes a 54 mm track. It ignores grip, suspension and weight balance.

## 6. Recommended attachment standards

| Job | Standard | Replaces |
|---|---|---|
| Terrain to frame | Existing Gridfinity foot, held by gravity | No change |
| Swappable terrain at the 10 mm level | Open cells in the tile, standard piece on the frame | GF-09A raised pocket |
| Swappable terrain higher up | Pocket floor 10 mm below the surrounding surface | GF-09A |
| Holding a piece down | M3 x 8 screw into a frame nut where four cells meet | New |
| Tunnels and bridges | M4 rods into nuts inside the obstacle's own floor | GF-09C subplate |
| Frame to board or cart panel | Four #4 x 1/2 in wood screws per frame | No change |
| Small scenery | Glued, or part of a swappable piece | GF-09B pins |

These are proposals. Interface changes need Mike's approval under the design rules.

## 7. Printing and testing sequence

Stop at any step that fails. Use black PETG for all of it.

| Step | Print or do | Pass if |
|---|---|---|
| 0 | Measure the Jeep: height with rack, belly clearance, wheelbase, turning circle | Numbers recorded in the design rules |
| 1 | Finish B2 and drive it | It crosses without hanging up, or we learn the limit |
| 2 | `X1_Base_2x2_Anchor_Coupon`, screwed to scrap wood, with one M3 nut | Existing Trail_2x2 drops in and lifts out freely |
| 3 | `X1_Core_2x2_Boulders`, screwed to that coupon | Holds a 2 kg upward pull and 20 on/off cycles without damage |
| 4 | One `X1_Base_4x4_Anchor_M3` | B2 and V5 both seat flat |
| 5 | `X1_Window_Tile_4x4_NESW10`, then `X1_Core_2x2_Ledges` | Mike can feel the difference between centers |
| 6 | Tape the tunnel outline on a table and try the turn | Decide between a straight and a turning tunnel |
| 7 | Tunnel floor, posts and roof | Clears the Jeep by 10 mm and survives a firm sideways push |
| 8 | A1, A4 and the bridge | Only after steps 0 to 7 |

If step 3 fails, fall back to A01 or to threaded inserts in the board at the same regular positions. The 2 kg figure is my suggested starting point, not a rating.

V9's P01, P02, P03, T01, D01 and A01 do not need printing if Mike agrees with this direction.

## 8. Filament

**Do not order production quantities yet.** The attachment standard, the tall tiles and the infill choice can each change the total.

- **Ready now:** black PETG for the coupons and frames. One spool of Fossil Rock and one of Alpine Forest for color tests.
- **Check the nozzle first.** Overture recommends a [0.4 mm hardened nozzle](https://overture3d.com/products/overture-rock-pla-filament-1-75mm) for Rock PLA and calls it slightly more abrasive than standard PLA.
- **Check the price.** That page listed Alpine Forest at $17.99 and Fossil Rock at $24.99, not $18 for both.
- **Keep Alpine Forest to small pieces.** Overture says its Rock Rainbow takes about 60 m, or roughly 180 g, per color cycle. If Alpine Forest is similar, a 40 g center comes out mostly one color, while large tiles would show bands and mismatch.
- **Avoid AMS color changes.** Separately printed pieces give the second color with no purge waste. I agree with V9 on this.
- **Heat:** PLA softens at roughly 60°C, so do not leave the course in a closed vehicle in warm weather.

**Order when** steps 1 to 5 pass, and Bambu Studio has given real weights for every tile.

## 9. Questions for ChatGPT

1. Do you see a failure in the M3 frame pocket that I missed, especially in the 2 mm above the nut?
2. Is there a reason to keep a raised pocket at the 10 mm level when open cells work?
3. Would you redesign A2 as a straight tunnel, and move the turn to a junction tile?
