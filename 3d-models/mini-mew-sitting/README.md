# Mini Mew the Rat Robot, sitting

> **To print: load `mini_mew_sitting.stl` at 100%.** Every file in this repo is already at print size: PrusaSlicer should show **Z = 72.7 mm**. Never scale it.

> Mini Mew, sitting down to enjoy her cheese. The third PLA edition, printed in pink.

![The first printed sitting Mew](first-print.jpg)

*The first print: Prusament PLA Blend Ms. Pink, 73 mm tall, upright with no supports.*

| Black | Teal |
| --- | --- |
| ![Black Mew](black-mew.jpg) | ![Teal Mew](teal-mew.jpg) |

*The same model printed in black and in teal.*

Built for stealth, agility and unusual levels of curiosity, mostly about snacks.

![Model preview: three-quarter, front and side](preview.png)

## Files

| File | What it is |
| --- | --- |
| `mini_mew_sitting.stl` | The model at print size (46.2 × 45.8 × 72.7 mm). Load it at 100%. |
| `mew_sitting.py` | The script that generates the model. Change the numbers, run it, get a new STL. |
| `render.py` | Makes a quick preview image of an STL. |

## Why sitting

The product picture shows Mew standing with the cheese held out in one hand. An arm reaching into the air is the hardest thing to print without supports (that is what went wrong with Marvella), so she sits instead:

- a pear-shaped body that is wider at the bottom, so the body has no overhang at all;
- legs stretched forward on the bed, with upright feet showing their toe beans and heel pads;
- a cheese wedge standing on her lap, with a solid lap underneath it instead of a gap between the legs;
- both hands holding the cheese from the sides and resting on her thighs, every arm part braced back into the body at 45°;
- her face free: big eyes looking down at the cheese, button nose, raised whiskers, smile and buck teeth, round mouse ears and robot ear pads;
- a segmented tail curled around her on the bed.

At 85% only about 80 mm² of the surface is steeper than 55° (eye rims, nose, ear pads), and it all prints fine.

## Print settings

| Setting | Value |
| --- | --- |
| Printer | Original Prusa MK4S, HF 0.4 mm nozzle |
| Filament | Prusament PLA Blend (Ms. Pink) |
| Profile | 0.15mm SPEED |
| Scale | 100% (the STL is already at print size: 72.7 mm tall) |
| Supports | None |
| Brim | None |
| Perimeters | 4 |
| Seam position | Rear |

Release her by letting the sheet cool and flexing it. Do not pull her off by the head.

## Notes from the first print

- Ears, eyes (pupils and highlights), nose, smile, cheese, toe beans and tail all came out clean.
- "MINI" on the chest is faint at this size; "MEW" reads well.
- The whiskers are very soft at 85%. They are close to the limit of a 0.4 mm nozzle.

## Make your own size

```bash
pip install manifold3d trimesh numpy matplotlib
```

```bash
python3 mew_sitting.py
```

With no number it writes her at print size (85%, 72.7 mm tall). A number sets another scale: `1.2` makes her 103 mm tall.
