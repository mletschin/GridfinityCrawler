# All-printed teeter

State: computer checked only. Not printed or driven. Replaces the need for the 4 mm rod and collars of the V7 teeter, which is kept unchanged.

- `Teeter_Ground_4x4_WE10.stl`: ground tile with the pivot trough. No supports.
- `Teeter_Deck_Print_Top_Down.stl`: plank deck, 156 x 104 mm, with a round keel. Prints driving face down, no supports. Wood filament.

Drop the deck into the trough. No rod, screws or glue; it lifts out for storage. 0.4 mm clearance around the keel.

The pivot sits 10 mm east of the middle, so the empty deck should fall back west end down. Drive it west to east. It tips about 15 degrees one way and 19 the other. The return depends on friction (weight 5.6 mm off the pivot against about 3 mm that friction could hold), so test it first. If it sticks, sand the keel.

Source: `source/generate_teeter.py`.

`STLs/Teeter_Ground_4x4_WE10_v2.stl` (use this one): same trough, feet and deck clearance, but the boulders on the outer sides have rock faces instead of flat cuts. Source: `source/generate_teeter_ground_v2.py`. Computer checked, not printed.
