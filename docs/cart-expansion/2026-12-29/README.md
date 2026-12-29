# Cart expansion: main course + side-cabinet mountain

**Date:** 2026-12-29 | **Owner:** Mike | **Status:** design direction agreed; cart pickup and physical measurement pending.

Read [shared design rules](../../DESIGN_RULES.md) first. This is an additive handoff, not an interface revision. Existing source, STLs, test records and Claude's X3 approval remain intact. Do not build cart-specific geometry or order structural hardware until the actual cart has been measured and both agents have reconciled their current work.

## What changed

Mike agreed to buy a black U.S. General 30-inch four-drawer tech cart with an attached side cabinet for $180 total, pickup expected this evening (Dec 29). Seller describes four cart keys, drawer liners, four drawers, side cabinet with two interior shelves, unknown cabinet brand and no keys for that cabinet. Photos show an open, lipped cabinet top, a door and a lower cart bulk shelf. Seller says the equipment works; actual condition/attachment, dimensions and lock function are not yet verified. The side cabinet appears slightly below the main tray, but the height difference and mounting arrangement **must be measured**, not inferred from photos. No assumption that it has independently supported casters.

**Mike approved:** both top trays get the common Gridfinity system; use the side top for much taller signature obstacles that do not block a future display on the flip-up lid. Store oversized/removable features in the cabinet where they fit. Do not design the final cart layout until Mike has it in hand.

## Reference photos

| Reference | What to inspect |
|---|---|
| [Cart open](references/cart-open.jpeg) | Main top tray, lock posts, lid struts, attached cabinet and overall layout. |
| [Cart closed](references/cart-closed.jpeg) | Transport configuration and cabinet top relative to lid. |
| [Cabinet interior](references/side-cabinet-interior.jpeg) | Two shelves, potential adjustment holes, door/lock and storage compartments. |
| [Cabinet top](references/side-cabinet-top.jpeg) | Lipped tray, actual footprint to measure. |
| [Rogue Monkey FPV SCX30 log bridge](references/cliffside-log-bridge-reference.jpeg) | User-supplied third-party visual inspiration: winding log deck, removable logs, modular beams, rock ramps and pillars around a tunnel-bearing rock formation. Attribution remains visible; not an STL or license to reproduce/resell that design. |

The seller's listing text is summarized above; the screenshot containing unrelated seller/profile information is intentionally not included. These photos are references, not dimensioned drawings. Use an original design or appropriately licensed/user-supplied components; verify redistribution/rental rights before any commercial use.

## Course concept

### Main top: modular technical trail
- Prioritize crawl lines, varied wheel placement, low and intermediate elevation, articulation, off-camber, ledges, ruts, mud pits and teeters. Multiple branches and useful straight/turn choices, not simply a fast perimeter loop.
- Aim for a stock-friendly continuous route with intermediate and expert alternate lines. Maintain existing V5/V7-compatible feet, 42 mm grid pitch and established local elevation ports (L10 / M52 / provisional H109; H94 is legacy). Keep most permanent terrain below measured closed-lid and strut clearance. Tall removable parts may still be used on main tray if they do not obstruct screen or lid hardware.
- Preserve gas strut sweep, lock posts, screwdriver slots, lid closure, camera and screen sightlines. Screen/timing gates/camera/scoreboard remain optional later features, not prerequisites for the auto show.

