# Gridfinity Crawler — design rules and shared specification

**Status:** living project specification, December 28, 2026. Maintained jointly by Mike, ChatGPT and Claude. Changes to interface dimensions or release status require Mike's approval; proposed values and untested assumptions are not established facts.

## 1. Product intent

- Build a genuinely enjoyable, configurable 1:30 rock crawling park for the Axial SCX30, with the stock Jeep JLU as the initial reference vehicle. Hobby enjoyment and the Auto Show/Adventure Now Expo demonstration come first; a future rental system should not constrain the current design.
- Prioritize wheel placement, suspension articulation, line selection, climbs, descents, off-camber terrain, ledges, ruts, teeters, tunnels and bridges. Avoid a flat oval, smooth roadway or scenery-only diorama.
- Combine a continuous main route, alternate lines and a lower/elevated route network; provide reversible or branching modules where practical. A straight-through line combined with a left/right exit makes a tile more useful than a forced turn. Some linear obstacles (bridge, mud pit, teeter) can be exceptions. Do not assume every module has an exit on every side.
- Target approximately 40% beginner, 40% intermediate and 20% advanced modules/lines as a design guideline, not a fixed inventory. The stock rig should be capable of at least one complete route; upgrades should unlock harder lines. V5 easy right is the first physical benchmark: Mike, a new crawler driver, found it reasonably challenging and drove it successfully.

## 2. Mechanical interface (GF-01)

- Units: mm, 100% print scale. Use the existing V5/V7-compatible Gridfinity foot profile and 42 mm X/Y pitch. Tile body nominal outer size = 42 × cell count − 0.5 mm. Do not rescale to make a tile fit.
- Preferred terrain footprint 4×4 (167.5 × 167.5); 4×3, 3×4, 2×4, 2×2, 1×2, 1×1, and narrow custom multiples are useful around gaps. Larger modules may span multiple cells and must be split for the printer as needed.
- Coordinate convention: +X east/right, +Y north/rear in assembly plan; list intended rotations and port directions. Specify nominal port centerline and clear driving width. For compatibility between even- and odd-width tiles, address centerline offset rather than assuming a match.
- Same-height seams should be smooth and level across the usable travel width, preferably with no intentional step; test the full width, not just a single sampled point. Target ≥100 mm usable driving width where practical (measure stock and wider vehicles); small fillers are not full-width vehicle routes.
- Preserve the existing V5/V7 fit-test profile. Base grid must be physically tested with at least two adjacent tiles and appropriate retention. Gridfinity gravity/magnets alone are not structural fasteners for elevated or tensioned moving obstacles. Use mechanically anchored backing where needed.
- Ground-level terrain and filler modules lift out individually. Reserve taller removable parts for storage and lid closure. Avoid blocking the cart hinges, lock posts, screwdriver slots and gas-strut sweep.

## 3. Elevations and route ports (GF-02)

All below are absolute nominal driving-surface Z measured from the bottom of a tile's Gridfinity feet, not the height of the cart or baseplate.

| Port class | Current nominal Z | Meaning |
|---|---:|---|
| L | 10 mm | Lower / base road |
| M | 52 mm | Intermediate route |
| H | 109 mm | V8 upper route: provisional revised working standard |
| H94 | 94 mm | Legacy V7 upper route only; not interchangeable with V8 H |

