# Changelog

## 2026-12-23 — The whole lineup, updated

- New `3d-models/pla-all-models.jpg`: a 3D render of all 39 models in the shop (every entry in the Print Lab catalog), including the blocky pets, the aliens, the Omega Warship, the Hornet, Fang and Stomper, and the seven-piece MX-1. The layout is in `3d-models/shared/lineup.py`.
- README: the 3D-printed bots section now lists every model by group (crew, pets and aliens, gear, rides and bases) with its folder, seats and whether it has been printed, plus a grid of real prints. The Print Lab section describes the current game (quick scenes, Construct, all 39 models, seats solved from the meshes).

## 2026-12-23 — MX-1 printed: pin-on arms, press fits and a layer-by-layer print check

- The first one-piece MX-1 body failed: its fists, arm shield and back nozzles started in mid-air and printed as spaghetti. The arms are now separate pieces (`mech_arm_left.stl`, `mech_arm_right.stl`) that join the shoulders with pins (`mech_pins.stl`), with the star shield (`mech_arm_shield.stl`) on a short pin in the left forearm. The shoulder pads slope up 45° from new joint blocks, the back nozzles have fins under them and every flat ledge is gone.
- All pegs and pins are now a 0.0 mm press fit (0.25 mm was loose). The legs are unchanged.
- The two bottom ends of the cockpit frame now grow out of the chest at 45° (thin wedges under them printed ragged).
- New `3d-models/shared/layer_check.py`: slices an STL every 0.15 mm and reports islands (parts that start on air) and small ledges. Every MX-1 piece passes it.
- Mega Melvin: the check found three islands. His belt buckle now sits on top of the belt and his thrusters are cone-shaped exhausts recessed into the backpack. The other crew bots are unchanged.
- Real photos of the teal MX-1 with Yida in the cockpit (`3d-models/battle-mech/photos/`), a new render of the seven pieces, and an updated README.
- Store: the MX-1 product now opens with the five real photos, the old three-piece renders are replaced by the seven-piece render, and the description lists the pin-on arms and arm shield. Print Lab: new MX-1 and Mega Melvin meshes.

## 2026-12-20 — Three battle vehicles: Hornet, Fang and Stomper

- New `3d-models/battle-vehicles/`: the Hornet H-2 battle drone, the Fang F-2 strike fighter and the Stomper W-2 battle walker. Each prints in one piece with no supports and carries two bots in exact-size boot pockets (Hornet and Stomper side by side, Fang one behind the other).
- Renders in the eight PLA colours with two bots riding, plus empty and rear views.
- All three are in the Print Lab, with both seats solved for every crew bot that stands in boot pockets.

## 2026-12-20 — Murt's brows stand out

- Murt's V brows overlapped the top of his eye rims by almost 2 mm, so on a print they blended into the rims. His eyes and lids now sit 2 mm lower and his brows are a little gentler (24 degrees) and shorter, so there is about 0.8 mm of space between each brow and its rim on the print. His gritted teeth moved down 3 mm so they no longer touch the bottom of the rims.
- New `murt.stl` (same size, one solid piece), Print Lab mesh, Build Your Own mad part and previews, and product images.

## 2026-12-20 — Build Your Own Bot: head and arm options, live 3D preview

- New step 4, **Head & arms**: two antennae or one tall one, disc ears or headphones, arms down or waving, and rosy cheeks (on by default for Merry). Every option is a part already printed on a crew bot (Mk. II, Melvin Pro, Luma, Marvella), so every combination prints in one piece with no supports. The request email lists each choice.
- The preview is now a live 3D bot (`assets/build-bot-3d.js`) put together from the real print parts (`assets/build-bot-part-*.js`), with the name on the chest plate. Drag to spin. Without WebGL the page falls back to the 3D render pictures.
- `3d-models/crew/custom_bot.py` builds the print file for a request (`python3 custom_bot.py "NAME" mood --antennae single --ears headphones --arms up --cheeks`) and writes the preview parts (`--parts`).
- Print Lab: the "Build your own" tab is now called **Construct**.

