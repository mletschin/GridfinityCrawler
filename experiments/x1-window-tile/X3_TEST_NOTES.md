# X3 organic boulder core

> **Update, Dec 29:** the core has since been printed. Look approved, screw hole looks open in photos, drive test not reported. The text below was written before the print.

**Status: checked digitally, look approved by Mike and merged Dec 28, 2026, not printed yet.** X1 and X2 files are unchanged.

![X1, X2 and X3 at the same scale and angle](x3-preview/X1_X2_X3_comparison.png)

Left to right: X1, X2, X3. Parallel camera, one matte material, no bump or colour maps.

| Perspective | Overhead |
|---|---|
| ![Perspective](x3-preview/X3_perspective.png) | ![Overhead](x3-preview/X3_overhead.png) |

![Side](x3-preview/X3_side.png)

## What changed

The mounting system did not. X3 imports the feet, body, 10 mm edge and screw well from `generate_x1.py`, the parts the physical test showed fit well. Everything below 7.9 mm matches the printed X1 core exactly.

The rock is new and does not start from X1 or X2 geometry. Those were height maps or cut blocks. In X3 each stone is its own solid with its own settings:

- Eight hand-placed boulders, each a different size, tilt, height and wear. They start as blocks split along joints, then weather unevenly, so corners are round in places and broken in others.
- Old chips, fresh scars, thin sheets flaked off the surface, wandering cracks and patches of pitting. Two boulders have a split a tyre edge can drop into.
- Smaller stones and pebbles half buried between them, in uneven silted ground with irregular gaps.
- Soil banks up under the steep sides, which is also what lets it print without supports.

## Results

`python source/check_x3.py` runs all of the X3 checks and exits with an error if one fails.

| Check | Result |
|---|---|
| Mesh | Watertight, manifold, one connected solid, 183,786 triangles, 86.9 cm³ if solid |
| Size | 83.5 x 83.5 x 28.37 mm, nothing past the footprint |
| Feet, body and screw bore against X1 | 0.0 mm³ difference below 7.9 mm |
| Coupon, 4x4 anchor frame, M3 nut | No overlap |
| 4x4 window tile | Seats and lifts straight out at all four rotations, no overlap |
| Neighbouring X3 or X2 core | No overlap at any rotation |
| Screw access | 6.4 mm head path open. 9 mm driver shaft clear from 11.5 mm up. Full seat under the head |
| Edge height | 10.01 to 10.04 mm, port is 10 |
| Overhangs | 6 mm² of 11,411 mm² is steeper than 45°, 0.1 mm² steeper than 65° |
| Unsupported starts at 0.2 mm layers | None. No layer reaches more than 0.45 mm past the one below |

Existing tests: `check_x1.py` and the X2 `check()` still pass.

### Driving difficulty

From `drive_check.py`, core in the window tile, worst of five straight lines. It is a geometric estimate for the SCX30 dimensions assumed in that script, not a drive test.

| Core | Pitch | Side tilt | Wheel twist | Belly clearance needed |
|---|---|---|---|---|
| X1 Boulders | 9.0° | 11.7° | 26.9 mm | 16.4 mm |
| X2 Fractured | 7.6° | 11.4° | 26.0 mm | 13.7 mm |
| X3 Organic | 8.1° | 12.1° | 24.4 mm | 16.1 mm |

X3 comes out about as hard as X1.

## Not verified

- No physical print, and it has not been through a slicer. Look at the layer preview before starting.
- Traction, strength of the smallest pebbles, and whether the truck gets hung up in the splits.
- Real belly clearance of the truck.

## Suggested first print

Single colour PETG HF, 0.4 mm nozzle, 0.2 mm layers, flat on its feet, supports off. It fits the A1 Mini or the P1S. 0.16 mm layers should show the texture better on the shallow tops.

## Rebuild

```
pip install numpy manifold3d numba scipy scikit-image
python source/generate_x3_boulder.py
python source/check_x3.py
```

Pictures need `bpy`: `python source/render_x3.py perspective 32 1800 out.png`. Views are perspective, overhead, side, low and compare. Facets under 30° are blended on all three cores in the pictures; the X3 mesh facets are about 0.25 mm, smaller than the nozzle.
