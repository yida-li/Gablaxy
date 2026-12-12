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
- **It's snug, so it stays on.** The mecha helmet has about 0.77 mm of room around the head and comes off easily. This one has:
  - about 0.34 mm of room around the head;
  - about 0.05 mm each side of the ears, so the slot sides grip the ears;
  - four thin crush ribs inside, on the flat of the head's sides just in front of and behind the ears. They reach about 0.26 mm into the head and squash a little as the helmet goes on, which holds it in place. Each rib starts at nothing at the rim, so it still slides on.
- The visor is closed, so there's an extra pocket inside the front for the face details (they stand about 2 mm proud of the head). It is full width up to the eyes and narrower above them.
- The visor comes down to just under the eyes. The mouth shows through a pointed opening below it: a notch over the nose, then edges sloping down at 45° to the cheeks.
- Checked by sliding the model down onto Melvin, Marvella, Mindi, Murt, Zed and Luma in 0.25 mm steps: only the ribs touch on the way down, and it comes to rest on the ears. Melvin Pro's headphones don't fit, the same as with the mecha helmet.
- Every wall is at least 1.6 mm thick before scaling (about 1.4 mm at print size).
- If it's too tight on your printer, sand the ribs a little. If it's still loose, the ribs are the part to make bigger (`RIB_IN` in the script).

## What's on it

- A rounded dome on a neck band.
- A raised visor that wraps round the front to the temples.
- Visor pivots on both sides.
- A raised stripe over the top, front to back.

## Designed to print without supports

It prints upright with the rim on the bed. The dome narrows going up, the inside roof is at 45°, the visor and pivots have 45° undersides, and the ear slots and the mouth opening have pointed tops, so nothing has to bridge.

## Version history

| Version | Change |
| --- | --- |
| 3 (not printed yet) | Tighter. The first print stayed on but was still loose, so the ribs reach 0.26 mm into the head (was 0.1 mm) and the ear slots are 0.05 mm a side (was 0.13 mm). |
| 2 | The mouth opening has 45° edges instead of a flat top. On the first print the flat top had to bridge in mid-air and came out stringy and sagging. |
| 1 (printed) | First print, pink PLA. Clean except the bridged edge over the mouth opening, and a bit loose on the head. |

## Real photos

`photos/` holds photos of the first real print (v1, pink PLA, mouth bridge trimmed off by hand), worn by Melvin in the saucer and the shuttle. Cropped to the toy, camera data removed.
