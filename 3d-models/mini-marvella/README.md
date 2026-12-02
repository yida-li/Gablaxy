# Mini Marvella the Merry Bot

> The first of the **PLA editions**: the metal Marvella is stuck on Gablaxy Prime, so this one is printed on Earth, in pink.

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
| v2 | Legs from 6 to 9.2 mm thick and moved in under the hips (like Melvin's), with bigger knees and ankle cuffs. v1's thin legs sat at the edges of the hips and felt like they could snap if the feet were squeezed together. The bridge between the legs went from 16 to 8 mm. |
| v1 | First print. Face, text and raised arms came out clean with no supports. Legs too thin, and a seam line ran down the forehead (a slicer setting, see below). |

![v1 from the side: thin legs at the edges of the hips](first-print-thin-legs.jpg)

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
