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

*First tester result: 0.10 mm fits (Melvin in pink PLA Blend). The second tester checks whether 0.05 mm is even better (not printed yet).*