## 2026-12-20 — Brow fixes

- Marvella has no brows again: her model, Print Lab mesh and the Build Your Own merry previews are back to before, with new product images to match.
- Mindi's brows cut into her eye rims. Her eyes now sit 2 mm lower and her frown 1 mm lower, so the 30-degree brows clear the rims by 0.5 mm. New STL, Print Lab mesh, Build Your Own anxious previews and product images.

## 2026-12-20 — A different brow for every mood

- Before, Mindi, Murt and Melvin all had brows tilted the same way (inner end up), so Murt looked sad instead of mad, and Zed and Marvella had none.
- Mindi (anxious): short, steep brows pulled up in the middle. Murt (mad): low V brows, and his lids now slope down toward the nose. Zed (sleepy): flat, relaxed brows. Marvella (merry): raised, arched brows. Melvin is unchanged.
- New STLs for Mindi, Murt, Zed and Marvella (same size, one solid piece), new Print Lab meshes, and the Build Your Own previews re-rendered for the anxious, mad, sleepy and merry moods.
- New product and colour-variant images for Mindi, Murt, Zed and Marvella (`3d-models/crew/previews/colours/`), rendered with the new faces.

## 2026-12-20 — Build Your Own Bot: any alphabet, real previews

- The bot name now takes Latin (with accents), Cyrillic and Greek letters, up to 8, printed in capitals (for example ЮЛІЯ, ZOË, ΖΩΗ). Other alphabets get a note to write the name in the message instead. The request email includes the exact chest text.
- The 45 preview pictures (9 colours x 5 moods) are now 3D renders of the real crew models with a blank chest plate, instead of edited photos of Melvin. The typed name is drawn on the plate as you type, and a summary line shows the choice above the button.

## 2026-12-18 — Pre-launch mode

- New theme setting **Pre-launch mode** (Theme settings → Cart), on by default. Shoppers can still browse and fill their cart, but Checkout is hidden.
- In its place, the cart shows "We're not selling yet" and a **Request this order** form (name, email, pickup or Canada Post, note) that emails the cart contents.
- The cart popup and drawer link to that form instead of Checkout, and the Buy it now / express pay buttons are hidden on product pages.
- To launch: turn the setting off in the theme editor and normal checkout comes back.

## 2026-12-17 — Search descriptions and shipping wording

- Homepage meta description added in `layout/theme.liquid` (used when the store has none set).
- Search descriptions for 19 products that had none; alt text for the real Space Pilot Helmet photo.
- Product pages now say "Free pickup at our Montréal office, or Canada Post shipping within Canada on request" instead of "ships in X days".

## 2026-12-16 — Prices at filament cost, pickup, and shipping requests

- Every product now sells at about the cost of its filament plus the card fee (for example $1.50 for a bot, $1 for Sprocket and the blocky pets).
- The shop location is the Gablaxy office in Montréal, with free local pickup (ready in 2–4 days).
- Checkout is for pickup only. To ship by Canada Post, customers send a request from the cart page (`sections/cart-ship-request.liquid`) with their cart and address; the order is reviewed and they get an emailed invoice with the real postage. The cart's checkout button has a note that links to it.

## 2026-12-16 — Six blocky pets

