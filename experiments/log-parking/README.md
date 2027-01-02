# Log parking shelf

**State: PROPOSED, computer checked only.** Not printed. Rim width not measured.

A log deck about 176 x 98 mm that holds one SCX30-size truck side-on, on two brackets that hook over the cart rim. It lifts off for closing the lid or moving the cart. First place to try: the outer end of the side box.

1. Print `Rim_Gauge` (15 min, 9 g) and slide it over the rim. Use the smallest slot that drops on.
2. Print the matching `Log_Shelf_Brackets_*mm_Pair` flat as they lie, 4 walls, 25% infill: about 1 h 15 min, 54 g.
3. Print `Log_Shelf_Deck` in wood colour, 0.2 mm: about 2 h 35 min, 89 g. Fits the A1 Mini, no supports, no brim (176.3 mm long on a 180 bed).

The brackets key into slots under the deck. One M3 x 16 screw per bracket, from below, locks it. An optional M3 screw through each foot levels the shelf.

Checked: one closed body per part, deck seats on both brackets, 0.3 mm slack, no clash with a 16 mm rim and 2 mm wall. Bending arithmetic puts 5 kg at a few MPa in the PLA; not load tested. The inner leg needs about 7 mm behind the rim, 20 mm deep.

Build: `python source/generate_parking.py`
