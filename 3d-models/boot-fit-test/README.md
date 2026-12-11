# Boot fit test

> A quick test to pick how tight the boot pockets should be, before printing the saucer or the shuttle.

![Fit test preview](preview.png)

Three pairs of Melvin-sized boot pockets with a 0.10, 0.15 and 0.20 mm gap per side, labelled on top. The first saucer used 0.30 mm, which turned out a tiny bit loose.

| File | What it is |
| --- | --- |
| `boot_fit_test.stl` | 106 × 30 × 5 mm. Print at 100%, about 15 minutes and 8 g. |
| `boot_fit_test_0.00-0.05-0.10.stl` | A second, tighter tester: 0.00, 0.05 and 0.10 mm. |
| `boot_fit_test.py` | The generator (uses the boot sizes from `../gablaxy-shuttle/shuttle.py`). `python3 boot_fit_test.py 0 0.05 0.10` makes any three gaps. |

## How to use it

1. Print it with the same filament and profile as the big print.
2. Let it cool fully.
3. Press Melvin or Marvella into each pair. Pick the pair where the bot pushes in with a little resistance and stays put when tipped.
4. Rebuild the saucer or the shuttle with that gap: `python3 ../melvins-saucer/saucer.py 0.15`, or set `CLEAR` in `shuttle.py`.

## Result

![Melvin standing in the 0.00 mm pockets, with both testers](both-testers.jpg)

| Gap per side | Result (pink PLA Blend, MK4S) |
| --- | --- |
| 0.30 | First saucer: a tiny bit loose |
| 0.20, 0.15 | Loose |
| 0.10 | Fits |
| 0.05 | Fits |
| **0.00** | **Perfect fit**: Melvin presses in and stays put |

An exact-size pocket works because the printed boots and the printed pockets both come out a hair off in the same way. **0.00 mm is now the default for the saucer and the shuttle.**
