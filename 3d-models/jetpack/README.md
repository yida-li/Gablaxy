# Gablaxy Jetpack J-1

Twin thrusters a crew bot wears on his back.

![Gablaxy Jetpack J-1](preview.jpg)

The pictures are 3D renders. Not printed yet.

## Files

| File | What it is |
|---|---|
| `jetpack.stl` | 33 × 25 × 51 mm, at print size (print at 100%). |
| `jetpack.py` | The script that builds the model (manifold3d). Run `python3 jetpack.py` to rebuild the STL. |
| `previews/` | Renders in the eight PLA colours (Orange, Black, Yellow, Red, Pink, Blue, Teal, White). |
| `preview-extra.jpg` | One more angle. |

## What's on it

- A clip that wraps the back half of the bot's body and stops just behind the arms.
- Two thrusters with nose cones, nozzle bells and bands, joined by a pack with an engraved star.

## Which bots fit

Melvin, Marvella, Yida, Melvin Pro, Luma, Mindi, Murt and Zed. The clip is the exact size of the body (no gap). It's a friction fit with no catch: slide it on from behind and it holds by friction. The nozzles stand on the table next to the bot's feet.

## Printing

- Standing up on the nozzles, no supports: the clip's underside rises at 45° and the nose cones point up.
- Only about 10 mm² of faces steeper than 55°.
- If it's too tight on your printer, scale the X and Y by 101%. Volume about 15 cm³.
- Shared helpers are in `../shared/gx.py`.
