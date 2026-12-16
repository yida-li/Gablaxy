"""Gablaxy Cube Fish Bubbles: a cube fish turned on its corner, on a seaweed stand on a little seabed, with a
swept-up tail fin, a top fin, a round eye and two bubbles. Print size in mm (print at 100%), no supports."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa
from petkit import *  # noqa

HERE = Path(__file__).resolve().parent


CZ = 30.5      # centre of the fish


def build():
    parts, cuts = [], []
    parts.append(hull(box(-14, 14, -9, 9, 0, 2.2), box(-13, 13, -8, 8, 0, 3.0)))  # seabed
    parts.append(chain([(0, 0, 2.8), (0.9, 0, 6), (-0.9, 0, 10), (0.9, 0, 14), (0, 0, 18.5)], 2.6))      # seaweed stand
    parts.append(chain([(8.5, 2.5, 2), (9.8, 2.5, 5.5), (7.8, 2.5, 9), (9.2, 2.5, 12)], 1.3))           # more seaweed
    parts.append(ball_on_cone(1.6, (9.2, 2.5, 13.6)))
    parts.append(chain([(-9, -2.5, 2), (-10.2, -2.5, 5), (-8.6, -2.5, 8)], 1.1))
    fish = Manifold.cube([20, 13, 20], center=True).rotate([0, 45, 0]).translate([0, 0, CZ])
    parts.append(fish)
    tail = [(11.8, CZ - 1.8), (18.3, CZ + 4.6), (21.5, CZ + 12.5), (16.4, CZ + 9.4), (12.8, CZ + 2.2)]
    parts.append(prism_xz(tail, -1.4, 1.4))
    parts.append(prism_xz([(-2.6, CZ + 11.0), (3.6, CZ + 10.1), (1.4, CZ + 17.6)], -1.2, 1.2))   # top fin
    c, a = eye_front(-5.2, -6.5, CZ + 2.2, r=2.8, pupil=1.3, px=-0.5)
    cuts.append(c); parts.append(a)
    cuts.append(cyl(16, 1.6, 1.6, 24).rotate([90, 0, 0]).translate([-14.1, 8, CZ]))             # mouth
    for x in (-1.5, 1.5):                                                         # gill lines
        cuts.append(box(x - 0.35, x + 0.35, -7.5, -5.9, CZ - 6, CZ + 6))
        cuts.append(box(x - 0.35, x + 0.35, 5.9, 7.5, CZ - 6, CZ + 6))
    parts.append(chain([(-12.6, 0, CZ + 2.0), (-14.6, 0, CZ + 5.8)], 0.8))         # bubbles
    parts.append(ball_on_cone(1.9, (-15.0, 0, CZ + 8.4)))
    parts.append(chain([(-15.0, 0, CZ + 9.8), (-13.9, 0, CZ + 12.3)], 0.6))
    parts.append(ball_on_cone(1.3, (-13.7, 0, CZ + 13.7)))
    return finish(parts, cuts, HERE / "bubbles.stl")


if __name__ == "__main__":
    build()