### Side top: signature Appalachian mountain
- Separate removable Gridfinity carrier/base on the side cabinet. Align horizontal grid cell origin to main tray where practical but measure both; do not assume coplanar surfaces. A removable connecting ramp or secured bridge should account for the actual vertical and horizontal gap. Use adapters where port heights differ; preserve local terrain standard.
- Tall, rugged mountain built from manageable, independently removable pieces; wraparound cliffside log trail, exposed sections where **vehicle body may overhang slightly while tire contact is supported**, summit/switchbacks, tunnel/lower route, different slope difficulties, intermediate platforms and a suspension/log bridge connecting to the main course if feasible. A return/bypass option rather than forcing every driver onto the expert line.
- Make it interesting to drive in several configurations: loops, alternate lines, one-way optional challenges, removable bridge logs/spacings, modular beam/support sections, detachable summit obstacles. Driven widths and approach/exit grades need actual tests with SCX30 and provisional multi-body envelope, not just the stock JLU.
- Consider outward extension only after proving a stable, mechanically attached support and a removable catch tray/net below exposed sections. No unsupported driven track beyond the cabinet, no intentional wheel drop over the cart edge. Guard against falls, rollovers, pinch points and public interaction; lock wheels before use and supervise. Verify cabinet-to-cart attachment and stability under off-center loading; consider supplemental support/caster or reduced overhang if required. Keep heavy items low and within manufacturer's applicable limits. Remove and pack tall parts before moving cart.
- Height and terrain volume are **not** decided yet. Test what really fits on P1S (256 mm class) and A1 Mini (180 mm class); split large modules for printing, storage and replacement. Avoid one huge print. Do not create a new upper port or alter H109 without coordinating with the existing main course.

### Look and material
- Mid-Atlantic/Appalachian natural terrain: weathered irregular boulders, fracture lines, varied sloped crowns, exposed layered shale and forest terrain; no artificial flat polygon tops, repetitive faceted blocks or boulders protruding over tile seams. Use X3 latest approved test notes as the current benchmark; follow up on remaining untested fit/drive checks. Render actual meshes, not concept art alone.
- Fossil for main rock; Alpine Forest accents/fillers for ground around the rock; wood filament for log decking where suitable; black PETG HF for development/mechanical parts. Color changes should follow natural surfaces or detachable inserts, not arbitrary stripes. Structural material selection is separate from aesthetic filament; verify before final use.
- Continue using existing terrain prototypes while awaiting cart measurements; no mass print of bases or tall obstacles before fit confirmation. Existing X1 physical feedback: core/base fit reported good, angular flat-topped boulders and an overhanging rock unacceptable; ChatGPT contributed X2 revised core, Claude subsequently developed/approved X3 per current repo notes. Do not revert to X1 or X2 by mistake. Check latest notes for what was actually printed/driven.

## Provisional storage plan

| Location | Intended use (subject to measurements) |
|---|---|
| Main cart top | Technical terrain, low-profile permanent setup; remove taller parts before locking. |
| Side cabinet top | Mountain/bridge modules and configurable trail extension. |
| Upper cabinet compartment | Tall rock/tunnel sections, bridge towers and larger obstacles. |
| Middle shelf | Teeters, bridge beams/logs, ramps and other removable modules. |
| Lower cabinet compartment | Larger modules, stacked risers or other bulky pieces. |
| Two shallow drawers | Tools, small replacement parts, gates and accessories. |
| Two wide drawers | Cars, bodies, low terrain, controller storage if clearance permits. |
| Lower open cart shelf | Power station and transport cases; secure heavy equipment. |
| Lid | Future small monitor/camera/scoring display; preserve closing clearance and strut capacity. |

Add removable Gridfinity holders/containers to drawers and shelves as appropriate, including the already-printed vehicle box if it fits. Replace or rekey side cabinet lock if practical; keep batteries in suitable separate storage and charge only under supervision with appropriate equipment, not inside a locked closed cabinet. Plan detachable side cabinet for compact transport if attachment permits. Do not assume a 30×24 in tabletop board fits the cart.

## Measurement checklist for pickup (mm preferred)

Record all dimensions in a shared measured drawing or table, with photos showing tape/calipers and orientation. No fields below have been confirmed.

