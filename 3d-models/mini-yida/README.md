# Yida (crew bot)

> **To print: load `yida_print.stl` at 100%.** It's already at 85%, so PrusaSlicer should show **Z = 77.7 mm**. The full-size STL needs 85% scale; forget it and the saucer and shuttle won't fit.

A crew bot with his hands on his hips, small eyes behind square glasses and a little smirk.

![Yida](preview.jpg)

| File | What it is |
| --- | --- |
| `yida_print.stl` | **Easiest to print:** already at print size (54.1 × 32.8 × 77.7 mm). Load it and print at **100%**. |
| `yida.stl` | Full size (63.6 × 38.6 × 91.4 mm), like the other crew files: print at **85%**. |
| `yida.py` | The script that builds him, on top of the shared crew body in `../crew/crew.py`. |
| `preview.jpg`, `preview-back.jpg`, `preview-rides.jpg` | 3D renders. The last one shows him in the saucer and on the shuttle with Melvin. |

## What's different from the rest of the crew

- **Hands on hips:** each arm is an open triangle at the side. The upper arm runs out and down to a pointed elbow, and the forearm comes back in to the fist on the hip, with a gap next to the body.
- **Small eyes** (about half the size of Melvin's) behind **square glasses** with a bridge over the nose and arms running back to the sides of the head.
- **A smirk:** a flat mouth that curls up on one side.
- Same boots, head, ears and antennae as Melvin. Checked by fitting the models: he stands in the saucer and in either seat on the shuttle, and his elbows touch nothing (his only contact is his boots in the pockets, the same as Melvin). He also fits on the shuttle next to another bot. See `preview-rides.jpg`.
- The mecha and pilot helmets don't fit him: the arms of his glasses run into the helmet walls (checked by fitting the models).

## Printing

Upright, feet on the bed, no supports. The arms slope at about 45° and the fists have a 45° fill under them. The bottom of the glasses and their arms have 45° undersides too. One solid body, watertight. Same settings as the other bots.

## Version history

| Version | Change |
| --- | --- |
| 3 (not printed yet) | Hands on hips, from the second sketch: the crossed forearms are gone and the arms are open triangles. Name back on the chest. |
| 2 | Elbows out with the forearms crossed over the chest. Not printed. |
| 1 | First design: upper arms hanging straight down. Not printed. |
