# The Gablaxy Store — Shopify theme

The theme for **The Gablaxy Store**, my Shopify store of collectible companion robots: small figures with very specific moods (morose, anxious, sleepy, merry, mad, loving), released in numbered series.

This repo holds the theme's code and its full redesign history. I built the redesign with **Claude Code** as my pair programmer, working directly against the store through Shopify's theme and Admin API tools, and tracked every step here on GitHub.

![The live homepage in the Candy Galaxy theme](docs/screenshots/candy-home.webp)

## Before and after (first redesign)

| Before | After |
| --- | --- |
| ![Homepage before the redesign](docs/screenshots/before-home.webp) | ![Homepage after the redesign](docs/screenshots/after-home.webp) |
| Stock Dawn layout: a text headline and three collection tiles on white and olive green. | **Mission Control**: a dark ship's console where every bot is a crew member with a file. |

| Product page | Catalog | Mobile |
| --- | --- | --- |
| ![Product page](docs/screenshots/after-product.webp) | ![Catalog page](docs/screenshots/after-catalog.webp) | ![Mobile homepage](docs/screenshots/after-home-mobile.webp) |

## Candy Galaxy (December 2026)

Once the store became a line of PLA prints in eight colours, the dark console felt too plain, so the theme moved from **Mission Control** to **Candy Galaxy**: a violet night sky with stars and planets in the same eight PLA colours the bots are printed in, and PLA yellow as the accent. Type, layout and components stay the same.

| Area | Change |
| --- | --- |
| Colours | New Dawn color schemes in `config/settings_data.json`: a fixed violet-to-indigo sky gradient (`#2A145E` → `#0E1640`), Hull `#2C1A6E`, Panel `#38228A`, Starlight text `#F6F2FF`, yellow buttons and accents (`#F2C51D` with `#2A145E` text) |
| The sky | [`assets/candy-galaxy.svg`](assets/candy-galaxy.svg): stars and eight planets (orange, teal and red ones with rings) on a fixed layer behind the whole page, kept to the margins so they never sit behind text |
| Seamless sections | Main-content sections on the page scheme are transparent, so the sky runs from header to footer; the header is the sky at 82% with a blur |
| Announcement bar | Yellow, on the `inverse` scheme |
| Whole lineup | [`sections/wide-picture.liquid`](sections/wide-picture.liquid) shows a wide 3D render of every model above "From code to your desk" |
| Print Lab, Star Patrol, easter eggs, Build Your Own | Retinted from teal and near-black to the violet sky and yellow |

![The Candy Galaxy direction, mocked up on the homepage hero with real print photos](docs/screenshots/candy-galaxy-mockup.webp)

*The Candy Galaxy mockup that was picked (the hero with real print photos). The screenshots further down show the first redesign, Mission Control.*

Two other directions were mocked up first ("Nebula", soft colour clouds on black, and "Filament", eight filament ribbons); Candy Galaxy won. The full colour table is in [`DESIGN.md`](DESIGN.md).

## What changed in the first redesign

| Area | Change |
| --- | --- |
| Design system | Wrote [`DESIGN.md`](DESIGN.md), a design contract with brand, color and type tokens, components, dos and don'ts and motion rules |
| Colors & type | Dark palette (Void `#070A10`, Hull `#0F1520`, Signal cyan `#3FE0D8`, replaced by Candy Galaxy in December 2026) set through Dawn's color schemes; Space Grotesk + Work Sans from the Shopify font library |
| Homepage | Full-bleed hero, a new **Crew manifest** section, a series picker and a brand story section |
| New section | [`sections/crew-manifest.liquid`](sections/crew-manifest.liquid): each bot gets a unit code and mood line, editable in the theme editor; the first bot can be featured at 2×2; unset prices are hidden |
| Styles | [`assets/mission-control.css`](assets/mission-control.css): a design layer on top of Dawn (monospace metadata, glow on hover, hero gradient, reduced-motion support) |
| Header & footer | Logo left, dropdown menu, transmission-style announcement bar, dark footer |

Everything stays editable in Shopify's theme editor: copy, products and images are settings and blocks, not hard-coded.

## How it was built