- Six new square pets in Sprocket's style, each with a generator script, STL, renders in the eight colours and a README: Cube Croc Chomp, Box Bunny Hopper, Turtle-Bot Tank, Penguin Unit Waddle, Pixel Pig Oinky and Snail-Bot Slugger.
- All one piece, watertight and support-free (no face flatter than 44°). Shared helpers in `3d-models/shared/petkit.py`.
- New family render `3d-models/pla-pets.jpg` and a "Blocky pets" section in the README.
- In the store: six new products ($8, eight colours, made to order) in Series Three and The Crew, with the main render first, then the side and back, then a render for each colour linked to its variant.
- In the Print Lab: all six under Series 3 (packed by `printlab_pack.py`; the turtle's key is `turtle` because `tank` is the War Tank), plus a "Blocky pets" preset.

## 2026-12-16 — Sprocket v2

- First real print of Sprocket (pink PLA): two photos added to its product page after the main render, and to `3d-models/robot-dog/photos/`.
- The belly came out a little scuffy, so v2 has steeper belly vaults (56° and 55°) and a 45° chest. The creases between the vaults now rise at 46° instead of 35°. Same size and look.
- New renders in the eight colours, the side, the back and next to Yida (without the black edge strips the old crops had); the store and the Print Lab model use v2.

## 2026-12-15 — The whole lineup on the homepage

- New `sections/wide-picture.liquid`: one image across the page width at its own aspect ratio, with rounded corners and an optional caption.
- On the homepage, the "From code to your desk" section swaps its dark pink photo for a wide 3D render of every model in the shop (`3d-models/pla-all-models.jpg`), captioned as a render. The section's text, steps and button now sit under the picture in a rich-text section.
- The README now opens with a screenshot of the live Candy Galaxy homepage.

## 2026-12-15 — Candy Galaxy theme

- The store moves from the dark "Mission Control" look to **Candy Galaxy**: a violet-to-indigo night sky across the whole site, with stars and planets in the eight PLA colours (`assets/candy-galaxy.svg`), yellow buttons and accents, and a yellow announcement bar.
- New color schemes in `config/settings_data.json`; `assets/mission-control.css` adds the sky layer and makes main-content sections see-through so the sky has no seams.
- Retinted to match: the Print Lab (panels, printer chamber, bed grid), Star Patrol, the homepage hero captions, the 42/yida easter eggs, and the Build Your Own and spaceship request forms.
- `DESIGN.md` and the README describe the new palette. Picked from three mockups (Nebula, Filament, Candy galaxy).

## 2026-12-15 — Melvin's Star Patrol

- New page `/pages/star-patrol`: a little top-down space shooter. Melvin flies one of the five Gablaxy rides (Saucer, Shuttle, Omega Warship, War Tank, Battle Mech MX-1) in any of the eight PLA colours, against space rocks, drones, gunships and mines, with Gloop as the boss every 4th wave. Pips repair the ship and gold crystals power up the weapon. Game over links to the real ride in the store.
- `sections/star-patrol.liquid`, `assets/star-patrol.js`, `templates/page.star-patrol.json`. It reuses the Print Lab's three.js and model files, so it adds no weight to any other page. Best score is kept in the browser. The game pauses when it scrolls out of view or the tab is hidden.

## 2026-12-15 — Battle Mech MX-1: room for helmets

- The cockpit is 21 mm taller and 13 mm deeper, so a pilot wearing the Mecha Helmet or the Pilot Helmet fits, with the shield or the window in (checked against the STLs). The arms, backpack and wings moved up with the taller chest.
- New sizes: assembled 124 × 75 × 247 mm; body 175 mm tall (still fits the MK4S); shield and window 127 mm long. Legs and head unchanged.
- New renders, including Melvin in the Mecha Helmet and Yida in the Pilot Helmet. In the Print Lab both helmets now fit in the mech.

## 2026-12-15 — Print Lab: MX-1 shows its black shield

- The Print Lab draws the black shield in MX-1's cockpit, so the pilot looks out through the visor slit. The shield stays black whatever colour the mech is.
- Helmets only go on a bot where they really fit: the packer checks each helmet against each seat (`hats` on each seat in the catalog). Neither helmet fits in the mech's cockpit or the tank hatch, and the Mecha Helmet doesn't fit in the Escape Pod or Moon Base; there the helmet sits on the desk and the lab says why.
- Items in the catalog can now have parts in their own colour (`PARTS` in `3d-models/shared/printlab_pack.py`); the shield is packed as `assets/print-lab-model-mechshield.js`.

## 2026-12-15 — Battle Mech MX-1: three pieces

- MX-1 now prints in three pieces that push together on pegs: `mech_legs.stl` (80 mm tall), `mech_body.stl` (154 mm) and `mech_head.stl` (36 mm). No more 21 cm one-piece print on the MK4S.
- The legs are 12 mm longer, so the cockpit sits higher. Assembled it is 226 mm tall. All seven pilots still fit, with the shield or the window.
- `mech.stl` is now the assembled mech, for renders and the Print Lab.
- In the store: the MX-1 listing sells the three-piece mech with the shield and the window (five printed parts), with new renders in all eight colours. The Print Lab shows the taller mech, with pilots in the higher cockpit.

## 2026-12-15 — Battle Mech MX-1: black shield

- `3d-models/battle-mech/shield.stl`: a black armour shield that slides into the cockpit like the window and covers the pilot, with a visor slit that shows the pilot's face. Engraved armour plates, seam, rivets and a chevron. Checked on Melvin and Yida; all seven pilots still fit with it in. The clear window stays as the other choice.
- In the store: MX-1 now comes with both the black shield and the clear window, with four new shield pictures. Shipping weight 220 g.

## 2026-12-14 — Battle Mech MX-1: slide-in window

- `3d-models/battle-mech/window.stl`: a separate cockpit window that slides down through a slot in the top of the chest, runs in grooves in the cockpit walls and sits in front of the pilot. Print it flat in clear PETG or PLA. A lip on top lifts it out to swap pilots.
- The chest is 5 mm deeper to make room for the window in front of the pilot's toes. The pilot's boots lock into the boot pockets in the cockpit floor, as on the saucer. All seven pilots still fit with the window in.
- The store product now comes with the window and has new pictures in all eight colours. The Print Lab has the deeper chest (it shows the mech without the window).

## 2026-12-14 — Battle Mech MX-1

- `3d-models/battle-mech/`: MX-1, a 21 cm battle robot with a cockpit in its chest that a bot climbs into (124 × 64 × 214 mm). V-shaped chest, narrow waist, flared shoulder pads, back wing fins, shield, shoulder cannon, thrusters, visor head with antennae. Fits Melvin, Marvella, Yida, Pro, Mindi, Murt and Zed. Prints standing up without supports. Build script, README and 3D renders. Not printed yet.
- In the store as Battle Mech MX-1, 8 colours, in The Hangar, and in the Print Lab (new quick scene: Mech battle).

## 2026-12-14 — Robot dog Sprocket

- `3d-models/robot-dog/`: Sprocket, a blocky robot dog with floppy ears, a snout, square paws and an antenna tail (27 × 62 × 44 mm). Prints standing on its paws without supports. Build script, README and 3D renders. Renders in all eight PLA colours. Not printed yet.
- In the store as Robot Dog Sprocket, 8 colours, in Series Three and The Crew, and in the Print Lab.

## 2026-12-14 — Two new alien pets: Pip and Gloop

- `3d-models/alien-pip/`: Pip, a tiny one-eyed alien with two bobble antennae (17 × 17 × 24 mm).
- `3d-models/alien-gloop/`: Gloop, a big jelly alien with eyes on stalks, waving arms, drips and spots (72 × 51 × 62 mm).
- Both print standing up without supports. Build scripts, READMEs and 3D renders included. Renders in all eight PLA colours. Not printed yet.
- In the store as Alien Pet Pip and Alien Pet Gloop, 8 colours each, in Series Three and The Crew, and in the Print Lab.

## 2026-12-14 — Print Lab: Build your own mode

- The Print Lab has two modes. **Quick scenes** works as before: ready-made scenes you can change. **Build your own** starts empty, and you choose each piece: 1. a ride or home (or just the desk), 2. the crew, 3. gear and extras, 4. colours.
- The choices show what fits: how many seats are left, which bots fit the ride (others stand beside it), and which helmets fit the crew you picked.
- The stats under the printer show only PLA, print time and layers (filament cost, plates and scene price removed).
- Each mode keeps its own scene when you switch. Links to a built scene open in Build your own mode (`?mode=build&scene=…`).

## 2026-12-14 — Print Lab: every product, scene builder

- The Print Lab (`sections/print-lab.liquid`, `assets/print-lab.js`) now has all 26 products: the 13 bots and pets plus every helmet, ride, base and bed.
- Scene builder: add up to 8 pieces by series or by gear type, pick a colour for each, or start from a quick scene (Shuttle crew, Moon mission, Nap time, Repair day, Launch day, Full warship, Pets).
- Bots climb into the free seats that really fit them (solved from the STLs), lie down in the sleep pod and repair bay, and put on helmets and the jetpack. The lab says when something doesn't fit.
- Real print stats for the scene: grams of PLA, print time, layers, filament cost and how many MK4S plates it needs. Numbers marked "~" are estimates for pieces not printed yet.
- Add the whole scene to the cart in one click, copy a link to the scene (`?scene=`), save a picture, and see real print photos of the pieces in it.
- Models are packed by `3d-models/shared/printlab_pack.py` into `assets/print-lab-model-*.js` and `assets/print-lab-catalog.js`, and load only when a piece is picked.

## 2026-12-14 — The store is all PLA now

- The 11 "Mini" products (made from AI-generated art) are set to draft: hidden from the site, still saved in the admin.
- Series One, Two and Three now hold the PLA bots: S1 Melvin and Mk. II; S2 Marvella, Mindi, Murt, Zed, Luma; S3 Melvin Pro, Mega Melvin, Mew, Miao, Yida, Blip. New titles ("Gablaxy Crew: Series …"), descriptions and lineup images (`3d-models/studio/series/`, 3D renders).
- New collection **The Hangar** with all 13 gear products; The Crew is bots only now. Main menu: The Crew, The Hangar, Print Lab, Build Your Own, About.
- New homepage (`templates/index.json`, new section `sections/print-hero.liquid`): real print photos first, then the crew, the three series and the Hangar, Hangar products, how it's made, and the Print Lab. No AI images left on it.
- Announcement bar: the "crew is offline" message now says every bot is printed to order in Montreal.

## 2026-12-14 — Six new galaxy products

- New models, each with a build script, README and renders in the eight PLA colours (not printed yet):
  - `3d-models/escape-pod/`: Escape Pod E-1, a one-bot capsule with a doorway and boot pockets.
  - `3d-models/jetpack/`: Jetpack J-1, twin thrusters that clip on a bot's back.
  - `3d-models/moon-base/`: Moon Base M-1, a dome on a cratered plate with a doorway and boot pockets.
  - `3d-models/launch-pad/`: Launch Pad L-1, a pad with a service tower and boot pockets.
  - `3d-models/planet-pals/`: Planet Pals, three little planets with faces.
  - `3d-models/alien-blip/`: Alien Pet Blip, a three-eyed alien pet.
- Every regular bot (Melvin, Marvella, Yida, Melvin Pro, Luma, Mindi, Murt, Zed) was checked in the pod, base, pad and jetpack.
- Shared helpers: `3d-models/shared/gx.py` and `3d-models/shared/round.py`.
- All six are in the store, 8 colours each.

## 2026-12-14 — Shuttle marked as printed

- Photo of the pink shuttle print in `3d-models/gablaxy-shuttle/photos/shuttle-pink-print.jpg`; the README no longer says "Not printed yet".
- Shuttle G-01 product page: the print photo is now the first picture, plus the two photos of Melvin and Yida riding it in their helmets.

## 2026-12-14 — Pilot helmet v5, Yida photo

- Pilot helmet v5: the mouth opening's edges rise at 60° instead of 45° (the v4 print came out wavy along the visor's bottom edge). Inside unchanged, same fit. `pilot_helmet.stl` regenerated; not printed yet.
- Correction to the entry below: the rough edge in the Sleep Pod photo was the pilot helmet's visor.
- New photo of the pink Yida print: `3d-models/mini-yida/photos/yida-pink-print.jpg`.

