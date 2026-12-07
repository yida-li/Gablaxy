# Mini Miao the Cosmic Cat, sleeping

> Mini Miao, curled up for a nap. The second PLA edition, printed in pink.

![The first printed sleeping Miao](first-print.jpg)

*The first print: Prusament PLA Blend Ms. Pink, 39 mm tall, lying flat with no supports.*

![Three Miaos: pink, black and teal](three-miaos.jpg)

*The same model in pink, black and teal.*

She may or may not be from another dimension, but she definitely naps in this one.

![Model preview: three-quarter, front and above](preview.png)

## Files

| File | What it is |
| --- | --- |
| `mini_miao_sleeping.stl` | The model at print size (49.9 × 70.2 × 38.7 mm). Load it at 100%. |
| `miao_sleeping.py` | The script that generates the model. Change the numbers, run it, get a new STL. |
| `render.py` | Makes a quick preview image of an STL. |

## How she was designed

Modelled from the product picture of Miao asleep, then made rounder and chubbier on purpose:

- a soft, pillow-shaped head turned slightly to one side, with chubby cheeks;
- short, wide cat ears with rounded tips and recessed inner ears, plus round robot ear pads;
- big, low closed eyes with raised rims, curved lash lines and small brows;
- a small round muzzle;
- a bean-shaped body, front paws tucked under her chin and back feet beside her body, all with toe beans;
- a thick segmented tail curled on the bed. In the picture it curls up into the air; on the bed it needs no supports.

## Designed to print without supports

She lies on her belly, so almost everything sits on the bed. Every round part that touches the bed (paws, legs, tail, body) is cut where its surface reaches 45°, so nothing overhangs more steeply than that. What is left steeper than 55° is about 60 mm² of specks on the muzzle, eye rims and ear pads, which print fine.

## Print settings

| Setting | Value |
| --- | --- |
| Printer | Original Prusa MK4S, HF 0.4 mm nozzle |
| Filament | Prusament PLA Blend (Ms. Pink) |
| Profile | 0.15mm SPEED |
| Scale | 100% (the STL is already at print size) |
| Supports | None |
| Brim | Not needed: big, flat footprint |
| Infill | 15% |
| Seam position | Rear |

![The first print from the side](first-print-side.jpg)

## Notes from the first print

- Face details (eye rims, lash lines, muzzle), ear pads, toe beans and the tail curl all came out clean.
- The flat top of her body shows the top-layer pattern. For a smoother finish, turn on **Ironing** in PrusaSlicer (Expert mode → Print Settings → Infill → Ironing).
- One fine hair on an ear tip, which pulls off by hand.

![The first print from behind](first-print-back.jpg)

## Make your own size

```bash
pip install manifold3d trimesh numpy matplotlib
```

```bash
python3 miao_sleeping.py 1.3
```

The number is the scale: `1.0` is the print size above, `1.3` makes her 50 mm tall.