1. **Started from Shopify's Dawn 15.4.0** (open source, MIT) so every customization shows up as a clean diff.
2. **Read the store's data** (the products, series and product photos at the time) through the Shopify Admin GraphQL API to design around real content.
3. **Pitched three directions** and picked *Mission Control*, then wrote `DESIGN.md` before touching code.
4. **Built in the theme sandbox** with Claude Code: Liquid section, CSS, JSON templates and theme settings.
5. **Reviewed with screenshots** at desktop (1440px) and mobile (390px), fixed contrast and layout issues, and checked every file matched between Shopify and this repo.
6. **Saved as a theme version** in Shopify, ready to publish.

Follow along in the [commit history](../../commits/main): each step of the redesign is its own commit.

## 3D-printed bots

The original metal crew was forged on **Gablaxy Prime**, which is currently offline (the lore: nobody paid the factory's electricity bill, and the metal-bot technology is lost until it reboots). So every metal companion is sold out, and the crew is being rebuilt here on Earth, printed at home on a Prusa MK4S. Every model is generated from a Python script (built with Claude Code, with manifold3d), so sizes and details are parameters, not a hand-sculpted mesh.

![3D render of every model in the shop in the eight PLA colours](3d-models/pla-all-models.jpg)

*3D render of the whole lineup: 39 models, from 2 cm Pip to the 25 cm Battle Mech MX-1.*

Everything prints with no supports and no brim. Bots stand in **boot pockets** (exact-size, 0.00 mm, a press fit found with the [boot fit test](3d-models/boot-fit-test/)), so they lock into every ride and base. Before a model ships, [`3d-models/shared/layer_check.py`](3d-models/shared/layer_check.py) slices it every 0.15 mm the way the printer does and flags any part that would start on thin air.

### Real prints

| MX-1 with Yida | Plastic Melvin | Mini Marvella (v3) | Sleeping Miao | Sitting Mew |
| --- | --- | --- | --- | --- |
| ![Real teal PLA print of the Battle Mech MX-1 with a pink Yida in the cockpit](3d-models/battle-mech/photos/mx1-teal-print-yida-cockpit.jpg) | ![Plastic Melvin held in a hand](3d-models/mini-melvin/plastic-melvin-in-hand.jpg) | ![Mini Marvella v3 standing in Melvin's Saucer](3d-models/mini-marvella/v3-print-on-saucer.jpg) | ![Sleeping Miao, printed in pink](3d-models/mini-miao-sleeping/first-print.jpg) | ![Sitting Mew, printed in pink](3d-models/mini-mew-sitting/first-print.jpg) |

| Sprocket | Sleep Pod | Saucer | Mecha Helmet | Shuttle |
| --- | --- | --- | --- | --- |
| ![Sprocket the robot dog, printed in pink](3d-models/robot-dog/photos/sprocket-pink-quarter.jpg) | ![Yida lying in the Sleep Pod, printed in pink](3d-models/sleep-pod/photos/yida-sleep-pod-lying.jpg) | ![Melvin's Saucer, printed in pink](3d-models/melvins-saucer/first-print.jpg) | ![The mecha helmet, printed in pink](3d-models/mini-helmet-mecha/first-print.jpg) | ![The Gablaxy Shuttle, printed in pink](3d-models/gablaxy-shuttle/photos/shuttle-pink-print.jpg) |

### The crew

| Bot | Folder | Printed |
| --- | --- | --- |
| Melvin the Prototype | [`mini-melvin/`](3d-models/mini-melvin/) | Yes, black and pink |
| Marvella the Merry Bot | [`mini-marvella/`](3d-models/mini-marvella/) | Yes, v3 in pink (v1 and v2 failures logged) |
| Mindi, Murt, Zed, Luma, Melvin Pro, Mk. II, Mega Melvin | [`crew/`](3d-models/crew/) | Not yet |
| Yida the Cool Bot | [`mini-yida/`](3d-models/mini-yida/) | Yes, pink |
| Mew the Rat Robot (sitting) | [`mini-mew-sitting/`](3d-models/mini-mew-sitting/) | Yes, pink |
| Miao the Cosmic Cat (sleeping) | [`mini-miao-sleeping/`](3d-models/mini-miao-sleeping/) | Yes, pink |
| Build Your Own bot (name, mood, antennae, ears, arms, cheeks) | [`crew/custom_bot.py`](3d-models/crew/custom_bot.py) | Printed to order |

### Pets and aliens

| Model | Folder | Printed |
| --- | --- | --- |
| Sprocket the robot dog | [`robot-dog/`](3d-models/robot-dog/) | Yes, pink (v2 has steeper belly vaults) |
| Chomp, Hopper, Tank the Turtle-Bot, Waddle, Oinky, Slugger | [`cube-croc/`](3d-models/cube-croc/), [`box-bunny/`](3d-models/box-bunny/), [`turtle-bot/`](3d-models/turtle-bot/), [`penguin-unit/`](3d-models/penguin-unit/), [`pixel-pig/`](3d-models/pixel-pig/), [`snail-bot/`](3d-models/snail-bot/) | Not yet |
| Blip, Pip and Gloop (aliens) | [`alien-blip/`](3d-models/alien-blip/), [`alien-pip/`](3d-models/alien-pip/), [`alien-gloop/`](3d-models/alien-gloop/) | Not yet |

The blocky pets share helpers in `3d-models/shared/petkit.py`: every surface is 44° or steeper, checked by the generator.

### Gear, rides and bases

| Model | Folder | Seats | Printed |
| --- | --- | --- | --- |
| Mecha Helmet (Version C) | [`mini-helmet-mecha/`](3d-models/mini-helmet-mecha/) | Worn | Yes, pink |
| Pilot Helmet | [`mini-helmet-pilot/`](3d-models/mini-helmet-pilot/) | Worn | Yes |
| Jetpack J-1 | [`jetpack/`](3d-models/jetpack/) | Worn | Not yet |
| Melvin's Saucer | [`melvins-saucer/`](3d-models/melvins-saucer/) | 1 | Yes, pink |
| Gablaxy Shuttle G-01 | [`gablaxy-shuttle/`](3d-models/gablaxy-shuttle/) | 2 | Yes, pink |
| Battle Mech MX-1 (7 pieces, pin-on arms) | [`battle-mech/`](3d-models/battle-mech/) | 1, in the chest cockpit | Yes, teal, with a black shield |
| War Tank T-1 | [`war-tank/`](3d-models/war-tank/) | 1 | Not yet |
| Omega Warship O-1 | [`omega-warship/`](3d-models/omega-warship/) | 6 | Not yet |
| Hornet H-2 drone, Fang F-2 fighter, Stomper W-2 walker | [`battle-vehicles/`](3d-models/battle-vehicles/) | 2 each | Not yet |
| Escape Pod E-1, Moon Base M-1, Launch Pad L-1 | [`escape-pod/`](3d-models/escape-pod/), [`moon-base/`](3d-models/moon-base/), [`launch-pad/`](3d-models/launch-pad/) | 1 each | Not yet |
| Sleep Pod Z-1 | [`sleep-pod/`](3d-models/sleep-pod/) | 1, lying down | Yes, pink |
| Repair Bay R-1 | [`repair-bay/`](3d-models/repair-bay/) | 1, lying down | Not yet |
| Planet Pals | [`planet-pals/`](3d-models/planet-pals/) | Display | Not yet |

Shopify ignores the `3d-models/` folder, so it lives alongside the theme without affecting the store.

## Build Your Own

The store has a **Build Your Own** page (linked in the header): visitors name their bot (up to 8 characters, printed on the chest plate), pick a body colour (sparkly black, silver, gold, pink) and one of five moods (morose, anxious, sleepy, mad, merry), and send a free request. Each request arrives by email; I reply with a refusal, or an acceptance with a price quote, and print accepted bots to order.

It's a product (`build-your-own-bot`) on its own template, with a Custom liquid block that renders Shopify's built-in contact form, styled to match the theme.

## Print Lab

A small 3D printer game at [gablaxy.com/pages/print-lab](https://gablaxy.com/pages/print-lab), linked in the header. Visitors pick a bot, pet, helmet, ride or base and a filament colour, then watch a virtual Prusa bed print it layer by layer and put the scene together, with the bot standing in its boot pockets, wearing a helmet or lying in a bed. **Quick scenes** are ready-made pairings; **Construct** lets visitors build their own. **Add the whole scene to cart** adds each model's own product in the chosen colours, printed to order.

All 39 models in the shop are in it, from the same STLs that get printed:

- `3d-models/shared/printlab_pack.py` packs every STL into a small base64 mesh (`assets/print-lab-model-*.js`) and solves the seats from the meshes themselves: each bot is lowered into each ride or base until it rests in the boot pockets with no overlap (beds: it lies on its back and slides along), and each helmet is checked in each seat. It writes everything to `assets/print-lab-catalog.js` with sizes, grams, print minutes and layer counts.
- `sections/print-lab.liquid`: markup, styles and editable copy. `assets/print-lab.js`: the game, built with three.js (`assets/print-lab-three.min.js`, r128) and the cart AJAX API. Models load only when picked.
- `templates/page.print-lab.json`: the page template.

## Star Patrol

A little space shooter at [gablaxy.com/pages/star-patrol](https://gablaxy.com/pages/star-patrol), linked in the header. Melvin picks a ride from the Gablaxy hangar and flies it against waves of space rocks, drones, gunships and mines. Every 4th wave, Gloop shows up hungry as the boss.

![Melvin's Star Patrol: the hangar, a wave of rocks, and Gloop the boss](docs/screenshots/star-patrol.webp)

| Ride | Speed | Weapon | Special |
| --- | --- | --- | --- |
| Saucer | Fast | Rapid fire | Nova (clears the bullets on screen) |
| Shuttle | Medium | Twin lasers | Nova |
| Omega Warship | Slow | Spread shot | Nova |
| War Tank | Slow | Shells that go through enemies | Nova |
| Battle Mech MX-1 | Medium | Twin shots | Shield that blocks bullets |

- Every ride comes in the eight PLA colours and is the real 3D model from `3d-models/`, with Melvin in the seat the Print Lab uses. Pips repair the ship and gold crystals power up the weapon.
- Drag to fly (or arrow keys / WASD), shots fire on their own, Space or the round button for the special, P to pause. The best score is kept in the browser.
- Game over links to the real ride in the store.
- `sections/star-patrol.liquid`: markup, styles and the editable text under the game.
- `assets/star-patrol.js`: the game, built with three.js. It reuses the Print Lab's `print-lab-three.min.js` and `print-lab-model-*.js`, so it adds nothing to any other page, and the files are already cached for anyone who opened the Print Lab. It pauses when it scrolls out of view or the tab is hidden.
- `templates/page.star-patrol.json`: the page template.

## Skills on display

- Shopify theme development: Liquid, section and block schemas, JSON templates, theme settings and color schemes
- Shopify Admin GraphQL API
- JavaScript and WebGL (three.js), Shopify cart AJAX API, a small browser game
- Responsive CSS, accessibility (contrast, focus states, reduced motion)
- Design systems and UI design
- Git and GitHub workflow
- 3D modeling in code (Python, manifold3d) and 3D printing (PrusaSlicer, Prusa MK4S)
- AI-assisted development with Claude Code

## Repo layout

```
assets/      CSS and JS (mission-control.css is the redesign layer)
config/      Theme settings: colors, fonts, cards, buttons
layout/      theme.liquid wrapper
sections/    Page sections, including crew-manifest.liquid, print-lab.liquid and star-patrol.liquid
snippets/    Reusable Liquid pieces
templates/   JSON templates for each page type
locales/     Translations
DESIGN.md    The design contract
docs/        Screenshots for this README
3d-models/   Printable bots (ignored by Shopify)
```

## Run it locally

With the [Shopify CLI](https://shopify.dev/docs/api/shopify-cli) installed:

```bash
shopify theme dev --store your-store.myshopify.com
```

## Notes

- The store also has a few features that live only in Shopify for now: two AI-generated blocks (on the cart page and a blog page) and small edits to the header and English translations. The cart and page templates here are Dawn's defaults until those files are exported.
- Based on [Shopify Dawn](https://github.com/Shopify/dawn), © Shopify, MIT license (see [`LICENSE.md`](LICENSE.md)). The Gablaxy Store's own design, copy and product imagery are not covered by that license.
