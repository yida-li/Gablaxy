# Gablaxy Escape Pod E-1

A one-bot capsule. A crew bot walks in through the pointed doorway and stands on two boot pockets.

![Gablaxy Escape Pod E-1](preview.jpg)

The pictures are 3D renders. Not printed yet.

## Files

| File | What it is |
|---|---|
| `escape_pod.stl` | 86 × 91 × 108 mm, at print size (print at 100%). |
| `pod.py` | The script that builds the model (manifold3d). Run `python3 pod.py` to rebuild the STL. |
| `previews/` | Renders in the eight PLA colours (Orange, Black, Yellow, Red, Pink, Blue, Teal, White). |
| `preview-extra.jpg` | One more angle. |

## What's on it

- A capsule with a skirt that flares out at the bottom, three fins and a band around the middle.
- A pointed doorway with a frame, round portholes on the sides and a beacon on top.
- A badge on the back with "E-1" engraved in it.
- Two exact-size boot pockets in the floor, 3.5 mm deep, like the Shuttle and Saucer seats.

## Which bots fit

Melvin, Marvella, Yida, Melvin Pro, Luma, Mindi, Murt and Zed. Each was placed in the model standing on the pockets (no overlap) and moved through the doorway (no overlap). Mk. II, Mew, Miao and Mega Melvin weren't checked.

## Printing

- Standing up, no supports: the skirt flares at 45°, the roof inside is a 45° cone and the top of the door is pointed (45°).
- Only about 76 mm² of faces steeper than 55° (letter tops and small edges).
- Volume about 75 cm³ of solid model. Slice it to get the real weight and time.
- Shared helpers are in `../shared/gx.py`.
