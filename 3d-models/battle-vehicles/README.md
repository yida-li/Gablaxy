# Gablaxy Battle Vehicles: Hornet H-2, Fang F-2, Stomper W-2

Three two-seat battle vehicles for the PLA crew. Each one prints in one piece, standing on a flat bottom, with no supports, and has two sets of exact-size boot pockets (the same press fit as the saucer, shuttle and tank) so two bots ride along.

*Not printed yet. The pictures are 3D renders.*

![Hornet in yellow with Melvin and Murt](previews/hornet-yellow.jpg)
![Fang in white with Marvella and Zed](previews/fang-white.jpg)
![Stomper in black with Mindi and Melvin Pro](previews/stomper-black.jpg)

## Files

| File | What it is |
|---|---|
| `hornet.stl` | **Hornet H-2**, a battle drone. 206 × 151 × 44 mm. Two seats side by side behind an armoured windscreen, four ducted fan pods on arms, twin nose cannons, a sensor eye and a tail fin. "HORNET" on the back. |
| `fang.stl` | **Fang F-2**, a strike fighter. 174 × 188 × 48 mm. Pilot in front and gunner behind, an arrowhead nose, swept wings with weapon pods on the tips, nose cannons, two engines and two canted tail fins. "FANG" and "F-2" on the wings. |
| `stomper.stl` | **Stomper W-2**, a battle walker. 116 × 73 × 97 mm. Two seats side by side on a deck with a windscreen, deck cannons, missile pods and an antenna, on two legs with stompy feet and pointed knee armour. "W-2" on the back. |
| `vehicles.py` | The generator (manifold3d, helpers in `../shared/gx.py`). `python3 vehicles.py` rebuilds the STLs and checks which bots fit each seat. |
| `seats.json` | Deck height and seat positions, written by `vehicles.py`. |
| `previews/` | Renders in the eight PLA colours with two bots riding, plus each vehicle empty and from behind (teal). |

All files are at print size: load them at 100%.

## Seats

- Hornet and Stomper: two seats side by side, 56 mm apart. Fang: one behind the other, 42 mm apart.
- Melvin, Marvella, Mindi, Murt, Zed, Melvin Pro, Yida and Luma each fit either seat without touching the vehicle (checked against the STLs). Two Lumas side by side on the Hornet or Stomper bump arms.

## Printing

- No supports. Everything sits on the bed or narrows going up. The Stomper's crotch and knee joints are 45° pointed arches, the Fang's engine holes have pointed tops, and the fan pods, cannons, wings and weapon pods lie on the bed. Under 20 mm² of faces steeper than 55° on each.
- 0.15 or 0.20 mm layers, 10 to 15% infill, no brim.
- Estimated from volume (slice for the real numbers): Hornet about 110 g and 7 hours, Fang about 85 g and 6 hours, Stomper about 145 g and 10 hours.
- Print the Fang's wingtip pods and tail fins slowly: they are the thin parts.
