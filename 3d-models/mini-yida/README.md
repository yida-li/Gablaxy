# Yida (crew bot)

> **To print: load `yida.stl` at 100%.** Every file in this repo is already at print size: PrusaSlicer should show **Z = 77.7 mm**. Never scale it.

A crew bot with his hands on his hips, small eyes behind square glasses and a little smirk.

In the store as **Plastic Yida the Cool Bot** ($4, 8 colours). Free with any order until December 31, 2026.

![Yida](preview.jpg)

![Yida printed in pink PLA](photos/yida-pink-print.jpg)

The first picture is a 3D render; the second is the real print in pink PLA.

| File | What it is |
| --- | --- |
| `yida.stl` | Ready to print at print size (54.1 × 32.8 × 77.7 mm). Load it at **100%**. |
| `yida.py` | The script that builds him, on top of the shared crew body in `../crew/crew.py`. |
| `previews/yida-<colour>.jpg` | 3D renders in the 8 store colours. |
| `preview.jpg`, `preview-back.jpg`, `preview-rides.jpg` | 3D renders. The last one shows him in the saucer and on the shuttle with Melvin. |

## What's different from the rest of the crew

- **Hands on hips:** each arm is an open triangle at the side. The upper arm runs out and down to a pointed elbow, and the forearm comes back in to the fist on the hip, with a gap next to the body.
- **Small eyes** (about half the size of Melvin's) behind **square glasses** with a bridge over the nose and arms running back to the sides of the head.
- **A smirk:** a flat mouth that curls up on one side.
- Same boots, head, ears and antennae as Melvin. Checked by fitting the models: he stands in the saucer and in either seat on the shuttle, and his elbows touch nothing (his only contact is his boots in the pockets, the same as Melvin). He also fits on the shuttle next to another bot. See `preview-rides.jpg`.
- **Helmets:** the model check said the arms of his glasses would rub on the helmet walls, but the real print wears the tight mecha helmet fine (see `../mini-helmet-pilot/photos/helmets-shuttle-front.jpg`). The pilot helmet hasn't been tried on him yet.
- **Sleep Pod:** he fits the printed pod standing in the tub or lying in the bed (see `../sleep-pod/photos/`).

## Printing

Upright, feet on the bed, no supports. The arms slope at about 45° and the fists have a 45° fill under them. The bottom of the glasses and their arms have 45° undersides too. One solid body, watertight. Same settings as the other bots. (The script draws him full size, 91.4 mm, and writes the STL at 85%, like every crew bot.)

## Version history

| Version | Change |
| --- | --- |
| 3 (printed) | Hands on hips, from the second sketch: the crossed forearms are gone and the arms are open triangles. Name back on the chest. Printed in pink PLA: rides the shuttle and wears the mecha helmet. |
| 2 | Elbows out with the forearms crossed over the chest. Not printed. |
| 1 | First design: upper arms hanging straight down. Not printed. |
