# Mountain, cliff log trail and tray connection

**PROPOSED. Picture and arithmetic only.** The sizes are placeholders: cabinet grid 10 x 6 cells, 60 mm between the two grids, main grid 30 mm higher. Nothing here is printable. The tiles on the right are the real STLs; everything else is original and made by [massing_concept.py](concept/source/massing_concept.py). The Rogue Monkey photo is inspiration only and no geometry was taken from it.

![Front](concept/preview/concept-front.png)

## The idea: go under the mountain, come back along the cliff

![Route](concept/preview/concept-route.png)

1. Leave the main course on a **low ramp** at the back.
2. Drive **under the mountain**. This lane is straight and open at the back.
3. Turn in an **open rock basin** at the far end.
4. Climb the **cliff log trail** along the front, where people stand.
5. Cross back on a **hung log bridge**, high above the gap.
6. Drop down **A4 and B1** to where you started, or carry on into the main course.

Running it backward makes the cliff a descent, which is harder. The summit is a separate expert line.

![Back](concept/preview/concept-back.png)

## Why this shape

| Check, with placeholder sizes | Result |
|---|---|
| Cliff climb, 45 to 139 mm over 290 mm | 18°. The V5 tile Mike drove pitches the truck 17 to 22° by my model |
| Low ramp, 40 to 10 mm over 144 mm | 12° |
| Depth for a U-turn without reversing | 383 mm at 35° of steering, 443 at 30°. Steering angle not measured |
| Two 100 mm lanes on 4x4 tile centers | 268 mm across |
| One log missing, 33 mm tire | Wheel drops about 5 mm |
| Two logs missing in a row, 33 mm tire | Wheel drops about 17 mm and likely hangs up. **Do not allow two in a row** |

All geometry only. No grip, suspension or weight.

## Cliffside log trail

- **Two notched beams** carry loose logs, 12 mm thick, one every 14.5 mm. Lift a log to make it harder.
- The beams sit on rock pillars that bolt down through the frame. The tires always run between the beams, so only bodywork and log ends hang over the edge.
- Logs drop into notches and are held by a **side rail that slides out**. They should not pop out when a wheel spins.
- Beams come in one or two lengths with a shallow angle at the joint, so the trail bends like a real one.
- A low curb log on the outside edge catches a tire before it goes over.
- A **catch net** hangs off the cabinet lip below. It comes before any drive test at height, and it must fold in for rolling.

## Mountain

- X3 rock style: weathered boulders at the foot, layered shale higher up. The picture shows only the mass, not the finish.
- About four base pieces of 4x4 cells or smaller, and a **summit that lifts off** for storage, printing and reaching a stuck truck.
- Hollow shell with ribs. Weight stays low.
- **110 mm** of clear height in the lower lane. The Defender with its cage is about 90 mm tall now and 95 once the body is raised. The picture was drawn with 100.
- Summit swaps later: rock crown, fire tower, waterfall chute.
- **Old mine theme (Mike's idea, Dec 29):** weathered mine doors and timbers in light wood-color PLA. Suggested use: a timber frame around the lower lane entrance, plus a boarded-up side shaft that is only scenery. The frame must keep the full 110 mm of height and the lane width.

## Joining the two trays

The gap, the step and the cabinet's flex are all unknown, so the joint should not depend on them.

- Each side gets its own **landing block**, screwed to its own frame.
- The bridge is **fixed at the main course end** and **slides in a captured slot** at the mountain end. It takes up gap error and movement, and it cannot fall out.
- Height difference is handled by one **printed spacer** under a landing. New measurement, new spacer, same bridge.
- Decks run level at the seams. The low ramp uses the same landings.
- The bridge comes off with two thumb screws for transport.
- The rope is decoration. A stiff frame under the logs carries the load, with a small sag for looks.

## What could break this

1. **The left strut may block the back crossing.** Fallback: both crossings in front, one above the other, if there is 100 mm between them.
2. **The cabinet may be shallower than 268 mm.** Fallback: 84 mm lanes, or let the logs reach further over the lip.
3. **The cabinet may flex or tip the cart.** Then the mountain gets lower and the cabinet gets a leg.
4. **A4 is the wrong hand for the front row.** It needs a mirrored version. The picture shows one; it is not exported or checked.
5. **A4 and B1 have two ports each**, so the mountain loop is closed. One of them needs to become a junction to feed the rest of the course.

## What to build first, after measurements

1. A short **log trail test piece**: two beams, ten logs, one pillar, set at 18°. It tests grip, missing logs and the edge.
2. The sliding bridge joint alone, on two scrap frames.
3. One mountain base piece with the lower lane, driven with the Defender and cage.
4. Only then the summit and the finish.

The log test piece does not depend on the cart, so it could start sooner if Mike wants.

Rebuild: `python concept/source/massing_concept.py numbers` for the arithmetic, or `hero`, `rear` or `plan` with samples, width and an output name for pictures (labels were added afterward).
