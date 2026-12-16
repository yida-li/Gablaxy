"""Gablaxy Snail-Bot Slugger: a long flat robot snail with a cube shell (a square spiral on each side), eyes on
two stalks and a little antenna. Print size in mm (print at 100%), no supports."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa
from petkit import *  # noqa

HERE = Path(__file__).resolve().parent


SPIRAL = [(-9.5, 7.5), (11.5, 7.5), (11.5, 25), (-7, 25), (-7, 10.5), (8.5, 10.5), (8.5, 22), (-4, 22),
          (-4, 13.5), (5.5, 13.5), (5.5, 19), (-1, 19), (-1, 16.5), (2.5, 16.5)]


def build():
    parts, cuts = [], []
    parts.append(hull(box(-6.5, 6.5, -26, 22, 0, 5), box(-1.5, 1.5, 30, 31, 0, 1.6)))     # foot with a pointed tail
    parts.append(hull(box(-6, 6, -26, -16, 0, 17), box(-5, 5, -25, -17, 0, 19)))           # head
    shell = box(-10, 10, -12, 14, 5, 27)
    parts.append(ledge45(shell, -6.5, 6.5, -26, 22, 5))
    for sx in (-1, 1):                                                            # square spiral grooves
        xf = sx * 10
        for (y0, z0), (y1, z1) in zip(SPIRAL[:-1], SPIRAL[1:]):
            if z0 == z1:
                cuts.append(vgroove_y(xf, min(y0, y1) - 0.45, max(y0, y1) + 0.45, z0, s=1.0))
            else:
                cuts.append(box(xf - 0.7, xf + 0.7, y0 - 0.45, y0 + 0.45, min(z0, z1), max(z0, z1)))
    for sx in (-1, 1):                                                            # eye stalks
        parts.append(chain([(sx * 2.8, -21, 17.5), (sx * 5.2, -23.6, 26.0)], 1.2))
        parts.append(ball_on_cone(2.6, (sx * 5.6, -24.0, 28.6)))
        parts.append(sph(1.0, (sx * 5.6, -26.3, 28.8), 24))
    cuts.append(groove_x(-3.5, 3.5, -26, 9.5, w=0.9))                             # smile
    for sx in (-1, 1):
        cuts.append(cyl(2, 1.1, 1.1, 24).rotate([90, 0, 0]).translate([sx * 3.4, -25.2, 11.5]))
    parts.append(chain([(0, 6, 26.5), (0, 6, 31.5)], 0.9))                        # antenna on the shell
    parts.append(ball_on_cone(1.7, (0, 6, 33.3)))
    return finish(parts, cuts, HERE / "slugger.stl")


if __name__ == "__main__":
    build()