## 2026-12-14 — Sleep Pod printed, Yida fits

- The Sleep Pod is printed (pink PLA). Yida fits it standing in the tub and lying in the bed. Two photos in `3d-models/sleep-pod/photos/`, also added to the Sleep Pod and Yida product pages.
- No model change: the rough edge seen on top of the pod in the photo is a helmet's visor, not the pod's hood.

## 2026-12-13 — Yida in the store, free with any order

- New product **Plastic Yida the Cool Bot** ($4, 8 colours, in The Crew), with colour renders in `3d-models/mini-yida/previews/`.
- Automatic discount "Free Yida bot with any order": buy any other product and one Yida is free, Dec 13 to Dec 31, 2026 (11:59 pm Eastern). One per order.
- Announcement bar: "Free Yida bot with every order, until Dec 31. Add him to your cart.", linking to Yida, shown first. Remove it after Dec 31.

## 2026-12-13 — Both tight helmets printed, Yida printed

- The tight (zero-clearance) mecha helmet is printed and fits: Yida wears it, next to Melvin in the tight pilot helmet, both riding the shuttle. Two new photos in `3d-models/mini-helmet-pilot/photos/`, also added to both helmet product pages.
- Yida v3 is printed. The mecha helmet fits him even though the model check said his glasses might rub.