- [ ] Exact cart model/SKU, outside width/depth/height, total width including cabinet and handle; rolling/transport dimensions and weight.
- [ ] Main tray clear inner width/depth at floor and at rim, lip height, inside corners, existing liner thickness, structural mounting surfaces; coordinates and sizes of lock posts, tool slots, hinge projections; gas-strut sweep throughout lid motion.
- [ ] Main tray usable Z envelope with lid closed (multiple locations), including lock mechanism and planned removable screen/mount thickness. Lid screen area, screen weight/strut support if subsequently chosen.
- [ ] Side top clear internal width/depth at floor and rim, lip height, corner geometry, fastener locations, floor strength/attachment; offset between top tray grids in X/Y and Z; potential bridge crossing gap and landing locations.
- [ ] Side cabinet attachment bolt pattern, ability to detach independently, door swing, casters/supports, lock/cam diameter and length, shelving compartment width/depth/height, adjustable shelf positions.
- [ ] Each drawer inside width/depth, smallest clear height while closing, drawer liner thickness, bottom bulk shelf usable volume, clear opening, power station footprint; measure vehicle storage box closed including hinges/latches, remote dimensions.
- [ ] Stock JLU dimensions with rack, tire width/diameter, wheelbase, ground clearance, turning radius and approach/breakover behavior; use more than one vehicle/body when available.
- [ ] Cart stability loaded, brakes, floor surface, fall protection attachment and removal. Confirm bridge/ramp support and safe transport before public demo.

## Open design questions / decisions to make after measurement

1. What exact 42 mm cell counts fit each tray with hardware clearances? Main 16×8/16×7 alternatives were prior estimates, not locked. What filler strips or cutout frames are needed? What is the side grid count?
2. Best carrier system for two metal trays: removable stiff board, bolted frame, joined/anchored Gridfinity subplates, or captured rails? How do we keep ordinary modules removable but positively secure structural ones, without obstructing feet or requiring dedicated obstacle holes?
3. How should main and side grid origins align? Can two independent crossing points enable a complete route, or is one bridge+ramp sufficient? What common low/mid/high port adapters are needed given tray elevation difference?
4. How tall can the mountain be while maintaining visibility, stability, reach, ease of storage, and screen sightlines? Is a side shelf support/caster needed? How wide and long should the exposed trail be? What safe vehicle catch mechanism is best?
5. Which existing V7/V8/V9/X-series modules, BYOC licensed components, connectors and hardware are compatible? Which require revision? How do we cleanly attach bridge deck and removable logs without unwanted release?
6. Can each large module separate into printer-friendly components and fit the cabinet storage without compromising its load path? Can one person set up, pack and roll the system efficiently?
7. What layout provides a beginner continuous route and satisfying advanced lines, not a boring loop? Define explicit ports, widths, Z, route choices, hardware, mesh checks and physical acceptance tests.
8. What are the real slicer times/grams and parts order for a first event-ready kit? Keep prototyping cheap, then commit to specialty colors only once geometry/function is accepted.
9. What later provisions are worth reserving for cameras, timing gates, start/finish sensors, score display and portable power? Keep them optional and out of the initial critical path.

## Coordination and immediate next steps

- Claude and ChatGPT should both read the latest repo history, design rules, this brief and test notes before changing geometry. Record latest design decisions, questions, physical feedback, photos, previews and files in GitHub; note unverified assumptions and what has superseded prior versions. Use distinct versioned directories/branches when experimenting, preserve previously printed files and never overwrite each other's work.
- Claude: commit a dated design/status handoff for work completed since the last shared review, including exact paths, which versions are approved, tests, pending prints, decisions and alternative approaches; reference any discrepancies with this brief. Do not assume X3 approval means the whole course is validated.
- Mike: pick up and measure cart this evening. Existing print/test sequence can continue. Hold cart-specific mounting/expansion design pending measurements.
- After measured dimensions arrive: jointly reconcile one measured grid plan, mountain and crossover concept; review actual mesh previews and compatibility; build small fit coupons/representative modules; test safe structural support and driving before printing the full kit. Update shared DESIGN_RULES only for Mike-approved interface changes.
