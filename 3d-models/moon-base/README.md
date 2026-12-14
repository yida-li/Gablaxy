# Gablaxy Moon Base M-1

A dome on a cratered plate. A crew bot walks in through the doorway and stands on two boot pockets.

![Gablaxy Moon Base M-1](preview.jpg)

The pictures are 3D renders. Not printed yet.

## Files

| File | What it is |
|---|---|
| `moon_base.stl` | 130 × 130 × 123 mm, at print size (print at 100%). |
| `moon_base.py` | The script that builds the model (manifold3d). Run `python3 moon_base.py` to rebuild the STL. |
| `previews/` | Renders in the eight PLA colours (Orange, Black, Yellow, Red, Pink, Blue, Teal, White). |
| `preview-extra.jpg` | One more angle. |

## What's on it

- A round plate with craters and "MOON BASE M-1" engraved in front of the door.
- A dome with a band around it, diamond windows and a flag on top.
- A doorway with a frame, and two exact-size boot pockets in the floor.

## Which bots fit

Melvin, Marvella, Yida, Melvin Pro, Luma, Mindi, Murt and Zed. Each was placed in the model standing on the pockets (no overlap) and moved through the doorway (no overlap).

## Printing

- Standing up, no supports: the inside of the dome is a 45° cone, the windows are diamonds and the flag's pennant slopes at 45°.
- Only about 3 mm² of faces steeper than 55°.
- The biggest of the set: volume about 210 cm³. It fits the MK4S bed (250 × 210). Slice it for the real weight and time.
- Shared helpers are in `../shared/gx.py`.
