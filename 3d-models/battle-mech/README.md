# Gablaxy Battle Mech MX-1

A big battle robot that a bot can climb into. The chest has a pointed-arch cockpit: Melvin walks in and stands on the cockpit floor, his boots sitting in two boot pockets, so he pilots the mech from inside.

![Melvin piloting MX-1](preview.jpg)

![MX-1 with its window in](preview-window.jpg)

![MX-1 empty](preview-empty.jpg)

![MX-1 next to Melvin](preview-extra.jpg)

The pictures are 3D renders. Not printed yet.

## Files

| File | What it is |
|---|---|
| `mech.stl` | 124 × 64 × 214 mm, at print size (print at 100%). One piece. |
| `window.stl` | The cockpit window, 58 × 106 × 5 mm, saved lying flat, ready to print. Print it in clear PETG or clear PLA (or any colour for an armour plate). |
| `mech.py` | The script that builds the model (manifold3d). Run `python3 mech.py` to rebuild the STL and check which bots fit the cockpit. |
| `previews/` | Renders in the eight PLA colours, with a bot in the cockpit. |
| `preview-window-slide.jpg`, `preview-window-piece.jpg` | The window sliding in, and on its own. |
| `preview-cockpit.jpg` | Looking down into the cockpit: the boot pockets and the window slot. |
| `preview-side.jpg`, `preview-back.jpg` | The side and the back. |

## What's on it

- Hero shape: a V-shaped chest that is wide at the shoulders, a narrow waist, a wide stance on big boots.
- Cockpit: a pointed arch in the chest with a raised frame, slanted vents on the chest armour beside it.
- Head: visor slit with two lights, cheek guards, a crest and two antennae with balls, like Melvin's.
- Arms: big shoulder pads that flare up to a ridge, elbow guards, fists. A shield with a star on the left arm, a cannon on the right shoulder.
- Back: a backpack with two thrusters, vents and two wing fins that sweep up behind the shoulders.
- Legs: stompy boots, shins that flare out to wide calves, pointed knee armour, heel thrusters, "MX-1" on the left shin.

## Window

A separate flat window protects the pilot. It slides down through a slot in the top of the chest, runs in grooves in the cockpit walls, and sits in a groove in the cockpit floor, 2 mm in front of the pilot's toes. A lip with a finger groove rests on top of the chest, so you can pull it up and out to swap pilots. It is 2 mm thick with 0.2 mm clearance each side.

## Pilots

The pilot stands with its boots pressed into two boot pockets in the cockpit floor (3.5 mm deep, the same press fit as the saucer), so it is locked in place. Fits Melvin, Marvella, Yida, Pro, Mindi, Murt and Zed, with the window in (checked against the STLs). Luma is too wide (61 mm) and stands beside it.

## Printing

- The window prints flat, no supports.
- The mech prints standing up, no supports: the cockpit and the gap between the legs are pointed 45° arches, and every bottom edge (chin, waist, shoulder pads, fists, skirts, shield, backpack) slopes at 45°, and the wing fins at 60°.
- About 225 mm² of faces steeper than 55°, all small (edges of vents and engraving).
- Fits the MK4S bed (214 mm tall of 220 mm). Volume about 480 cm³ if solid, so print it with sparse infill.
- Shared helpers are in `../shared/` (`gx.py`).
