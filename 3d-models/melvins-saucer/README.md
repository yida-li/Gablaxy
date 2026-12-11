# Melvin's Saucer

> A little flying saucer for the PLA crew to ride. Two boot pockets hold Melvin (or Marvella v3) upright.

![The first printed saucer](first-print.jpg)

*First print: Prusament PLA Blend Ms. Pink, 72 mm across, flat on the bed with no supports.*

![Marvella v3 riding the saucer](marvella-on-saucer.jpg)

![Model preview](preview.png)

## Files

| File | What it is |
| --- | --- |
| `melvin_saucer.stl` | The current version: 72 × 72 × 17.2 mm, exact-size boot pockets (0.00 mm gap) for a press fit. Print at 100%. |
| `melvin_saucer_0.30.stl` | The first printed version, with a 0.30 mm gap (a tiny bit loose). |
| `saucer.py` | The generator. `python3 saucer.py 0.05` sets the gap per side in mm (default 0.00). |

## How it fits

The pockets are measured from Melvin's STL at 85%: each boot is 11.9 × 17.0 mm with 2.1 mm rounded corners. The pockets are 3.5 mm deep. Marvella v3 has the same boots, so she fits too.

On the first print, with a 0.30 mm gap, the bots stood fine but felt a tiny bit loose. The [boot fit test](../boot-fit-test/) showed that exact-size pockets (0.00 mm) give a perfect press fit, so that is the current version.

## Designed to print without supports

The lower hull flares out at 45°, and everything above it steps inward: deck, cockpit lip, the 12 domes on the rim and the engraved "GABLAXY". It prints flat on the bed, no supports, no brim.