## 2026-12-12 — Every file at print size: load everything at 100%

- The bots used to be saved full size (91.4 mm) and needed 85% in the slicer; Yida got printed too big when that was missed. Now every bot STL is written at print size (77.7 mm tall; Mew 72.7, old Marvella v2 78.5), the same as the helmets, saucer, shuttle and everything else. Load every file at 100% and never scale.
- The scripts default to print size (`melvin.py`, `marvella.py`, `marvella_v3.py`, `mew_sitting.py`, `crew.py`, `yida.py`). The bots are still drawn full size inside the scripts.
- The short-lived `_print.stl` copies are gone: the plain file names are now the print files.
- New `check_sizes.py` checks every bot is 77.7 mm tall, that no full-size file slipped in, and that everything fits the MK4S bed.

## 2026-12-12 — Pilot helmet v4 printed: perfect fit

- The zero-clearance Space Pilot Helmet was printed and is a perfect fit on Melvin, riding the shuttle. The mecha helmet uses the same fit and hasn't been printed yet.

## 2026-12-12 — Yida: hands on hips

- Yida's arms redone from the user's sketch: hands on hips, with the elbows out and a gap next to the body. The crossed forearms are gone and his name is back on his chest.

## 2026-12-12 — New crew bot: Yida

- `3d-models/mini-yida/`: a crew bot with his arms crossed, small eyes behind square glasses and a smirk, built on the shared crew body. Name on his back. Prints upright with no supports at 85%. Not printed yet, not in the store yet.

