# Gablaxy Robot Dog Sprocket

A blocky little robot dog with floppy square ears, a big snout, square paws and an antenna tail. Cubic, like the bots, instead of round like the alien pets.

![Gablaxy Robot Dog Sprocket](preview.jpg)

![Sprocket next to Yida](preview-extra.jpg)

The pictures are 3D renders. Not printed yet.

## Files

| File | What it is |
|---|---|
| `sprocket.stl` | 27 × 62 × 44 mm, at print size (print at 100%). |
| `sprocket.py` | The script that builds the model (manifold3d). Run `python3 sprocket.py` to rebuild the STL. |
| `previews/` | Renders in the eight PLA colours (Orange, Black, Yellow, Red, Pink, Blue, Teal, White). |
| `preview-side.jpg`, `preview-back.jpg` | The side and the back. |
| `preview-extra.jpg` | Next to Yida, for size. |

## What's on it

- A square head with round eyes and raised pupils, floppy ears, a snout with a raised nose and a mouth line.
- Four square legs with paws (toe grooves on each), an antenna tail with a ball on the end.
- Robot details: a hatch with a handle on its back and bolts on its sides.

## Bots

It stands on its own next to any bot. It doesn't attach to one.

## Printing

- Standing on its four paws, no supports. The belly is two pointed vaults that cross between the legs, with roofs at 56° and 55° so the creases where they meet still rise at 46°. The chest, chin and the bottoms of the ears slope at 45° or more. The tail ball has a 45° cone under it.
- About 28 mm² of faces steeper than 55° (the bottom of the nose and the top of the mouth line, each under 1 mm).
- Volume about 27 cm³ if solid.
- Shared helpers are in `../shared/` (`gx.py`).

## Versions

| Version | Change |
| --- | --- |
| 2 | Steeper belly vaults (56° and 55° instead of 45°) and a 45° chest (was 40°). On v1 the creases where the two 45° vaults crossed rose at only 35°, and they came out scuffy under the belly next to the legs. Same size and look. |
| 1 (printed) | First print, pink PLA. Clean on top; a little scuffy under the belly. |

## Real photos

`photos/` holds real photos, cropped to the toy with the camera data removed:

- `sprocket-pink-front.jpg` and `sprocket-pink-quarter.jpg`: the first print (v1), pink PLA, no supports. Clean, with the tail antenna and the belly arch printed in one go.