- 42 mm is the horizontal grid pitch and the established low-to-mid rise, not a compulsory vertical pitch for every level. V8 mid-to-high rise is 57 mm. V7 high 94 was too low for likely stock JLU clearance; the older V2 136 mm roof is historical, not a standard V8 interface.
- Main V8 high loop uses A1 (S52/E109), A2 roof raised by four 85 mm posts, A3 span and A4 (W109/S52). Retain matching V7 lower tiles. Do not mix V7 high approaches or 70 mm posts with the V8 high route.
- On bridge landings distinguish drive-surface height from recessed seat height. V8 nominal rigid bridge seat 99 mm + 10 mm deck = 109 mm. Original BYOC flexible mesh has different thickness and sag; verify transition and deflection in assembly.
- Straight and turn modules may have same-level through paths, L→M, M→H, or vice versa. Explicitly document exit Z, location, width and direction in the manifest and filenames. Grade transitions must be eased enough to avoid high centering. Don't invent a new interface elevation to make a single obstacle work.
- Optional upper Gridfinity socket decks/riser fillers can be added where supported; distinguish a true socket plane from an ordinary flat roof. Existing V8 roof is **not** a Gridfinity receiving surface. A low-port filler atop an independently supported raised grid must be placed so its assembled travel Z aligns with the intended route. Avoid impractically tall standalone 1×1 towers.

## 4. Tunnel, bridge, teeter and structure (GF-03)

- Measure the actual JLU's maximum width, length, wheelbase, roof-rack height and tire size before finalizing. Test clearance along the entire swept body during turns, inclines, articulation and under loaded bridge sag, not just vertical static bounds.
- V7 approximate tightest clearance was 62 mm; V8 adds 15 mm to the upper route and raises the nominal minimum to approximately 77 mm per Claude's analysis. Manufacturer vehicle-height figure noted in README is 70 mm; Mike's loaded roof rack can increase it. Treat clearance as unresolved until measured and physically driven. Aim for at least 10 mm margin above the measured swept envelope where practical (proposed design target).
- Retain original BYOC articulated mesh via compatible adapter rather than duplicating it. Make bridge ends positively retained, supported and mechanically anchored; use original fastener geometry only after checking hole pattern/fit, washers and sag. Rigid bridge is a stable test alternative. No suspended spans supported only by magnetic Gridfinity retention.
- Teeter has a captured shaft, end retainers and travel stops. Before event use verify pinch protection, load capacity, vehicle fall protection, stable cart with wheels locked, supervision and safe operation. Remove tall parts before transport/lid closure.
- Outside entry/exit ramps and side-shelf or cart-to-cart connectors are future modules. Use a positively secured landing and supported span, never an unsupported gap or unlocked movable cart.

### Modular structural anchoring (GF-03A)

**Design direction agreed December 28, 2026; hardware geometry is still a prototype requirement.** A tabletop board may permanently fasten the Gridfinity frames, but must not dedicate a position to the tunnel, bridge or future elevated obstacle. The V8 board-specific T-nut holes are a legacy fixed-position option, not the default for the modular course.

- Separate frame-to-carrier fasteners (the existing four countersunk wood screws per 4×4) from obstacle-to-frame structural fasteners (proposed reusable M4 machine threads).
- Develop a reinforced anchor-ready 4×4 frame or captive-nut subplate with positive metal-thread retention and an adequate load path to the carrier. Keep its top mating surface at the same height and its grid pitch at 42 mm; inactive anchor points must not obstruct existing terrain feet. A 4.65 mm open frame is not, by itself, a sufficient threaded structural mount. Do not simply heat-set inserts into the existing thin rails.
- Prefer a repeatable anchor pattern for every 4×4 structural position, with removable bolts and no obstacle-specific drilling through the board. A detachable, mechanically secured subplate is acceptable. Aim eventually for smaller grid increments, but do not claim arbitrary single-cell movement before designing and testing the interface. Standard flat tiles continue to drop in by gravity.
- V7/V8 A2 currently has four M4 clearance axes at (16,16), (151.5,16), (16,151.5), (151.5,151.5) mm from its mesh corner. They are not the cell centers. A V8-compatible adapter must align to those actual axes, or a later revised floor/post assembly must explicitly use the new anchor standard. Do not silently change the geometry of existing parts.
- Anchors must resist sliding, uplift, rotation and bridge tension, not just downward vehicle weight. For a cart without plywood, provide equivalent mechanical attachment to a stiff carrier or captured rail; magnets alone are not enough. Test repeated insertion, fit, screw-head clearance, roof/bridge assembly and lateral/vertical loading before committing to production.
- First print one existing Base_4x4_Screw and test B2/V5 seating. Hold off on all remaining base frames and structural rod hardware until the new anchor architecture and actual Jeep roof clearance are checked. A standardized spacer/backing layer, if required, must be included when checking cart and lid clearance.