## 2026-12-12 — Both helmets: zero-clearance fit

- The mecha helmet and the Space Pilot Helmet were both still loose on real prints. They now have zero clearance: the inside is exactly the head and the ear slots are exactly the ears, the same as the 0.0 mm footprint test that gave the best press-fit. The crush ribs are gone. New settings `TIGHT_CAV` and `TIGHT_EAR_GAP` in `helmet_base.py`. The outside is unchanged, so the renders and Print Lab models stay.

## 2026-12-12 — Pilot helmet: tighter fit, real photos

- The first print of the Space Pilot Helmet was loose on Melvin. v3 grips harder: the crush ribs reach 0.26 mm into the head (was 0.1 mm) and the ear slots are tighter (0.05 mm a side, was 0.13 mm). Only the pilot helmet changed; `crush_ribs()` now takes how far the ribs reach.
- Three real photos of the first print, on Melvin in the saucer and the shuttle, added to the product page and to `3d-models/mini-helmet-pilot/photos/`.

## 2026-12-12 — Pilot helmet: no more bridge over the mouth

- First print of the Space Pilot Helmet: clean, except the flat edge over the mouth opening, which had to bridge and came out stringy. The opening now has 45° edges (a nose notch sloping down to the cheeks), so nothing bridges. New renders, store pictures and Print Lab model.

