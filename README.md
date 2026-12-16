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
2. **Read the store's data** (11 products, 3 series, product photos) through the Shopify Admin GraphQL API to design around real content.
3. **Pitched three directions** and picked *Mission Control*, then wrote `DESIGN.md` before touching code.
4. **Built in the theme sandbox** with Claude Code: Liquid section, CSS, JSON templates and theme settings.
5. **Reviewed with screenshots** at desktop (1440px) and mobile (390px), fixed contrast and layout issues, and checked every file matched between Shopify and this repo.
6. **Saved as a theme version** in Shopify, ready to publish.

Follow along in the [commit history](../../commits/main): each step of the redesign is its own commit.

## 3D-printed bots

The original metal crew was forged on **Gablaxy Prime**, which is currently offline (the lore: nobody paid the factory's electricity bill, and the metal-bot technology is lost until it reboots). So every metal companion is sold out, and the crew is being rebuilt here on Earth, printed at home on a Prusa MK4S. Each bot is generated from a Python script (built with Claude Code), so sizes and details are parameters, not a hand-sculpted mesh.

![The PLA crew: Melvin, Mew and Miao in pink, black and teal](3d-models/pla-crew-colours.jpg)

*The PLA crew so far: Melvin, Mew and Miao, each printed in pink, black and teal with no supports.*

| Bot | Status | Files |
| --- | --- | --- |
| [Plastic Melvin the Prototype](3d-models/mini-melvin/) | Success: printed in black and in pink; in the store ($4, sold out) | STL, MK4S print file, generator script, photos |
| [Mini Marvella the Merry Bot](3d-models/mini-marvella/) | Success with v3: rebuilt on Melvin's body with a happy face, printed in pink (v1 and v2 failures logged) | STL, generator script, photos |
| [Mini Miao the Cosmic Cat, sleeping](3d-models/mini-miao-sleeping/) | Success: first print done in pink, no supports | STL, generator script, photos |
| [Mini Mew the Rat Robot, sitting](3d-models/mini-mew-sitting/) | Success: first print done in pink, no supports | STL, generator script, photos |

| Plastic Melvin | Mini Marvella (v3) | Sleeping Miao | Sitting Mew |
| --- | --- | --- | --- |
| ![Plastic Melvin held in a hand](3d-models/mini-melvin/plastic-melvin-in-hand.jpg) | ![Mini Marvella v3 standing in Melvin's Saucer](3d-models/mini-marvella/v3-print-on-saucer.jpg) | ![Sleeping Miao, printed in pink](3d-models/mini-miao-sleeping/first-print.jpg) | ![Sitting Mew, printed in pink](3d-models/mini-mew-sitting/first-print.jpg) |

### Gear for the crew

Accessories that fit Melvin and Marvella v3 (same head and boots).

| Gear | Status | Files |
| --- | --- | --- |
| [Melvin's Saucer](3d-models/melvins-saucer/) | Success: printed in pink; boot pockets now exact-size for a press fit | STL, generator script, photos |
| [Mecha Helmet, Version C](3d-models/mini-helmet-mecha/) | Success: printed in pink and fits; thicker fins for the next print | STL, generator script, photos |
| [Gablaxy Shuttle G-01](3d-models/gablaxy-shuttle/) | Designed, not printed yet (180 mm, one piece on the MK4S) | STL, generator script, preview |
| [Boot fit test](3d-models/boot-fit-test/) | Done: 0.00 mm (exact size) is a perfect fit, now used by the saucer and the shuttle | STL, generator script |

| Saucer | Helmet | Marvella geared up |
| --- | --- | --- |
| ![Melvin's Saucer, printed in pink](3d-models/melvins-saucer/first-print.jpg) | ![The mecha helmet, printed in pink](3d-models/mini-helmet-mecha/first-print.jpg) | ![Marvella with the helmet, in the saucer](3d-models/mini-helmet-mecha/marvella-helmet-saucer.jpg) |

### Blocky pets

Square little creatures in the same style as Sprocket the robot dog: each one prints in one piece, standing on its own base, with no supports (every surface is 44° or steeper, checked by the generator). The shared helpers are in `3d-models/shared/petkit.py`.

![3D render of the blocky pets in the eight PLA colours](3d-models/pla-pets.jpg)

*3D render of the pets with [Sprocket](3d-models/robot-dog/) in the middle. Designed, not printed yet.*

| Pet | What it is |
| --- | --- |
| [Robo-Cat Bolt](3d-models/robo-cat/) | A blocky robot cat sitting up, with triangle ears, big round eyes, whiskers and a tail shaped like a USB cable with the plug on the end. |
| [Cube Croc Chomp](3d-models/cube-croc/) | A long, low blocky crocodile with dice eyes on top of its head, a toothy jaw line, spikes down its back and a stepped tail. |
| [Box Bunny Hopper](3d-models/box-bunny/) | A blocky robot bunny sitting up, with two very tall square ears, round eyes, buck teeth, big flat back feet and a cube pompom tail. |
| [Turtle-Bot Tank](3d-models/turtle-bot/) | A blocky robot turtle with a stepped shell like a little pyramid, a square head resting its chin on the floor, four flipper feet and a stubby tail. |
| [Penguin Unit Waddle](3d-models/penguin-unit/) | A tall blocky robot penguin with a visor for eyes, a beak, flippers, a belly panel, flat feet and a little antenna. |
| [Pixel Pig Oinky](3d-models/pixel-pig/) | A wide blocky robot pig on four stubby legs, with a square snout and two nostrils, pixel eyes, pointy ears and a corkscrew tail. |
| [Owl Drone Hoot](3d-models/owl-drone/) | A square robot owl with huge round eye lenses, a pointed beak, ear tufts, folded wings and two little propellers on top. |
| [Cube Fish Bubbles](3d-models/cube-fish/) | A cube fish turned on its corner, on a seaweed stand on a little seabed, with a swept-up tail fin, a top fin, a round eye and two bubbles. |
| [Snail-Bot Slugger](3d-models/snail-bot/) | A long flat robot snail with a cube shell (a square spiral on each side), eyes on two stalks and a little antenna. |
| [Mini Mammoth Unit](3d-models/mini-mammoth/) | A big blocky robot mammoth with flat square ears, square tusks that curl up from the floor, a stepped trunk and a tuft of hair. |

Shopify ignores the `3d-models/` folder, so it lives alongside the theme without affecting the store.

## Build Your Own

The store has a **Build Your Own** page (linked in the header): visitors name their bot (up to 8 characters, printed on the chest plate), pick a body colour (sparkly black, silver, gold, pink) and one of five moods (morose, anxious, sleepy, mad, merry), and send a free request. Each request arrives by email; I reply with a refusal, or an acceptance with a price quote, and print accepted bots to order.

It's a product (`build-your-own-bot`) on its own template, with a Custom liquid block that renders Shopify's built-in contact form, styled to match the theme.

## Print Lab

A small 3D printer game at [gablaxy.com/pages/print-lab](https://gablaxy.com/pages/print-lab), linked in the header. Visitors pick one of the nine crew bots, a filament colour and gear (the mecha helmet, the saucer or the shuttle), then watch a virtual Prusa bed print it layer by layer and put it together. **Add bot to cart** adds that bot's own product in the chosen colour, printed to order. Gear is shown as coming soon.

| Bot | Product | Price | Helmet | Saucer and shuttle |
| --- | --- | --- | --- | --- |
| Melvin | Plastic Melvin the Prototype | $4 | yes | yes |
| Marvella | Plastic Marvella the Merry Bot | $4 | yes | yes |
| Mindi | Plastic Mindi the Anxious Bot | $4 | yes | yes |
| Murt | Plastic Murt the Mad Bot | $4 | yes | yes |
| Zed | Plastic Zed the Sleepy Bot | $4 | yes | yes |
| Luma | Plastic Luma the Loving Bot | $4 | yes | yes |
| Melvin Pro | Plastic Melvin Pro the Enhanced Grump | $4 | no, headphones | yes |
| Mk. II | Plastic Melvin Mk. II | $2 | no, too tiny | no |
| Mega Melvin | Plastic Mega Melvin the Grandly Disappointed Bot | $25 | no, too big | no |

- `sections/print-lab.liquid`: markup, styles and editable copy. Each bot is a block in the theme editor (name, mood, product, 3D model, which gear fits); the filament swatches come from that bot's product colour variants.
- `assets/print-lab.js`: the game, built with three.js (`assets/print-lab-three.min.js`, r128) and the cart AJAX API. Models load only when a bot is picked. Link straight to a bot with `?bot=mega` (or `mk2`, `pro`, `luma`, …).
- `assets/print-lab-model-*.js`: the real STLs from `3d-models/`, simplified and packed as small base64 meshes.
- `templates/page.print-lab.json`: the page template with the nine bot blocks.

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
