"""Gablaxy Robo-Cat Bolt: a blocky robot cat sitting up, with triangle ears, big round eyes, whisker grooves
and a tail shaped like a USB cable with the plug on the end. Print size in mm (print at 100%), no supports."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa
from petkit import *  # noqa

HERE = Path(__file__).resolve().parent


def build():
    parts, cuts = [], []
    parts.append(box(-11, 11, -9, 13, 0, 25))                                     # sitting body
    for sx in (-1, 1):                                                            # front paws on the floor
        x0, x1 = sorted((sx * 2.5, sx * 9))
        parts.append(box(x0, x1, -13, -9, 0, 3.5))
        for t in (1 / 3, 2 / 3):
            x = x0 + (x1 - x0) * t
            cuts.append(box(x - 0.35, x + 0.35, -14, -11.2, 0.8, 5))
    cuts.append(hull(box(-0.8, 0.8, -10, -8.2, 0, 12), box(-0.01, 0.01, -10, -8.2, 12, 12.8)))   # between the legs
    head = box(-12.5, 12.5, -11, 9, 25, 44)
    parts.append(ledge45(head, -11, 11, -9, 13, 25))
    for sx in (-1, 1):                                                            # triangle ears with inner ear
        xo, xi = sx * 12.5, sx * 4.5
        parts.append(prism_xz([(xi, 43.9), (xo, 43.9), (sx * 10.5, 53.5)], -6, 1))
        cuts.append(prism_xz([(sx * 6.8, 45.2), (sx * 10.6, 45.2), (sx * 9.8, 50.6)], -7, -5.2))
    for sx in (-1, 1):
        c, a = eye_front(sx * 5.5, -11, 36.5, r=3.3, pupil=1.5, px=sx * 0.6)
        cuts.append(c); parts.append(a)
        for z in (30.8, 29.2):                                                    # whiskers
            cuts.append(groove_x(min(sx * 7.2, sx * 13), max(sx * 7.2, sx * 13), -11, z, w=0.9))
    parts.append(hull(box(-1.6, 1.6, -11.8, -11, 31.6, 32.8), box(-0.2, 0.2, -11.01, -11, 30.6, 30.61)))  # nose
    cuts.append(groove_x(-2.6, 2.6, -11, 28.6))                                   # mouth
    parts.append(hull(box(-2.2, 2.2, -10, -9, 19.5, 23.5), box(-2.2, 2.2, -9.01, -9, 18.5, 18.51)))     # collar tag
    # USB-cable tail up the back, plug on top
    parts.append(chain([(0, 11.7, 3.0), (0, 16.4, 8.0), (0, 18, 12), (0, 18, 26)], 1.6))
    plug = box(-2.8, 2.8, 16, 20, 27.5, 33)
    parts.append(hull(plug, sph(1.6, (0, 18, 24.6), 24)))
    tip = box(-2.1, 2.1, 16.7, 19.3, 33, 37)
    parts.append(tip)
    for x in (-1.0, 1.0):
        cuts.append(box(x - 0.45, x + 0.45, 17.4, 18.6, 35.4, 38))
    # robot bolts on the sides
    for sx in (-1, 1):
        for y in (-5, 9):
            cuts.append(cyl(1.8, 0.9, 0.9, 20).rotate([0, 90, 0]).translate([-11.9 if sx < 0 else 10.1, y, 21]))
    return finish(parts, cuts, HERE / "bolt.stl")


if __name__ == "__main__":
    build()