## 2026-12-12 — Snug mecha helmet, pilot helmet in the Print Lab

- The mecha helmet now has the same snug fit as the Space Pilot Helmet: less room around the head and ears, and four crush ribs inside. The first print was a little loose. The new version hasn't been printed yet.
- The snug fit lives in `helmet_base.py` and both helmets use it.
- Print Lab: the helmet is now a choice (no helmet, mecha helmet or pilot helmet) instead of a mecha-helmet checkbox, and the pilot helmet goes in the cart with the bot. New model asset `assets/print-lab-model-pilot.js`.

## 2026-12-12 — Space Pilot Helmet

- New model in `3d-models/mini-helmet-pilot/`: a rounded flight helmet with the visor down over the eyes, for Melvin and the regular crew bots. Not printed yet.
- It fits snugly, unlike the mecha helmet: less room around the head and ears, and four crush ribs inside that grip the head.
- New product, Plastic Space Pilot Helmet ($4), in eight colours.

## 2026-12-12 — The Repair Bay, and both in the store

- New model in `3d-models/repair-bay/`: the Gablaxy Repair Bay R-1, a repair table with a drill arm, a gripper arm, a tool wall, a toolbox, an oil can, a spare gear and a wrench. Not printed yet.
- New products, Plastic Gablaxy Sleep Pod Z-1 and Plastic Gablaxy Repair Bay R-1, $20 each, in eight colours. The bot is sold separately.

## 2026-12-12 — The Sleep Pod

- New model in `3d-models/sleep-pod/`: the Gablaxy Sleep Pod Z-1, a horizontal pod a regular bot lies down in, with a hood over his head. Not printed yet.

## 2026-12-12 — War Tank gun lowered

- The War Tank's main gun now lies level on the deck instead of being raised 45°. It looks cleaner and prints without supports; a thin fin holds it over the sloped front. New renders for every colour.

## 2026-12-12 — The War Tank

- New model in `3d-models/war-tank/`: the Gablaxy War Tank T-1, with an open turret hatch that a regular bot stands in, almost half inside. Not printed yet.
- New product, Plastic Gablaxy War Tank T-1 ($50), in eight colours. The bot is sold separately.

## 2026-12-12 — The Omega Warship

- New model in `3d-models/omega-warship/`: the Gablaxy Omega Warship O-1, a 238 mm flagship with three rising decks and boot pockets for all six regular bots. Not printed yet.
- New product, Plastic Gablaxy Omega Warship O-1 ($100): the warship in the colour you pick with Melvin, Marvella, Mindi, Murt, Zed and Luma, each in their own colour.
- Mew's cover picture is now a pink render that matches the rest of the crew, and every colour on every Plastic product has its picture linked again.

## 2026-12-12 — Gear in the store and in the Print Lab

- The pictures no longer carry a "3D design preview" label. Alt text and product descriptions still say which images are 3D renders.
- Three new made-to-order products in The Crew, eight PLA colours each: Plastic Mecha Helmet ($4), Plastic Melvin's Saucer ($4) and Plastic Gablaxy Shuttle G-01 ($15). The helmet and saucer also show photos of the first real prints.
- The Print Lab now sells gear: the bot, helmet and ride you pick go in the cart together, with each price and a total in the summary.
- The homepage PLA crew lineup uses the new unlabelled picture.

## 2026-12-12 — Every colour has its own picture

