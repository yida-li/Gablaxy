# Space Pilot Helmet

> A rounded flight helmet with the visor down over the eyes, like a helicopter or motorcycle helmet. It slides onto Melvin and the regular crew bots. Original design.

![Renders: red, on Melvin, from the front, and the inside](preview.jpg)

These pictures are 3D renders. The helmet hasn't been printed yet.

## Files

| File | What it is |
| --- | --- |
| `pilot_helmet.stl` | Ready to print: 52 × 47 × 46 mm. Print at 100%, rim down, no supports. |
| `helmet_pilot.py` | The generator. It builds the helmet in the bots' coordinates and writes the print file at 85%, like the bots. `python3 helmet_pilot.py --botcoords` also writes a full-size copy for fit checks. |
| `previews/` | Renders in the eight PLA colours (`pilot-<colour>.jpg`), plus on Melvin, from the front, and the inside. |

## How it fits

- It slides straight down. The ears go through two slots that are open at the bottom, and the antennae go up into two hidden pockets in the crown, like on the mecha helmet.
- **It's tight, so it stays on.** The inside is exactly the size of the head and the ear slots are exactly the size of the ears: zero clearance, the same as the 0.0 mm footprint test that gave the best press-fit on the MK4S (printed holes come out slightly small). The earlier versions with room and crush ribs were still loose on real prints.
- The visor is closed, so there's an extra pocket inside the front for the face details (they stand about 2 mm proud of the head). It is full width up to the eyes and narrower above them.
- The visor comes down to just under the eyes. The mouth shows through a pointed opening below it: a narrow notch over the nose, then edges sloping down at 60° to the cheeks.
- Checked by sliding the model down onto Melvin, Marvella, Mindi, Murt, Zed and Luma in 0.25 mm steps: it touches the head all round (surface contact only) and sits on the ears. Melvin Pro's headphones don't fit, the same as with the mecha helmet.
- Every wall is at least 1.6 mm thick before scaling (about 1.4 mm at print size).
- It's a press-fit: push it on firmly. If it's too tight on your printer, sand the inside walls a little. `TIGHT_CAV` and `TIGHT_EAR_GAP` in `../mini-helmet-mecha/helmet_base.py` set the room.

## What's on it

- A rounded dome on a neck band.
- A raised visor that wraps round the front to the temples.
- Visor pivots on both sides.
- A raised stripe over the top, front to back.

## Designed to print without supports

It prints upright with the rim on the bed. The dome narrows going up, the inside roof is at 45°, the visor and pivots have 45° undersides, and the ear slots and the mouth opening have pointed tops, so nothing has to bridge. The mouth opening's edges are at 60°: at 45° they printed wavy.

## Version history

| Version | Change |
| --- | --- |
| 5 | The mouth opening's edges rise at 60° instead of 45°, with a narrower notch over the nose. On the v4 print the 45° edges along the visor's bottom came out wavy, with a ragged lip on one side. The inside is unchanged, so the fit is the same as v4. Not printed yet. |
| 4 (printed) | Zero clearance round the head and ears, no ribs. Both helmets were still loose. Printed in pink PLA: a perfect fit on Melvin, and he still fits the shuttle with it on. |
| 3 | Bigger ribs (0.26 mm) and tighter ear slots. Not printed. |
| 2 | The mouth opening has 45° edges instead of a flat top. On the first print the flat top had to bridge in mid-air and came out stringy and sagging. |
| 1 (printed) | First print, pink PLA. Clean except the bridged edge over the mouth opening, and a bit loose on the head. |

## Real photos

`photos/` holds real photos, cropped to the toys with the camera data removed:

- `pilot-real-*.jpg`: the first print (v1, pink PLA, mouth bridge trimmed off by hand), worn by Melvin in the saucer and the shuttle.
- `helmets-shuttle-*.jpg`: the tight v4 on Melvin and the tight mecha helmet on Yida, riding the shuttle together. Both are pink PLA.