### Multi-vehicle design envelope (GF-10, proposed)

- Design for a range of micro crawlers and interchangeable bodies, not only the stock Jeep JLU. Use the Jeep as a physical test vehicle, not as the maximum design envelope.
- Preliminary design targets, pending measurements and Mike's approval: vehicle length up to 175 mm, overall width up to 85 mm, height including body accessories up to 90 mm, wheelbase 80–115 mm and tire diameter 30–45 mm. This is a target envelope, not a claim that every 1:24 or 1:30 crawler will fit.
- Aim for 110 mm clear width at straight trail ports and through tunnels, with 100 mm minimum free tunnel height above the traveled surface; verify swept clearance through transitions, turns and articulation. Wider or longer vehicles may need larger multi-cell turning areas. Preserve existing tested interfaces until replacement modules are validated.
- Do not silently increase H109: a taller tunnel must be designed as a coordinated set with matching upper approaches, bridge seats and exits. Use physical clearance and fit tests before locking dimensions. The X1 low-level anchor/core coupons can be tested independently of tunnel height.

## 5. Visual language (GF-04)

- East Coast / Mid-Atlantic Appalachian shale, rock ledges and forest trails. Think a miniature technical off-road park: irregular tabular sedimentary slabs, fractured edges, angled and staggered faces, gravel, natural ruts, rock shelves and occasional logs. Avoid identical repeating rocks, regular pyramids, geometric cubes, smooth landscaped racing lanes and decorative features that block a declared route.
- Realistic geometry at 1:30 scale; make obstacles physically consequential without making all approaches expert-only. Offer alternative tire lines where the footprint allows. Use actual STL renders to review form, not just concept art.
- Base palette: fossil/stone grey, charcoal/black, optional alpine/forest green and muted earth tones. Use PETG HF prototypes in available colors; final rock/marble filament is optional. Color/styling must not be needed for functionality. Minimize unsupported overhangs and unnecessary multicolor printing.
- Preserve modular seams, standard mating faces and realistic clearances. Don't disguise structural supports with untested unsupported rock arches; optional scenic cladding can hide them.

## 6. Filler library (GF-05)

Fill the unused cells around lock posts, irregular layouts, raised platforms, route shoulders and bridge approaches. Prefer several cheap swappable pieces over a permanent gap-filling terrain slab.

| Footprint | Nominal body | Purpose |
|---|---:|---|
| 1×1 | 41.5 × 41.5 | Low shale, taller decorative outcrop, trail markers; normally not a full vehicle route |
| 1×2 / 2×1 | 41.5 × 83.5 | Layered rock, thin border, ridge or gap; rotate 90° as needed |
| 2×2 | 83.5 × 83.5 | Existing gravel trail, broken rock cluster, optional platform scenery; test width before declaring it a road |
| 1×4 / irregular | 41.5 × 167.5 or as measured | Perimeter trim only, shaped around cart hardware if needed |

- Filler edges meet Z10 and remain inside their assigned footprint. Peaks are decorative unless the filler is specifically rated and tested as a driving obstacle. Make low variants for the lower route/under roof and taller variants for non-driving gaps; leave adequate clearance beside declared routes.
- Additional reusable small Gridfinity receiving surfaces may be recessed into future elevated modules. Any installed filler must not narrow the traveled lane, interfere with bridge/tunnel clearance or struts, create a fall hazard, or obstruct the lid.
- Initial prototypes under `addons/fillers/`: low shale 1×1, rock outcrop 1×1, layered shale 1×2, broken rock 2×2. They use V7 foot geometry and original procedural surfaces. Computer-checked only; physical seating and fit untested.

### V9 accessory interface trials (GF-09, proposed)

