# Mini Marvella the Merry Bot

> **To print: load `mini_marvella_v3_print.stl` at 100%.** It's already at 85%, so PrusaSlicer should show **Z = 77.7 mm**. The full-size STL needs 85% scale; forget it and the helmets, saucer and shuttle won't fit.

> The first of the **PLA editions**: the metal Marvella is stuck on Gablaxy Prime, so this one is printed on Earth, in pink.

## v3: printed, success

![Mini Marvella v3, standing in Melvin's Saucer](v3-print-on-saucer.jpg)

*v3 in Prusament PLA Blend Ms. Pink, 78 mm tall, no supports, standing in [Melvin's Saucer](../melvins-saucer/).*

After two prints with raised arms (logged below), v3 starts again from Melvin's body, which already prints well: same boxy head, arms down at the sides, legs straight under the body and the same boots. Only the face and the name plate are new:

- happy closed eyes, two "^ ^" arcs engraved like Melvin's frown;
- a small engraved smile;
- two round rosy cheeks;
- "MARVELLA" on the chest plate, sized to the same width as "MELVIN".

Her first cheerful face had big open eyes with small pupils, and it looked a little scary, so the eyes became closed happy arcs.

Because she has Melvin's boots, she fits his saucer, the shuttle and the helmets made for him.

![v3 preview next to Melvin](v3-preview.png)

![v3 wearing the mecha helmet](v3-print-helmet.jpg)

| v3 file | What it is |
| --- | --- |
| `mini_marvella_v3.stl` | v3 at full size (55.6 × 36.7 × 91.4 mm). Print it at 85% (78 mm tall), upright, no supports. |
| `marvella_v3.py` | The script for v3 (`python3 marvella_v3.py 0.85` writes it at print size). |

The v1 and v2 notes below are kept as the log of how she got here.

## v1 and v2: raised arms

![The first printed Mini Marvella](first-print.jpg)

*The first print (v1): Prusament PLA Blend Ms. Pink, 78.5 mm tall, printed upright with no supports.*

The happiest bot in the galaxy: always smiling, always cheering, always ready to remind you that everything's probably fine (statistically speaking).

![Model preview: three-quarter, side and below](preview.png)

## Files

| File | What it is |
| --- | --- |
| `mini_marvella.stl` | The current model (v2) at full size (73.2 × 35.5 × 92.4 mm). Print it at 85%. |
| `marvella.py` | The script that generates the model. Change the numbers, run it, get a new STL. |
| `render.py` | Makes a quick preview image of an STL. |

## How she was modelled

Her proportions were measured straight from the product photo (1 pixel = 0.18 mm), then checked by laying a render of the model over the photo:

- wide rounded head, two ball-tipped antennae, tall ear pads;
- big round eyes in raised rims, with a crescent highlight engraved low in each eye;
- worried brows, an open D-shaped smile with a tongue;
- "MINI MARVELLA" engraved on the chest;
- arms raised in a cheer, open hands with three fingers and a thumb.

## Designed to print without supports

Every downward-facing surface slopes at 45° or steeper:

- **Head:** rests on the torso through a hidden 45° bevel, so the face stays flat down to the mouth.
- **Torso:** grows out of the hips as an even 45° offset, corners included.
- **Hips:** the printer bridges straight across between the legs (about 8 mm).
- **Arms:** raised at 50°, with a fillet under each shoulder; the palms taper into the wrists.
- **Ears:** a 45° underside joins them to the head.

What remains steeper than 55° is about 30 mm² of specks on the eye rims, knees and antenna bases, which print fine.

## Version history

| Version | Change |
| --- | --- |
| v3 (printed: success) | Rebuilt on Melvin's body with a happy face: closed "^ ^" eyes, small smile, rosy cheeks. Prints clean with no supports and fits Melvin's saucer and helmets. |
| v2 (printed: failed) | Legs from 6 to 9.2 mm thick and moved in under the hips (like Melvin's), with bigger knees and ankle cuffs. v1's thin legs sat at the edges of the hips and felt like they could snap if the feet were squeezed together. The bridge between the legs went from 16 to 8 mm. |
| v1 | First print. Face, text and raised arms came out clean with no supports. Legs too thin, and a seam line ran down the forehead (a slicer setting, see below). |

![v1 from the side: thin legs at the edges of the hips](first-print-thin-legs.jpg)

## v2 print: logged as a failure

Failures are part of the process, so they stay in the log.

| What happened | Why | Fix for v3 |
| --- | --- | --- |
| Both legs snapped just above the ankles while removing her from the sheet. | PLA Blend plus a brim stuck the boots very hard to the sheet. She was pulled off by the body, and the force went into the thinnest part, between layers. | Let the sheet cool and flex it to release prints, never pull by the top. Print without a brim, with 4 perimeters so the legs are nearly solid, and give the legs a smooth flare into the boots. |
| One boot stayed stuck on the sheet even after the body came off. | Same adhesion, with double the contact area from the brim. | Flex the sheet (or chill it in the freezer for 5 minutes). No brim for figures with wide boots. |
| A vertical seam line runs down the middle of her back. | Seam position Rear moved it off her face, but on shiny filament a seam on a flat face still shows. | Scarf joint placement: Everywhere, or paint the seam onto a back corner, or add a panel-line groove down her back to hide it. |

![v2: the legs snapped above the ankles](v2-print-legs-snapped.jpg)

![v2: a boot still stuck to the sheet](v2-print-boot-stuck.jpg)

![v2: the seam down her back](v2-print-seam-back.jpg)

**Status of v2: needs a rework.** That rework is v3, at the top of this page.

## Print settings

| Setting | Value |
| --- | --- |
| Printer | Original Prusa MK4S, HF 0.4 mm nozzle |
| Filament | Prusament PLA Blend (Ms. Pink) |
| Profile | 0.15mm SPEED |
| Scale | 85% (78.5 mm tall) |
| Supports | None |
| Infill | 15% |
| Brim | Optional, recommended: she stands on two boots |

## Hide the seam

Every layer starts and ends at one point. By default PrusaSlicer stacks those points on a corner, which leaves a vertical line. On v1 it ran down her forehead, next to her right brow:

![The seam on v1](first-print-seam.jpg)

To move it to her back: PrusaSlicer → **Expert mode** (top right) → **Print Settings → Layers and perimeters → Seam position → Rear**.

## Make your own size

```bash
pip install manifold3d trimesh numpy matplotlib
```

```bash
python3 marvella.py 0.85
```

The number is the scale: `0.85` makes her 78.5 mm tall, `1.2` makes her 111 mm tall.
