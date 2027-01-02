# Drawer organizers

## Round 2, after the first fit test (Dec 29)

![Round 2 parts](round-2-preview.png)

Mike printed the 3 x 5 car kit and the 2 x 5 body wheel tray. The controller did not sit down in the kit (it was 123 mm wide inside, the controller is about 128), the body tray was a whole cell longer than needed, and the wheel rack blocked the buggy body. **Print these instead. Computer checked only.** Made by `generate_organizers_v2.py`; the first round is unchanged.

| File | Size | What changed |
|---|---|---|
| `Car_Kit_4x5_SLT2` | 167.5 x 209.5 x 24 mm | One cell wider, about 4 mm clear all round the traced controller. Adds a small tool bin. P1S only |
| `Car_Kit_4x5_SLT2_A1Mini_Top_4x3`, `..._Bottom_4x2` | 167.5 x 125.7 and 167.5 x 83.7 mm | The same kit cut in two for an A1 Mini (`generate_car_kit_split.py`). The halves butt together on the grid; glue optional. Computer checked |
| `Body_Tray_2x4_SCX30` | 83.5 x 167.5 x 14 mm | One cell shorter. Only a 30 x 20 mm block in the middle, so narrow cabs fit |
| `Wheel_Cup_1x1_SCX30` | 41.5 x 41.5 x 46 mm | Four spare wheels stacked flat, tyres up to 38 mm, one cup per body |
| `Truck_Stand_2x4_SCX30` | 83.5 x 167.5 x 12 mm | One cell shorter, so a 7 x 8 area takes two kits and two stands or trays exactly |

## Round 1

**Status: the 3 x 5 car kit and the body wheel tray are printed and need the round 2 replacements above. The drawer base stack prints and separates well.** Drawer height in the new cart is unknown, so see [the handoff](../docs/cart-expansion/2026-12-29/claude/HANDOFF.md) before printing more. Hollow Gridfinity parts for storing the SCX30 and spare bodies in a drawer. Original designs.

| File | Size | What it does |
|---|---|---|
| `Truck_Stand_2x5_SCX30` | 83.5 x 209.5 x 12 mm, about 43 g | Each axle's tyres drop between two bars, so the truck cannot roll. Built for a 99 mm wheelbase and 32 to 36 mm tyres |
| `Drawer_Base_4x4`, `Drawer_Base_3x4` | 168 x 168 and 126 x 168 mm, 4.65 mm tall, about 26 g and 19 g | Thin open frames that fit an A1 Mini. Two of each make the 7 x 8 drawer grid |
| `Drawer_Base_Stack_One_7x8_Drawer`, `Drawer_Base_Stack_4x4_Four` | 168 x 168 x 16.6 mm, about 71 g and 81 g | Four bases printed on top of each other with one empty 0.2 mm layer between, then snapped apart. Use exactly 0.2 mm layers, first layer included. The round post in one opening is scrap: it keeps slicers from rejecting the empty layers. Separation not tested yet |
| `Body_Tray_2x5_SCX30` | 83.5 x 209.5 x 24 mm, about 44 g | A spare body sits over a 46 x 56 mm centre frame. Needs a body more than about 47 mm wide inside |
| `Body_Wheel_Tray_2x5_SCX30` | 83.5 x 209.5 x 24 mm, about 59 g | **One per spare body.** The centre frame is a rack for four spare wheels (tyres up to about 41 x 15 mm) that sit inside the body. The end with the 76 x 13 mm label recess is the rear. For closed bodies at least 47 mm wide inside with a tall cabin |
| `Controller_Cradle_3x5_SLT2` | 125.5 x 209.5 x 20 mm, about 80 g | A Spektrum SLT2 lies on its side, wheel up, inside a low wall that follows its shape. Needs about 100 mm (4 in) of drawer height. Outline traced from photos, so test the fit before printing several |
| `Power_Box_3x3_LiPo_AA_USB` | 125.5 x 125.5 x 32 mm, roughly 120 g at 10% infill | 15 upright slots for SCX30 2S 160 mAh packs (42 x 15 x 9 mm), 16 AA cells, and an open bin for the USB charger and its cable. Solid base: slice with 10% infill |
| `Power_Box_3x3_6LiPo_12AA_3USB` | 125.5 x 125.5 x 28 mm, roughly 140 g at 10% infill | **Use this one for three cars.** 6 pack slots (16 x 10 mm), 12 round AA holes (15 mm), 3 dummy USB-A sockets that hold the chargers upright, and a cable trough. A charger standing in it is about 113 mm tall plus the cable bend |
| `Car_Kit_3x5_SLT2` | 125.5 x 209.5 x 24 mm, roughly 150 g at 5 to 8% infill | **One per car, use this one.** SLT2 lying flat, USB charger and cable, 2 packs, 4 AA, and a 110 x 13 mm recess (0.6 mm deep) for a name label. Needs about 100 mm (4 in) of drawer height. Replaces the controller cradle and power box when each car has its own kit |
| `Car_Kit_Wheels_3x5_SLT2` | same outside size and weight | Optional. The car kit with a 38 mm well for a stack of four spare wheels (tyres up to about 37 mm); the charger stands on its long edge to make room |

Fits the standard 42 mm frames, no magnets. Print flat, no supports, PETG or PLA, 0.2 mm layers, 3 walls. Rebuild and check: `python generate_organizers.py`.

A 7 x 8 drawer takes two car kits (3 x 5), two truck stands (2 x 5) and leaves 2 x 3 free: stack kit, kit, stand along the 8 side with their 5 cells across, then a stand in the remaining 2 x 8 column.
