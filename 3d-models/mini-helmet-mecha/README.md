# Mecha Helmet (Version C)

> A mecha-style helmet that slides onto Melvin or Marvella v3. Original design, with swept-back fins and a forehead blade.

![The first printed helmet](first-print.jpg)

![The helmet on Marvella v3](first-print-on-marvella.jpg)

*First print: Prusament PLA Blend Ms. Pink, upright, no supports. Shown on Marvella v3 and in Melvin's Saucer.*

![Marvella with the helmet, standing in the saucer](marvella-helmet-saucer.jpg)

![Model preview, with the thicker fins](preview.png)

## Files

| File | What it is |
| --- | --- |
| `mecha_helmet_C.stl` | Version C with thicker fins and the tight (zero-clearance) fit, ready to print: 51 × 42 × 56 mm. Print at 100%, rim down, no supports. |
| `helmet_mecha.py` | The generator for the three samples (A V-fin, B blade and horns, C swept-back fins). `python3 helmet_mecha.py C` writes the model in the bots' coordinates (full size) and the print file at 85%. |
| `helmet_base.py` | The shared inside: the head cavity, ear slots, antenna sizes and the fit settings (also used by the Space Pilot Helmet). |
| `helmet_bubble.py` | A round bubble helmet built on the same inside (an earlier idea, kept as a reference). |
| `samples-a-b-c.png` | The three samples side by side, with a cut-away of the antennae inside the crown. |

## How it fits

- It slides straight down over the head.
- The ears go through two slots that are open at the bottom. Their pointed tops rest on the ears, which centres the helmet.
- The antennae go up into two closed pockets inside the crown, so they are hidden.
- The face opening has a sharp "M" brow, high enough to clear Melvin's brows.
- **Tight fit (zero clearance):** the inside is exactly the size of the head and the ear slots are exactly the size of the ears, with no added room. The snug fit with crush ribs was still loose on real prints, and the footprint test on the MK4S showed 0.0 mm is the best press-fit, because printed holes come out slightly small. No ribs any more.
- The first print had about 0.77 mm of room and came off easily.
- Checked by sliding the model down onto Melvin, Marvella, Mindi, Murt, Zed and Luma: it touches the head all round (surface contact only) and sits on the ears.
- It's a press-fit: push it on firmly. If it's too tight on your printer, sand the inside walls a little. `TIGHT_CAV` and `TIGHT_EAR_GAP` in `helmet_base.py` set the room.

## Designed to print without supports

It prints upright with the rim on the bed. The armour narrows going up, the inside roof is at 45°, every opening has a pointed top, and the antenna pockets have cone-shaped tops.

## Version history

| Version | Change |
| --- | --- |
| C, tight (printed) | Zero clearance round the head and ears, no ribs. The snug version was still loose. Printed in pink PLA: a tight fit that stays on. Photo: `../mini-helmet-pilot/photos/helmets-shuttle-front.jpg`, worn by Yida next to Melvin in the pilot helmet. |
| C, snug | Less room around the head and ears, plus four crush ribs inside, because the first print was a little loose. |
| C, thick fins | The fin tips came out fuzzy on the first print because they were very thin (1.2 mm). The fins are now about 4 times thicker: 4.8 mm at the tip, 5 mm at the base. |
| C (printed) | First print. The helmet fits well. The fin tips were rough and stringy. |
