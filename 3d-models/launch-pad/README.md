# Gablaxy Launch Pad L-1

A round launch pad with a service tower. A crew bot stands on two boot pockets in the middle, ready for take-off.

![Gablaxy Launch Pad L-1](preview.jpg)

The pictures are 3D renders. Not printed yet.

## Files

| File | What it is |
|---|---|
| `launch_pad.stl` | 108 × 108 × 105 mm, at print size (print at 100%). |
| `launch_pad.py` | The script that builds the model (manifold3d). Run `python3 launch_pad.py` to rebuild the STL. |
| `previews/` | Renders in the eight PLA colours (Orange, Black, Yellow, Red, Pink, Blue, Teal, White). |
| `preview-extra.jpg` | One more angle. |

## What's on it

- Two stepped, chamfered platforms with hazard stripes, a target ring and "L-1".
- A lattice service tower with a beacon on top and an access arm that rises toward the pad.
- Two exact-size boot pockets in the centre.

## Which bots fit

Melvin, Marvella, Yida, Melvin Pro, Luma, Mindi, Murt and Zed. Each was placed in the model standing on the pockets with no overlap.

## Printing

- Flat on the bed, no supports: the steps are chamfered, the lattice holes are diamonds and the arm rises at 45°.
- About 37 mm² of faces steeper than 55° (small edges).
- Volume about 60 cm³. Slice it for the real weight and time.
- Shared helpers are in `../shared/gx.py`.