- Each bot's eight colours now show a 3D design preview in that colour, so picking a colour on a product page changes the picture (`3d-models/crew/previews/colours/`).
- Marvella's product now uses her 3D design previews, like the rest of the crew.
- Plastic Mew and Plastic Miao now come in all eight colours and are printed to order, like the crew. Real photos stay for the colours already printed.

## 2026-12-11 — The whole crew in the Print Lab and the store

- Seven new printable bots in `3d-models/crew/`: Mindi, Murt, Zed, Luma, Melvin Pro, the tiny Mk. II and the armoured Mega Melvin (2x Melvin, one piece). All support-free, with 3D design previews.
- Eight new made-to-order products in The Crew, eight PLA colours each: Marvella, Mindi, Murt, Zed, Luma and Melvin Pro at $4, Mk. II at $2, Mega Melvin at $25. Photos are labelled 3D design previews until real prints exist (Marvella's are real).
- The Print Lab now has all nine bots, each adding its own product. The helmet and rides grey out for bots they don't fit (Mk. II, Mega Melvin, Melvin Pro's helmet).

## 2026-12-11 — Print Lab and gear for the crew

- New **Print Lab** page in the header: a 3D printer game where you pick Melvin or Marvella, a colour and gear, watch it print layer by layer, then add the bot to the cart.
- Marvella v3 printed successfully: closed happy eyes, smile and cheeks.
- New gear: Melvin's saucer, the mecha helmet (Version C, thick fins) and the Gablaxy Shuttle G-01 (180 mm).
- Boot fit test: 0.00 mm pockets are a perfect fit, now used on the saucer and the shuttle.

## 2026-11-29 — Synced with the live theme

- Brought GitHub up to date with the live Shopify theme (Gablaxy — Mission Control), file by file, verified against Shopify's own checksums.
- Build Your Own page: the contact-form request flow with the store label, price, quantity and Buy buttons removed (theme editor cleanup, 3:46 pm).
- Homepage buttons point at The Crew collection.
- Added the five AI-generated blocks that live in the theme (`blocks/`), including the blog grid used by the page template and the cart-footer CSS.
- Header, variant snippet and layout now match Shopify's formatted copies; English text includes the two edits made in Shopify's language editor.

## 2026-11-28 — Plastic Melvin, Build Your Own and the Gablaxy Prime lore

- Mini Melvin's first print is now in the store as **Plastic Melvin the Prototype** (black PLA, $2, sold out), with a studio photo and real photos.
- New **Build Your Own** page in the header: name, colour and mood picker that sends a free request by email; I reply with a quote or a refusal.
- About page and Melvin's blog post now explain why the metal crew is sold out: Gablaxy Prime, the planet that made them, is offline.
- Added Plastic Melvin photos to `3d-models/mini-melvin/`.
- Synced the repo with the live theme: added `templates/product.custom-request.json` (Build Your Own), and pulled in admin edits to the cart, page, contact, password, search, collections list and customer templates. The form's code is also in `docs/build-your-own-form.liquid`.

## 2026-11-28 — First 3D-printable bot

- Added `3d-models/mini-melvin/`: Mini Melvin as an STL, a sliced Prusa MK4S print file (0.15mm SPEED, Prusament PLA, 85% scale), and the Python script that generates him.

## 2026-11-28 — Mission Control redesign

- Added `DESIGN.md`, the design contract for the store.
- New dark palette and Space Grotesk / Work Sans type through Dawn's theme settings.
- New `mission-control.css` design layer, loaded from `layout/theme.liquid`.
- New **Crew manifest** homepage section (`sections/crew-manifest.liquid`).
- Rebuilt the homepage: hero, crew manifest, series picker, brand story.
- Header logo moved left with a dropdown menu; announcement bar restyled as transmissions.
- Published as the live theme "Gablaxy — Mission Control".

## 2026-11-28 — Initial import

- Started from Shopify Dawn 15.4.0.
- Imported the store's original settings, homepage, header, footer, product and collection templates.
