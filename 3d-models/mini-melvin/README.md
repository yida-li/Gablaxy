# Mini Melvin the Morose Bot

> **To print: load `mini_melvin_print.stl` at 100%.** It's already at 85%, so PrusaSlicer should show **Z = 77.7 mm**. The full-size STL needs 85% scale; forget it and the helmets, saucer and shuttle won't fit.

> In the store as **Plastic Melvin the Prototype**: the first Melvin printed on Earth, while the metal crew waits for Gablaxy Prime to come back online.

![Plastic Melvin, store photo](plastic-melvin.jpg)

Your pocket-sized mechanical companion who's not thrilled about much, but still loyal to the end.

![The first printed Mini Melvin](first-print.jpg)

*The first print: Prusament PLA in galaxy black, 77 mm tall, on the MK4S bed.*

![Pink Melvin, printed in Prusament PLA Blend Ms. Pink](pink-melvin.jpg)

*A second Melvin in pink PLA Blend: same model, no changes, printed cleanly.*

| Pink | Teal |
| --- | --- |
| ![Pink Melvin from the front](pink-melvin-front.jpg) | ![Teal Melvin](teal-melvin.jpg) |

*Same model in more colours: pink PLA Blend and teal.*

![Model preview: front, side and below](preview.png)

## Files

| File | What it is |
| --- | --- |
| `mini_melvin.stl` | The current model (v2) at full size (55.6 × 37.9 × 91.4 mm). Open it in PrusaSlicer or any slicer. |
| `mini_melvin_v1_0.4n_0.15mm_PLA_MK4S_1h6m.bgcode` | The file used for the first print (v1 model), for an Original Prusa MK4S (0.4 mm HF nozzle) at 85% scale. |
| `melvin.py` | The script that generates the model. Change the numbers, run it, get a new STL. |
| `render.py` | Makes a quick preview image of an STL. |

## Version history

| Version | Change |
| --- | --- |
| v2 | Antennae thickened from 3.2 to 4.2 mm with bigger ball tips (less stringing, rounder tips); chest panel widened and "MELVIN" made larger and raised higher so it reads at 85% scale. |
| v1 | First print. Face details came out crisp; thin antennae strung between each other and the chest text was too small to read. |

![Stringing on the v1 antennae](first-print-stringing.jpg)

## Print settings used for the first print

| Setting | Value |
| --- | --- |
| Printer | Original Prusa MK4S, HF 0.4 mm nozzle |
| Filament | Prusament PLA |
| Profile | 0.15mm SPEED |
| Scale | 85% (77 mm tall) |
| Supports | None |
| Infill | 15% |
| Filament used | 18.5 g (PrusaSlicer estimate) |
| Print time | 1 h 6 min (PrusaSlicer estimate) |

## Designed to print without supports

- Every overhang is 45° or less: the head, the body and the hands all have sloped undersides.
- Antennae are 3.2 mm thick (2.7 mm at 85% scale), well above the 0.4 mm nozzle width.
- A brim helps him stay put, since he stands on two small feet.

## Avoiding stringing

The two antennae make the nozzle hop back and forth on every layer, which can leave fine hairs. To keep them clean:

- Use dry filament. PLA that has absorbed moisture strings much more.
- Print 5 °C cooler (for example 210 °C instead of 215 °C).
- Put the seam at the back: PrusaSlicer → Expert mode → Print Settings → Layers and perimeters → Seam position → Rear.
- Leftover hairs come off with your fingers, or with a quick pass of a heat gun.

## Make your own size

```bash
pip install manifold3d trimesh numpy matplotlib
```

```bash
python3 melvin.py 0.85
```

The number is the scale: `0.85` makes him 77 mm tall, `1.5` makes him 137 mm tall.
