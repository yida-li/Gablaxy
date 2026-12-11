# Gablaxy Shuttle G-01

> A big swept-wing starship for the crew. Melvin rides in front, Marvella behind.

![Model preview: with the crew, from the back and from above](preview.png)

*Not printed yet.*

## Files

| File | What it is |
| --- | --- |
| `gablaxy_shuttle.stl` | 240 × 196 × 80 mm, at print size (print at 100%). Two sets of exact-size boot pockets (0.00 mm gap) for a press fit. |
| `shuttle.py` | The generator. Change `CLEAR` for the boot gap, `SEATS` for the pocket positions. |

## Design

- A long hull with a pointed nose, a raised cockpit canopy with three windows, delta wings with upturned tips and a tall swept tail fin.
- Three engines at the back with diamond-shaped nozzles.
- "GABLAXY" engraved on the left wing and "G-01" on the right.
- Two pairs of boot pockets on the spine, the same as in [Melvin's Saucer](../melvins-saucer/). Both bots were placed in the model to check that nothing but the boots touches the ship.

## Printing

- It is the largest size that prints in one piece on the Prusa MK4S. In PrusaSlicer, rotate it so the nose points left or right, so the 240 mm length runs along the 250 mm side of the bed.
- Flat on the bed, no supports: every shape narrows going up, the wings have chamfered edges, and the nozzle holes are diamonds.
- About 120 to 150 g at 15% infill, about 10 to 14 hours.
- The wing tips are thin, so use glue stick, and a brim if they lift.
- The boot pocket size comes from the [boot fit test](../boot-fit-test/): 0.00 mm was a perfect fit.
