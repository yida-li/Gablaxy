"""Gablaxy Box Bunny Hopper: a blocky robot bunny sitting up, with two very tall square ears, round eyes,
buck teeth, big flat back feet and a cube pompom tail. Print size in mm (print at 100%), no supports."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa
from petkit import *  # noqa

HERE = Path(__file__).resolve().parent


def build():
    parts, cuts = [], []
    parts.append(box(-10, 10, -6, 14, 0, 22))                                     # sitting body
    for sx in (-1, 1):
        x0, x1 = sorted((sx * 6, sx * 12.5))
        parts.append(box(x0, x1, -12, 6, 0, 4))                                   # big back feet
        for t in (1 / 3, 2 / 3):
            x = x0 + (x1 - x0) * t
            cuts.append(box(x - 0.35, x + 0.35, -13, -10, 0.8, 5))
        x0, x1 = sorted((sx * 1.2, sx * 5.2))
        parts.append(box(x0, x1, -10, -6, 0, 5.5))                                # front paws
    head = box(-10.5, 10.5, -10, 8, 22, 38)
    parts.append(ledge45(head, -10, 10, -6, 14, 22))
    for sx in (-1, 1):                                                            # tall ears with inner ear
        x0, x1 = sorted((sx * 2.8, sx * 8.2))
        parts.append(box(x0, x1, -3.5, 1.5, 37.9, 62))
        xi0, xi1 = sorted((sx * 4.2, sx * 6.8))
        cuts.append(hull(box(xi0, xi1, -4.5, -2.7, 41, 57.5), box(sx * 5.5 - 0.01, sx * 5.5 + 0.01, -4.5, -2.7, 57.5, 58.8)))
    for sx in (-1, 1):
        c, a = eye_front(sx * 5.0, -10, 31.5, r=2.7, pupil=1.25, px=sx * 0.5)
        cuts.append(c); parts.append(a)
        for z in (27.6, 26.2):                                                    # whiskers
            cuts.append(groove_x(min(sx * 6.5, sx * 10.6), max(sx * 6.5, sx * 10.6), -10, z, w=0.6))
    parts.append(hull(box(-1.4, 1.4, -10.8, -10, 27.6, 28.9), box(-0.2, 0.2, -10.01, -10, 26.8, 26.81)))   # nose
    for sx in (-1, 1):                                                            # buck teeth
        x0, x1 = sorted((sx * 0.25, sx * 1.6))
        parts.append(hull(box(x0, x1, -10.7, -10, 23.6, 26.2), box(x0, x1, -10.01, -10, 22.9, 22.91)))
    parts.append(box(-3.6, 3.6, 13.5, 19, 0, 7.2))                                # cube pompom tail
    for sx in (-1, 1):                                                            # robot bolts
        cuts.append(cyl(1.8, 0.9, 0.9, 20).rotate([0, 90, 0]).translate([-10.9 if sx < 0 else 9.1, 4, 17]))
    cuts.append(groove_x(-10.6, 10.6, -10, 22.6, w=0.7))                          # neck seam
    return finish(parts, cuts, HERE / "hopper.stl")


if __name__ == "__main__":
    build()