See [V9 review kit](../v9/README.md) for standardized removable 1×1 and 2×2 receiving pockets, 4×8 mm paired scenery pins, and the reusable M4 carrier under the existing frame. Primary Fossil trails, gradient Alpine Forest accent inserts, black mechanical components. Keep driving transitions visually consistent and preserve V8 until the new attachments are reviewed and physically tested.

## 7. Cart and tabletop layouts (GF-06)

- Cart concept: U.S. GENERAL 30-inch four-drawer tech cart with the photographed Gridfinity installation estimated ~16×9 in places. A 16×8 eight-tile arrangement is 672×336 mm nominal; not yet confirmed to fit around two rear lock posts. A compact 16×7 option (4×4 front, 4×3 rear) is a fallback to develop if measurements require it. Do not assume the V8 back row fits this compressed layout as-is.
- Repository README also proposes a separate 16×12 board layout, 672×504 mm nominal, on a 30×24-inch plywood board. That is a **tabletop configuration**, not confirmation of cart fit. Board-based screw-down frames and a portable joined grid are separate mounting options. Test connected portable plates before committing to the cart or permanent mounting.
- Aim for multiple valid arrangements, routes at different levels, interchangeable obstacles, expansion into the side table and practical storage in the drawers. Do not lock the design to one commercial rental course configuration.
- Verify actual tray dimensions, post/strut sweep, closed-lid height, cart drawer depth and handles before producing final cart-specific fillers.

## 8. Print and acceptance (GF-07)

- Reference printer: Bambu Lab P1S, 0.4 mm nozzle, PETG HF. Start with tuned material profile, 0.20–0.24 mm layers, 3 walls, 4–5 top/bottom layers and 8–12% gyroid infill for terrain; strengthen bridge/roof/post parts as necessary after engineering/load tests. Support only where preview requires. For rock-filled abrasive filaments check nozzle and material compatibility. Optimize print time and grams based on slicer estimates; no claim that an STL is fully production-ready from mesh checks alone.
- Each model must be a closed, positive-volume manifold with intended component count and correct dimensions, flat print orientation and working grid interface; verify all connections, actual mesh previews, hardware clearance and no unintended protrusions. Moving assemblies need separate checks for joint travel, retention and clearances.
- Before printing multiples: 1×1 base/foot fit, two adjacent connected frames, V5 right-turn reference, V7 B2 rock articulation (currently printing), B1 climb/linked transition, actual truck and elevated route measurements. Log filament, print settings/time/grams, success by difficulty, high-centering, rollover, steering reversals, fit, and photo/video evidence. Mark items physically tested only after Mike reports the relevant result.
- Current status: V5 printed and driven; Mike says its underside looks good but mating grid has not yet been printed/tested. V7 B2 is printing. V8 raised tunnel and bridge, add-ons and frames are computer-checked only. No claim of production or rental readiness.
- Sensors, timing gates, scoring and optional lid display/camera are future enhancements. Keep attachment provisions modular and optional; don't burden initial hobby setup.

## 9. Repository and collaboration (GF-08)

- This GitHub repository is the shared source of truth for versioned STLs, generators, layouts, checks and test feedback. Mike owns product decisions; ChatGPT and Claude can both contribute. Read this document and the latest README before changing a module. Coordinate using commits/PRs and reference the GF rule IDs for changes. Preserve previous versions.
- Keep `v7/` and `tested/` unchanged as historical benchmarks, `v8/` as current working main-course version, `addons/` for optional compatible parts, `base/` for grid fixtures and `source/` for reproducible generators. A future geometry/interface revision gets a new version directory and notes; unchanged STLs may retain original version names. No silent replacement of previously printed parts.
- Record file name, footprint, port heights/directions, orientation, difficulty, hardware/retention, slicer notes and verification status. Include source and actual mesh previews with releases.
- Public repository: do not upload user-specific photos, third-party original STLs or unrelated personal files without permission. Verify upstream licenses before redistributing adapted models, and before commercial/rental use. The user's originals stay separate unless the license and authorization support redistribution.
