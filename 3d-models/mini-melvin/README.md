# Mini Melvin the Morose Bot

Your pocket-sized mechanical companion who's not thrilled about much, but still loyal to the end.

![Front, side and below views](preview.png)

## Files

| File | What it is |
| --- | --- |
| `mini_melvin.stl` | The model at full size (55.6 × 37.9 × 91 mm). Open it in PrusaSlicer or any slicer. |
| `mini_melvin_0.4n_0.15mm_PLA_MK4S_1h6m.bgcode` | Ready-to-print file for an Original Prusa MK4S (0.4 mm HF nozzle), sliced at 85% scale. Copy it to a USB stick and print. |
| `melvin.py` | The script that generates the model. Change the numbers, run it, get a new STL. |
| `render.py` | Makes a quick preview image of an STL. |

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

## Make your own size

```bash
pip install manifold3d trimesh numpy matplotlib
```

```bash
python3 melvin.py 0.85
```

The number is the scale: `0.85` makes him 77 mm tall, `1.5` makes him 137 mm tall.
