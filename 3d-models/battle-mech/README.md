# Gablaxy Battle Mech MX-1

A big battle robot that a bot can climb into. It prints in seven pieces with no supports: legs, body, head, two arms, an arm shield and the pins. The pieces press-fit together. The chest has a pointed-arch cockpit: Melvin walks in and stands on the cockpit floor, his boots sitting in two boot pockets, so he pilots the mech from inside. The cockpit is big enough for a pilot wearing the Mecha Helmet or the Pilot Helmet.

## Real prints

![Real teal PLA print of MX-1 with Yida looking out through the black shield's visor](photos/mx1-teal-print-yida-shield.jpg)

![Real teal PLA print of MX-1 with Yida standing in the open cockpit](photos/mx1-teal-print-yida-cockpit.jpg)

![Real teal PLA print of MX-1 with the black shield in](photos/mx1-teal-print-shield-in.jpg)

![Real teal PLA print of MX-1 with the cockpit open and the shield beside it](photos/mx1-teal-print-open.jpg)

![Real teal PLA print of the MX-1 head, arms, arm shield and pins](photos/mx1-teal-print-parts.jpg)

Printed on a Prusa MK4S (0.15 mm, Prusament PLA), no supports and no brim. Yida is the pilot.

## Renders

![3D render of Melvin piloting MX-1 behind the black shield](preview.jpg)

![3D render of the seven MX-1 pieces as they print](preview-pieces.jpg)

![Melvin in the Mecha Helmet behind the black shield](preview-helmet.jpg)

![Yida in the Pilot Helmet behind the clear window](preview-helmet-pilot.jpg)

![MX-1 with the black shield in, Melvin looking out through the visor slit](preview-shield.jpg)

![MX-1 with its clear window in](preview-window.jpg)

![MX-1 empty](preview-empty.jpg)

![MX-1 next to Melvin](preview-extra.jpg)

The renders below the real prints show the mech before the arms became separate pieces; they look the same once it is put together.

## Files

| File | What it is |
|---|---|
| `mech_legs.stl` | The legs, 70 × 54 × 80 mm, with two pegs on top. Print standing up. |
| `mech_body.stl` | The body (chest, cockpit, shoulder joints, cannon, back), 124 × 75 × 175 mm, with two peg holes underneath, a peg on top for the head and two pin holes in each shoulder joint. Print standing up. |
| `mech_arm_left.stl`, `mech_arm_right.stl` | The arms, 16 × 30 × 84 mm each. Print standing on the fist. The left arm has a third pin hole for the arm shield. |
| `mech_arm_shield.stl` | The star shield for the left arm, 50 × 44 × 5 mm. Print flat. |
| `mech_pins.stl` | Five pins: four long ones join the arms to the shoulders, a short one joins the arm shield to the left forearm. |
| `mech_head.stl` | The head, 35 × 29 × 36 mm, with a peg hole in the neck. Print standing up. |
| `mech.stl` | The whole mech assembled, 124 × 75 × 247 mm, for renders and the Print Lab. Print the three pieces instead. |
| `shield_in_place.stl` | The shield where it sits in `mech.stl`, for the Print Lab. Print `shield.stl` instead. |
| `shield.stl` | The black armour shield, 58 × 127 × 5 mm, saved lying flat, ready to print. Print it in black. |
| `window.stl` | The cockpit window, 58 × 127 × 5 mm, saved lying flat, ready to print. Print it in clear PETG or clear PLA (or any colour for an armour plate). |
| `mech.py` | The script that builds the model (manifold3d). Run `python3 mech.py` to rebuild the STLs and check which bots fit the cockpit. |
| `photos/` | Real prints. |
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

- Legs, body and head push together on pegs: two 8 mm pegs on top of the legs go into holes under the body, and a peg on top of the body goes into the neck. The pegs have a 1 mm chamfer and **0.0 mm** clearance (a press fit, like the boot pockets: 0.25 mm was loose on the MK4S), and the holes end in 45° cones so they print without a flat ceiling.
- The arms are separate so the body has nothing hanging in mid-air. Each arm joins its shoulder with two 6 mm pins in sideways holes (0.0 mm clearance, teardrop-topped). The shoulder pads slope up 45° from the joint blocks on the chest. The arm shield presses onto a short pin in the left forearm.
- To put it together: legs into the body, two pins into each shoulder, press the arms on, the short pin and the arm shield on the left forearm, then the head. If a pin is too tight, sand it lightly.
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
- The legs, body, head and arms each print standing up, no supports and no brim: the cockpit and the gap between the legs are pointed 45° arches, every bottom edge (chin, waist, shoulder pads, fists, skirts, backpack, thruster nozzles) slopes at 45°, and the wing fins at 60°.
- Every piece passes `../shared/layer_check.py`, which slices it every 0.15 mm like the printer does and flags anything that starts on air. The first one-piece print failed there (fists, arm shield and back nozzles printed as spaghetti), which is why the arms are now separate.
- For a smooth top on the cockpit shield, print it at 100 % infill (or 8 top layers): over sparse infill the big flat top can come out patchy.
- The tallest piece is the body, 175 mm, inside the MK4S (220 mm). Volume about 575 cm³ if solid, so print with sparse infill.
- Shared helpers are in `../shared/`: `gx.py` and `layer_check.py`.
