# Gablaxy Shuttle G-01

> A big swept-wing starship for the crew. Melvin rides in front, Marvella behind.

![Model preview: with the crew, from the back and from above](preview.png)

The picture above is a 3D render. The shuttle has been printed in pink PLA:

![The printed shuttle in pink PLA](photos/shuttle-pink-print.jpg)

Melvin and Yida have ridden it in their helmets: see `../mini-helmet-pilot/photos/helmets-shuttle-side.jpg` and `helmets-shuttle-front.jpg`.

## Files

| File | What it is |
| --- | --- |
| `photos/` | Photo of the real print. |
| `gablaxy_shuttle.stl` | 180 × 160 × 68 mm, at print size (print at 100%). Two sets of exact-size boot pockets (0.00 mm gap) for a press fit. |
| `shuttle.py` | The generator. `SCALE` sets the size (0.75 now, 1.0 is the original 240 mm), `CLEAR` the boot gap, `SEATS` the pocket positions. |

## Design

- A long hull with a pointed nose, a raised cockpit canopy with three windows, delta wings with upturned tips and a tall swept tail fin.
- Three engines at the back with diamond-shaped nozzles.
- "GABLAXY" engraved on the left wing and "G-01" on the right.
- Two pairs of boot pockets on the spine, the same as in [Melvin's Saucer](../melvins-saucer/). Both bots were placed in the model to check that nothing but the boots touches the ship.

## Printing

- The first version was 240 mm long, too big to sit comfortably on the MK4S bed. It is now 75% of that (180 × 160 mm), which fits with room to spare in any direction.
- Only the length, the wingspan and the tail shrink. The deck width, the deck height and the boot pockets stay true size, so Melvin and Marvella still fit.
- Flat on the bed, no supports: every shape narrows going up, the wings have chamfered edges, and the nozzle holes are diamonds.
- About 70 to 90 g at 15% infill, about 6 to 8 hours.
- The wing tips are thin, so use glue stick, and a brim if they lift.
- The boot pocket size comes from the [boot fit test](../boot-fit-test/): 0.00 mm was a perfect fit.
