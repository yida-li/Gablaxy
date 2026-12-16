"""Gablaxy Pixel Pig Oinky: a wide blocky robot pig on four stubby legs, with a square snout and two nostrils,
pixel eyes, pointy ears and a corkscrew tail. Print size in mm (print at 100%), no supports."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa
from petkit import *  # noqa

HERE = Path(__file__).resolve().parent


W, Y0, Y1, TOP, LEG = 12.0, -10.0, 18.0, 24.0, 7.0


def build():
    parts, cuts = [], []
    parts.append(box(-W, W, Y0, Y1, 0, TOP))
    cuts.append(belly_vaults(W, Y0, Y1, LEG, spring=4.0))
    for sx in (-1, 1):                                                            # hooves: a split on each leg
        for y in (Y0, Y1):
            x = sx * (W - LEG / 2)
            cuts.append(box(x - 0.35, x + 0.35, y - 1, y + 1, 0, 4.0) if y == Y0 else box(x - 0.35, x + 0.35, y - 1, y + 1, 0, 4.0))
    head = box(-11.5, 11.5, -20, -8, 14, 31)
    parts.append(hull(head, box(-11.5, 11.5, Y0, Y0 + 0.1, 4, 4.01)))             # chin at 45 deg
    snout = box(-6.5, 6.5, -24, -19.9, 17, 26)
    parts.append(hull(snout, box(-6.5, 6.5, -20.01, -20, 12.9, 12.91)))
    for sx in (-1, 1):
        cuts.append(cyl(2, 1.3, 1.3, 24).rotate([90, 0, 0]).translate([sx * 2.4, -22.6, 21.8]))    # nostrils
        cuts.append(square_eye_front(sx * 5.6, -20, 28.0, s=2.6))
        parts.append(prism_xz([(sx * 4.5, 30.9), (sx * 11.5, 30.9), (sx * 10.5, 37.5)], -20, -15))   # ears
    # corkscrew tail
    pts = [(0, 15.6, 13.9), (0, 19.7, 18.0), (1.8, 21.5, 21.0), (0, 23.0, 24.0), (-1.8, 21.5, 27.0), (0, 20.0, 30.0)]
    parts.append(chain(pts, 1.2))
    parts.append(sph(1.5, pts[-1], 24))
    for sx in (-1, 1):
        cuts.append(cyl(1.8, 0.9, 0.9, 20).rotate([0, 90, 0]).translate([-W - 0.9 if sx < 0 else W - 0.9, 4, 19]))
    return finish(parts, cuts, HERE / "oinky.stl")


if __name__ == "__main__":
    build()
