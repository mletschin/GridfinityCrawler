# 1 x 2 risers and small obstacles

State: computer checked only. Not printed or driven. Trucks cross the short way (42 mm deep, 84 mm wide).

| File | What | About |
|---|---|---|
| `Riser_1x2_Up_21_v2` | Rock sides, Gridfinity on top. Trail level 10 becomes 31 mm | 26 g |
| `Riser_1x2_Up_42_v2` | Same, taller. Trail level becomes 52 mm, the canyon rim | 42 g |
| `Boulders_1x2` | Two boulders and small rocks | 20 g |
| `Ledge_Step_1x2_W10_E20` | Goes from 10 up to about 20 mm, so a riser is two smaller steps. Turn it round to step down | 21 g |
| `Tree_Stump_1x2` | Stump with roots, 27 mm. Change to wood filament at 11 mm | 20 g |
| `Crossed_Logs_1x2` | Two off-kilter logs, one propped on the other. About 25 mm above the trail under one wheel, about 12 under the other. Change to wood filament at 11 mm | 23 g |
| `Riser_Base_4x4_M3_Nuts` | Thin base with nut pockets underneath at the nine inner corners | 24 g |

Any 1 x 2 piece, including the [big log](../log-pile/README.md), fits on a riser. Nothing needs supports.

**Holding risers down.** A truck pushing on a tall narrow riser could tip it. Use the riser base, press M3 nuts in from below, and drive an M3 x 10 screw down at the riser's corners. One screw head clamps the corners of the risers around it. Longer screws would stick out under the base. Put the obstacle on after the screws. The obstacle on top only sits in its sockets.

Setups:
- Climb to the bridge: big log, 21 riser with ledge step, 42 riser with boulders, 42 riser with stump, canyon rim at 52. One 4 x 4 space, in place of the rock steps.
- Up and over: big log, 21 riser with boulders, 21 riser with stump, ledge step turned round on the ground.

Source: `source/generate_risers.py`. Checks: `source/check_risers.py [part name]`.

**v2 (Dec 29):** Mike found v1 looked like two flat plates with filling. In v2 the boulders fill the sides, some from the base to the top edge, and nothing passes the 41.5 x 83.5 outline. The socket wall is broken: the tips of the tall boulders, the corners and the middle rib hold the piece on top. The v1 files stay in `STLs/`; their generator is in the git history (commit e52642a).
