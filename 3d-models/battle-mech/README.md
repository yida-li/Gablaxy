# Gablaxy Battle Mech MX-1

A big battle robot that a bot can climb into, printed in three pieces (legs, body, head) that peg together. The chest has a pointed-arch cockpit: Melvin walks in and stands on the cockpit floor, his boots sitting in two boot pockets, so he pilots the mech from inside. The cockpit is big enough for a pilot wearing the Mecha Helmet or the Pilot Helmet.

![Melvin piloting MX-1 behind the black shield](preview.jpg)

![The three pieces and their pegs](preview-pieces.jpg)

![The pieces as they print](preview-print.jpg)

![Melvin in the Mecha Helmet behind the black shield](preview-helmet.jpg)

![Yida in the Pilot Helmet behind the clear window](preview-helmet-pilot.jpg)

![MX-1 with the black shield in, Melvin looking out through the visor slit](preview-shield.jpg)

![MX-1 with its clear window in](preview-window.jpg)

![MX-1 empty](preview-empty.jpg)

![MX-1 next to Melvin](preview-extra.jpg)

The pictures are 3D renders of the three-piece mech. Not printed yet.

## Files

| File | What it is |
|---|---|
| `mech_legs.stl` | The legs, 70 × 54 × 80 mm, with two pegs on top. Print standing up. |
| `mech_body.stl` | The body (chest, cockpit, arms, back), 124 × 75 × 175 mm, with two peg holes underneath and a peg on top for the head. Print standing up. |
| `mech_head.stl` | The head, 35 × 29 × 36 mm, with a peg hole in the neck. Print standing up. |
| `mech.stl` | The whole mech assembled, 124 × 75 × 247 mm, for renders and the Print Lab. Print the three pieces instead. |
| `shield_in_place.stl` | The shield where it sits in `mech.stl`, for the Print Lab. Print `shield.stl` instead. |
| `shield.stl` | The black armour shield, 58 × 127 × 5 mm, saved lying flat, ready to print. Print it in black. |
| `window.stl` | The cockpit window, 58 × 127 × 5 mm, saved lying flat, ready to print. Print it in clear PETG or clear PLA (or any colour for an armour plate). |
| `mech.py` | The script that builds the model (manifold3d). Run `python3 mech.py` to rebuild the STLs and check which bots fit the cockpit. |
| `previews/` | Renders in the eight PLA colours, with a bot in the cockpit. |
| `preview-helmet.jpg`, `preview-helmet-pilot.jpg` | Pilots wearing the Mecha Helmet (behind the shield) and the Pilot Helmet (behind the window). |
| `preview-shield-full.jpg`, `preview-shield-yida.jpg`, `preview-shield-slide.jpg`, `preview-shield-piece.jpg` | The whole mech with the shield in, Yida behind the shield, the shield sliding in, and the shield on its own. |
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

## Pieces

- Legs, body and head print separately and push together on pegs: two 8 mm pegs on top of the legs go into holes under the body, and a peg on top of the body goes into the neck. The pegs have a 1 mm chamfer and 0.25 mm clearance in their holes, and the holes end in 45° cones so they print without a flat ceiling.
- The legs are 12 mm longer than the first one-piece design, so the cockpit sits higher. The split is at the top of the hips, under the narrow waist.

## Shield

A black armour shield slides into the cockpit in front of the pilot and covers it, except for a visor slit at face height (41 to 66 mm above the pilot's soles), so you see the pilot's eyes and mouth. Below the slit it has engraved armour plates, a centre seam and rivets, and a chevron above. It uses the same slot, grooves and lifting lip as the window, and its details are engraved (not raised) so it slides through the slot.

## Window

The clear window is the other choice for the same slot.

A separate flat window protects the pilot. It slides down through a slot in the top of the chest, runs in grooves in the cockpit walls, and sits in a groove in the cockpit floor, 2 mm in front of the pilot's toes. A lip with a finger groove rests on top of the chest, so you can pull it up and out to swap pilots. It is 2 mm thick with 0.2 mm clearance each side.

## Pilots

The pilot stands with its boots pressed into two boot pockets in the cockpit floor (3.5 mm deep, the same press fit as the saucer), so it is locked in place. Fits Melvin, Marvella, Yida, Pro, Mindi, Murt and Zed, with the shield or the window in (checked against the STLs). Luma is too wide (61 mm) and stands beside it.

The cockpit is 87 mm tall from the floor to the top of the arch and 55 mm deep, so a pilot wearing the Mecha Helmet (56 mm tall, worn 40 mm up) or the Pilot Helmet (50 mm deep) fits with the shield or the window in. `mech.py` checks both helmets on Melvin.

## Printing

- The shield and the window print flat, no supports.
- The legs, body and head each print standing up, no supports: the cockpit and the gap between the legs are pointed 45° arches, and every bottom edge (chin, waist, shoulder pads, fists, skirts, shield, backpack) slopes at 45°, and the wing fins at 60°.
- About 225 mm² of faces steeper than 55° in all, all small (edges of vents and engraving).
- The tallest piece is the body, 175 mm, inside the MK4S (220 mm). Volume about 575 cm³ if solid, so print with sparse infill.
- Shared helpers are in `../shared/` (`gx.py`).
