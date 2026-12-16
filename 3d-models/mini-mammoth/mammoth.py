"""Gablaxy Mini Mammoth Unit: a big blocky robot mammoth with flat square ears, square tusks that curl up from
the floor, a stepped trunk and a tuft of hair. Print size in mm (print at 100%), no supports."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa
from petkit import *  # noqa

HERE = Path(__file__).resolve().parent


W, Y0, Y1, TOP, LEG = 13.0, -10.0, 22.0, 30.0, 8.0


def build():
    parts, cuts = [], []
    parts.append(hull(box(-W, W, Y0, Y1, 0, TOP - 2), box(-W + 2, W - 2, Y0, Y1 - 2, 0, TOP)))
    cuts.append(belly_vaults(W, Y0, Y1, LEG, spring=5.0))
    for sx in (-1, 1):                                                            # toes
        for y in (Y0, Y1):
            for t in (1 / 3, 2 / 3):
                x = sx * (W - LEG) + sx * LEG * t
                cuts.append(box(x - 0.35, x + 0.35, y - 1, y + 1, 0.8, 3.5))
    head = box(-12, 12, -22, -8, 14, 38)
    parts.append(hull(head, box(-12, 12, Y0, Y0 + 0.1, 2, 2.01)))                # chin at 45 deg
    for sx in (-1, 1):                                                            # flat square ears
        ear = box(min(sx * 11.9, sx * 15), max(sx * 11.9, sx * 15), -19, -9, 18, 35)
        parts.append(hull(ear, box(min(sx * 11.9, sx * 11.91), max(sx * 11.9, sx * 11.91), -19, -9, 14.9, 14.91)))
        cuts.append(square_eye_front(sx * 6.2, -22, 31.0, s=2.6))
        cuts.append(groove_x(min(sx * 3.8, sx * 8.8), max(sx * 3.8, sx * 8.8), -22, 34.4, w=0.8))   # brows
    # trunk: a square bar from the face down to the floor, with ring grooves
    trunk = chain_box([(0, -23.5, 27.5), (0, -26.5, 19.5), (0, -29.5, 11.5), (0, -32.0, 2.5)], 5.0)
    parts.append(trunk)
    parts.append(box(-2.5, 2.5, -36.0, -29.5, 0, 3.5))                            # trunk tip on the floor
    for z in (8, 14, 20):
        cuts.append(box(-3, 3, -40, -20, z - 0.35, z + 0.35) - box(-2.2, 2.2, -40, -20, z - 1, z + 1))
    for sx in (-1, 1):                                                            # tusks: down to the floor, then up
        parts.append(chain_box([(sx * 6.0, -22.5, 17.0), (sx * 7.5, -29.0, 1.3), (sx * 8.5, -34.0, 9.0), (sx * 8.0, -35.5, 14.0)], 2.6))
    for x, y in ((-3, -5), (0, -6), (3, -5), (-1.5, -2), (1.5, -2)):              # hair tuft
        parts.append(hull(box(x - 1.2, x + 1.2, y - 1.2, y + 1.2, TOP - 0.1, TOP), dot(x, y, TOP + 3.0)))
    parts.append(chain([(0, 21, 24), (0, 24.5, 27.5), (0, 25.5, 31)], 1.0))       # tail
    parts.append(ball_on_cone(1.6, (0, 25.7, 32.6)))
    for sx in (-1, 1):                                                            # hair lines on the sides
        for y in (-2, 4, 10, 16):
            cuts.append(box(sx * W - 0.5, sx * W + 0.5, y - 0.35, y + 0.35, 19, 26))
    return finish(parts, cuts, HERE / "mammoth.stl")


if __name__ == "__main__":
    build()
