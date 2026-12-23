# The crew as recipes

![The crew](preview.png)

Instead of designing every bot from scratch, `crew.py` builds the whole crew from **one shared Melvin body** and swappable parts: eyes, mouth, arms, antennae, ears and extras. Each bot is one line of settings:

```python
"mindi": dict(name="MINDI", eyes="worried", mouth="small_frown"),
"murt":  dict(name="MURT",  eyes="angry",   mouth="teeth"),
"luma":  dict(name="LUMA",  eyes="hearts",  mouth="smile", cheeks=True, arms="up"),
```

The script rebuilds Melvin and Marvella to exactly the size and volume of the ones already printed (`../mini-melvin/`, `../mini-marvella/`), which shows the recipes match the real bots.

## The bots

| Bot | Recipe | File | Print at |
| --- | --- | --- | --- |
| Melvin | droopy lids, frown | `../mini-melvin/mini_melvin.stl` | 100% |
| Marvella | closed ^ ^ eyes, smile, cheeks (no brows) | `../mini-marvella/mini_marvella_v3.stl` | 100% |
| Mk. II | tiny: half of Melvin, heavier lids, one antenna, a big "II" on the chest | `mk2_tiny.stl` | **100%** |
| Melvin Pro | headphones with a band, "MELVIN PRO" chest screen | `pro.stl` | 100% |
| Mega Melvin | 2x Melvin, glowing eyes, hex ear pods, shoulder pads with spikes, shin guards, bracers, belt, backpack with thrusters, head crest | `mega_melvin.stl` | **100%** |
| Luma | raised heart eyes, smile, cheeks, both arms waving | `luma.stl` | 100% |
| Mindi | wide worried eyes set 2 mm lower, steep brows pulled up in the middle (clear of the eye rims), small frown | `mindi.stl` | 100% |
| Murt | lids slammed down toward the nose, V brows clear of the eye rims (eyes 2 mm lower), gritted teeth | `murt.stl` | 100% |
| Zed | nearly closed eyes, flat relaxed brows, a little "o" mouth | `zed.stl` | 100% |
| Yida | hands on hips, small eyes, square glasses, smirk (own script in `../mini-yida/`) | `../mini-yida/yida.stl` | 100% |

**Every file is at print size: load it at 100%, never scale it.** Regular bots are 77.7 mm tall (check Z in PrusaSlicer).
The bots are drawn full size (91.4 mm) in the script and written at 85%.
`python3 check_sizes.py` (from `3d-models/`) checks every bot is 77.7 mm tall and that no full-size file slipped in.
Mk. II is 4 cm, Mega Melvin is 15.5 cm (10 x 7 cm footprint, one piece).

## Printing

- Every bot is one solid, watertight piece, printed upright with **no supports**: every overhang is 45 degrees or less, the same rules as Melvin.
- The only flat span on Mega Melvin is the 14 mm bridge between his legs. Nothing on him starts in mid-air (checked with `../shared/layer_check.py`): his belt buckle sits on top of the belt and his thrusters are exhausts recessed into the backpack.
- Rough PLA estimates: regular bots about 23 g, Mk. II about 4 g, Mega Melvin about 140 to 150 g and about 7 hours.
- None of the new bots has been printed yet. Print Melvin Pro (bigger ear cups) and Mega Melvin first as tests.

## Gear

| | Mecha helmet | Saucer | Shuttle |
| --- | --- | --- | --- |
| Melvin, Marvella, Luma, Mindi, Murt, Zed | fits | fits | fits |
| Melvin Pro | no (headphone band) | fits | fits |
| Mk. II, Mega Melvin | no (different size) | no | no |

Checked by placing each bot in the helmet and in the saucer and shuttle seats and measuring any overlap: every regular bot matches Melvin exactly.

## Previews

`previews/` has a render of each new bot. These are used as product images until real prints are photographed. The pictures carry no text; the store says they are 3D renders in the image alt text and the product description.

## Run it

```bash
pip install manifold3d trimesh numpy matplotlib
python3 crew.py            # the whole crew
python3 crew.py zed mega   # just some
```

Above 2.5x, Mega Melvin no longer fits the Prusa MK4S (22 cm build height), so the script splits him at the neck and adds two pegs (0.10 mm gap, from the boot fit test).

## Colour previews

`previews/colours/` has one 3D design preview per bot and PLA colour (`zed-teal.jpg`, `mega-black.jpg`, …), plus the Mew colours that haven't been printed yet, an orange Miao, and the mecha helmet, saucer and shuttle in all eight colours. Each one is the image for that colour's variant in the store, so picking a colour on a product page shows the bot in that colour. Black is rendered a shade lighter (#44464e) so the faces stay readable, the way black PLA looks under light.


## Build Your Own requests

`custom_bot.py` makes the print file for a Build Your Own Bot request, with the choices from the request email:

```
python3 custom_bot.py "NAME" mood [--antennae single] [--ears headphones] [--arms up] [--cheeks] [-o out.stl]
```

Moods: morose, anxious, sleepy, mad, merry. The file is written at print size (77.7 mm tall, 79.4 mm with one antenna): load it at 100%.
`python3 custom_bot.py --parts` rebuilds the store's 3D preview parts (`assets/build-bot-part-*.js`) after a crew change.
