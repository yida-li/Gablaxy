# Gablaxy Penguin Unit Waddle

A tall blocky robot penguin with a visor for eyes, a beak, flippers, a belly panel, flat feet and a little antenna. One of the blocky robot pets, the same family as Sprocket the robot dog.

![Gablaxy Penguin Unit Waddle](preview.jpg)

The pictures are 3D renders. Not printed yet.

## Files

| File | What it is |
|---|---|
| `waddle.stl` | 29 × 24 × 56 mm, at print size (print at 100%). |
| `waddle.py` | The script that builds the model (manifold3d). Run `python3 waddle.py` to rebuild the STL. |
| `previews/` | Renders in the eight PLA colours (Orange, Black, Yellow, Red, Pink, Blue, Teal, White). |
| `preview-side.jpg`, `preview-back.jpg` | The side and the back. |

## What's on it

- A visor across its face with two light bars inside, and a beak.
- A belly panel with lines, two flippers with feather grooves, flat feet with toe grooves.
- An antenna with a ball on top, and a hatch on its back.

## Bots

It stands on its own next to any bot. It doesn't attach to one.

## Printing

- Standing on its feet, no supports. The visor has a 45° roof, the beak and belly panel have 45° undersides, and the flippers rise at 60°.
- One solid piece, watertight. Volume about 20 cm³ if solid.
- Shared helpers are in `../shared/` (`gx.py` and `petkit.py`, the parts all the pets share).
