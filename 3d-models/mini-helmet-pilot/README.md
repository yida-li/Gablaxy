# Space Pilot Helmet

> A rounded flight helmet with the visor down over the eyes, like a helicopter or motorcycle helmet. It slides onto Melvin and the regular crew bots. Original design.

![Renders: on Melvin, from the front, from the side, and the inside](preview.jpg)

These pictures are 3D renders. The helmet hasn't been printed yet.

## Files

| File | What it is |
| --- | --- |
| `pilot_helmet.stl` | Ready to print: 52 × 47 × 46 mm. Print at 100%, rim down, no supports. |
| `helmet_pilot.py` | The generator. It builds the helmet in the bots' coordinates and writes the print file at 85%, like the bots. `python3 helmet_pilot.py --botcoords` also writes a full-size copy for fit checks. |
| `previews/` | Renders: on Melvin, from the front, from the side, and the inside. |

## How it fits

- It uses the same inside as the mecha helmet, which has been printed and fits: it slides straight down, the ears go through two slots that are open at the bottom, and the antennae go up into two hidden pockets in the crown.
- The visor is closed, so there's an extra pocket inside the front for the face details (they stand about 2 mm proud of the head). It is full width up to the eyes and narrower above them.
- The visor comes down to just under the eyes. The mouth shows through the opening below it, with a small notch over the nose.
- Checked by sliding the model down onto Melvin, Marvella, Mindi, Murt, Zed and Luma in 0.25 mm steps: no collisions. Melvin Pro's headphones don't fit, the same as with the mecha helmet.
- Every wall is at least 1.6 mm thick before scaling (about 1.4 mm at print size).

## What's on it

- A rounded dome on a neck band.
- A raised visor that wraps round the front to the temples.
- Visor pivots on both sides.
- A raised stripe over the top, front to back.

## Designed to print without supports

It prints upright with the rim on the bed. The dome narrows going up, the inside roof is at 45°, the visor and pivots have 45° undersides, and the ear slots have pointed tops. The only flat spans are the two short bridges over the mouth opening, about 12 mm each at print size.
