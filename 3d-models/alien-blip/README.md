# Gablaxy Alien Pet Blip

A round little alien pet with three eyes, an antenna and four stubby feet. About half a bot's height.

![Gablaxy Alien Pet Blip](preview.jpg)

The pictures are 3D renders. Not printed yet.

## Files

| File | What it is |
|---|---|
| `blip.stl` | 43 × 30 × 39 mm, at print size (print at 100%). |
| `blip.py` | The script that builds the model (manifold3d). Run `python3 blip.py` to rebuild the STL. |
| `previews/` | Renders in the eight PLA colours (Orange, Black, Yellow, Red, Pink, Blue, Teal, White). |
| `preview-extra.jpg` | One more angle. |

## What's on it

- Three eyes on top with round pupils, an antenna with a ball on the end.
- Two little arms, four feet and an engraved smile.

## Bots

It stands on its own next to any bot. It doesn't attach to one.

## Printing

- Standing up, no supports: the body sits on a 45° cone, and the eyes, antenna ball and arm tips each have a 45° cone under them.
- About 21 mm² of faces steeper than 55°.
- Volume about 15 cm³.
- Shared helpers are in `../shared/` (`gx.py`, `round.py`).
