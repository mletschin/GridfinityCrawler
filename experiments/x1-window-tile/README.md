# X1 experiment: swappable centre, no subplate

**Prototype for discussion. Nothing here replaces V8 or V9, and nothing here has been printed.** It exists to test the suggestions in [`v9/CLAUDE_REVIEW.md`](../../v9/CLAUDE_REVIEW.md).

![Actual X1 meshes](preview.png)

Left: tile with the boulder core. Middle: the ledge core lifted out. Right: the anchor frame with its five M3 nuts. Front: two existing 2x2 pieces that also fit the opening. Green only marks removable parts.

| STL | What it is |
|---|---|
| `X1_Base_2x2_Anchor_Coupon` | **Print first.** Small frame with one M3 nut pocket. |
| `X1_Core_2x2_Boulders` | **Print second.** Hard centre. Screws to the coupon or drops into the tile. |
| `X1_Core_2x2_Ledges` | Medium centre: a full-width step, then a second ledge on one side. |
| `X1_Window_Tile_4x4_NESW10` | 4x4 tile with a 10 mm port on every side and an open 2x2 centre. |
| `X1_Base_4x4_Anchor_M3` | The existing screw-down frame plus five M3 nut pockets. Same height and outline. |
| `X1_A2_Tunnel_Floor_Lift_Out` | V7 tunnel floor, same terrain, with M4 nut pockets underneath and five M3 screw wells. |

## The three ideas

1. **The base grid is the socket.** The tile leaves four cells open, and an ordinary 2x2 piece drops through onto the frame. Its edge lands at 10 mm like every other tile.
2. **The anchor lives in the frame.** M3 nuts sit in pockets where four cells meet, between the feet, so unused ones are never in the way.
3. **The tunnel is one lift-out unit.** The rods end in nuts inside its own floor and never reach the board.

## Hardware

- M3 hex nut (5.5 mm across flats, 2.4 mm high) and M3 x 8 screw with a head up to 6 mm wide.
- For the tunnel: four M4 nuts under the floor, four M4 rods about 115 mm long, four washers and nuts on top.

## Rebuild and check

```
pip install numpy manifold3d
python source/generate_x1.py
python source/check_x1.py
python source/drive_check.py lines
python source/drive_check.py turn 2
```

`source/render_x1.py` makes the picture and needs `bpy`.
