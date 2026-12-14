# Gablaxy Alien Pet Pip

A tiny one-eyed alien pet with two bobble antennae and two little feet. About a third of a bot's height.

![Gablaxy Alien Pet Pip](preview.jpg)

The pictures are 3D renders. Not printed yet.

## Files

| File | What it is |
|---|---|
| `pip.stl` | 17 × 17 × 24 mm, at print size (print at 100%). |
| `pip.py` | The script that builds the model (manifold3d). Run `python3 pip.py` to rebuild the STL. |
| `previews/` | Renders in the eight PLA colours (Orange, Black, Yellow, Red, Pink, Blue, Teal, White). |
| `preview-extra.jpg` | Next to Yida, for size. |
| `preview-back.jpg` | The back. |

## What's on it

- One big eye with a round pupil, two antennae with bobbles, two feet and a small engraved smile.

## Bots

It stands on its own next to any bot. It doesn't attach to one.

## Printing

- Standing up, no supports: the body sits on a 45° cone, and the eye and both bobbles have a 45° cone under them.
- It's small: print slowly (or several at once) so each layer has time to cool. The antennae are 2.2 mm thick.
- About 7 mm² of faces steeper than 55° (the inside top of the pupil hole).
- Volume about 3 cm³.
- Shared helpers are in `../shared/` (`gx.py`, `round.py`).
