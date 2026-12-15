# DESIGN.md — The Gablaxy Store

The design contract for this theme. Any change to global styles (color, type, buttons, cards) is written back here.

## Brand overview

- **What we sell:** collectible companion robots, small figures with big, very specific moods (morose, anxious, sleepy, merry, mad, loving), released in numbered series.
- **Who buys:** people who like desk toys, designer collectibles, sci-fi humour and gifts with a personality.
- **How it should feel:** like a toy-box galaxy: a violet night sky with planets in the same eight PLA colours the bots are printed in. Playful, bright, a little funny. The bots are the stars; the sky is their home.

## Design thesis

**Candy Galaxy: a violet sky full of PLA-coloured planets, where every bot is a crew member with a file.**

(Until December 2026 the theme was "Mission Control", a near-black console with teal accents. Candy Galaxy keeps its type, layout and components and changes the colours and the sky.)

## Colors

Colors are set as Dawn color schemes in `config/settings_data.json`. Component code never uses raw hex for brand color.

| Name | Value | Scheme / token | Role |
| --- | --- | --- | --- |
| Sky | `#2A145E` → `#3B1B7A` → `#1B2A74` → `#0E1640` (160°) | `background-1` and `accent-3` background gradient | Page background, one fixed gradient for the whole page |
| Sky (solid) | `#24145E` | `background-1` background | Fallback and drawers |
| Hull | `#2C1A6E` | `background-2`, `accent-1` background | Footer, cards |
| Panel | `#38228A` | `accent-2` background | Raised surfaces |
| Starlight | `#F6F2FF` | scheme `text` | Body and heading text (13:1 on Sky) |
| Dust | Starlight at 72% | `--mc-muted` | Secondary text |
| Signal | `#F2C51D` (PLA yellow) | scheme `button`, `--mc-signal` | Primary buttons, unit codes, focus rings, hover glow, the announcement bar (`inverse` scheme) |
| Signal ink | `#2A145E` | scheme `button_label`, `--mc-ink` | Text on Signal (9:1) |
| Studio | `#D9CFC2` | product media background | Matches the beige studio backdrop of the product photos so image edges never flash |
| PLA colours | Orange `#F2801D`, Pink `#FF4FA3`, Teal `#17A596`, Blue `#2F76D8`, Red `#D0283A`, Yellow `#F2C51D`, White `#F1F1EC` | `assets/candy-galaxy.svg` | Planets in the sky |

The sky: `body::before` is a fixed layer with `assets/candy-galaxy.svg` (stars, and planets kept near the edges so they sit in the margins, not behind text). Sections in `#MainContent` on the `background-1` scheme are transparent, so the sky runs from header to footer without seams. The header is the sky at 82% with a blur. On phones the planets crop away and the stars stay, at 60%.

Signal is punctuation, not a fill: buttons, small labels, focus and hover only.

## Typography

| Role | Family | Weight | Size | Line height | Letter spacing | Fallback |
| --- | --- | --- | --- | --- | --- | --- |
| Display / headings | Space Grotesk (Shopify font library, `space_grotesk_n7`) | 700 | Hero `clamp(4rem, 6vw, 7.2rem)`; h1 scale 125% | 0.98–1.08 | −0.02 to −0.035em | sans-serif |
| Body | Work Sans (`work_sans_n4`) | 400 | 1.5–1.6rem | 1.6 | 0.02em | sans-serif |
| Metadata (unit codes, prices, announcement) | System monospace stack (`--mc-mono`) | 400 | 1.05–1.3rem | 1.3 | 0.06–0.14em, uppercase | monospace |

Sentence case for headings. ALL CAPS only for small monospace labels.

## Spacing and composition

- Page width 1200px (Dawn `page_width`), section spacing 0 with sections owning their own padding (72px desktop, 54px mobile for new sections).
- Grid gap 1.2rem mobile, 1.6rem desktop.
- Radius: 0.6rem on cards and media (`--mc-radius`), 4px on buttons and inputs.
- Borders: 1px hairlines at 14% foreground (`--mc-line`). No drop shadows; depth comes from glow on hover only.

## Components

- **Primary button:** Signal fill, Signal ink label, 4px radius, 600 weight. Hover adds a soft Signal glow.
- **Secondary button:** outline in Starlight, transparent fill.
- **Crew card** (`sections/crew-manifest.liquid`): 4:3 product photo, monospace unit code in Signal, name, mood line in Dust, price in monospace. Hairline border that glows Signal on hover. The first card can be featured at 2×2.
- **Product card / collection card:** Dawn card style on Hull, 0.6rem radius, Signal ring on hover, monospace price.
- **Header:** Sky at 82% with a blur, logo left, hairline bottom border.
- **Announcement bar:** Signal yellow (`inverse` scheme), monospace uppercase messages in Signal ink.
- **Footer:** Hull background, hairline top border.
- **Inputs:** 1px border, 4px radius, Starlight text.

## Dos and Don'ts

- Do let product photos carry the page; give them large, consistently cropped slots.
- Do write bot copy in character (the mood line is the joke).
- Do keep price and "Add to cart" obvious on every product surface.
- Do keep planets in the sky layer, at the edges. Don't put decorations inside sections or behind text.
- Don't use Signal for body text or large fills.
- Don't show a price of $0.00 on the homepage; the crew manifest hides prices that are not set.

## Motion philosophy

Calm and mechanical. Elements ease in with `cubic-bezier(0.22, 1, 0.36, 1)` over 0.25–0.6s. Hover is a glow and a 4% image push, never a bounce. All movement is disabled under `prefers-reduced-motion`.
