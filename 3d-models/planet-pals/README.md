# Gablaxy Planet Pals

Three little planets with faces, printed together as a set.

![Gablaxy Planet Pals](preview.jpg)

The pictures are 3D renders. Not printed yet.

## Files

| File | What it is |
|---|---|
| `planet_pals.stl` | 106 × 46 × 30 mm (the three together), at print size (print at 100%). |
| `planet_pals.py` | The script that builds the model (manifold3d). Run `python3 planet_pals.py` to rebuild the STL. |
| `previews/` | Renders in the eight PLA colours (Orange, Black, Yellow, Red, Pink, Blue, Teal, White). |
| `preview-extra.jpg` | One more angle. |

## What's on it

- Ringo: a ringed planet with a groove on the ring.
- Crater: a small moon with five craters on top.
- Stripes: a planet with two raised bands.

## Bots

They aren't made to hold a bot. They're about as tall as a bot's knee to waist.

## Printing

- Flat on the bed, no supports: each planet sits on a 45° cone, and Ringo's ring has a 45° cone under it that runs down to the bed.
- Three separate pieces in one file. About 36 mm² of faces steeper than 55° (the engraved faces).
- Volume about 36 cm³ for all three.
- Shared helpers are in `../shared/` (`gx.py`, `round.py`).
