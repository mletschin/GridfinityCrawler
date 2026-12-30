# Main tray bases for the U.S. General 30 in cart

**Computer checked. Not printed.** 16 x 9 cells plus edge strips, 680 x 406 mm, filling the tray between the end brackets.

![Layout](layout.png)

| File | Holds | Size | Slicer estimate, PETG, 0.2 mm |
|---|---|---|---|
| `Cart_Tray_Ends_Stack_of_4` | Bottom to top: left front, right front, right back (plus scrap), left back | 218 x 224 x 16.6 | 4 h 10 min, 128 g |
| `Cart_Tray_Middle_Stack_of_2` | Middle front, middle back (plus scrap) | 252 x 224 x 8.2 | 2 h 40 min, 83 g |

The drawer stack that worked took about 20% longer than the same estimate.

- P1S only. Exactly 0.2 mm layers, first layer included. No supports, no brim. The gap between pieces is one empty layer.
- **Middle stack:** move it to the back edge of the plate, or it overlaps the P1S's front left keep-out corner.
- Scrap: the round post, the loose 2-cell piece in the ends stack and the loose 6-cell strip in the middle stack. They hold up the piece above.
- The slicer reports floating parts. The drawer stack that printed fine gives the same warning.
- The back pieces are turned half way round in the stack.
- Open: nothing measured at the tray floor yet. The tray is about 413 mm deep at the rim, so expect about 7 mm of play front to back.

## Two full-width drawers

`Wide_Drawer_Stack_A_of_6` and `Wide_Drawer_Stack_B_of_6`, 220.5 x 177.8 x 25 mm, about 5 h 50 min and 178 g each by the slicer. Together they make both drawers. **Computer checked, not printed. Six high is taller than the four that worked.**

- Each drawer is 651 x 355.6 mm, 15 x 8 cells, for 654 x 359 mm of space (359 is from a buyer's comment on the MakerWorld page, not Mike's tape). The original is 660 wide and that buyer had to trim it.
- One drawer: A pieces with a side strip go front left and back right, B pieces with a side strip front right and back left, plain pieces in the middle.
- No scrap apart from the round post. Fits the middle of the P1S plate. Too wide for the A1 Mini.

## Source and license

Piece sizes, strips and cutouts follow [U.S. GENERAL 30 in., 4-Drawer Tech Cart Gridfinity](https://makerworld.com/en/models/3005497-u-s-general-30-in-4-drawer-tech-cart-gridfinity) by **Gomer746**, CC BY-SA. The frames are rebuilt with the profile of our drawer bases so they stack, and leave out the original's clip slots. This folder is shared under CC BY-SA too.

`python source/generate_cart_bases.py` rebuilds the files, `python source/check_cart_bases.py` checks them.
