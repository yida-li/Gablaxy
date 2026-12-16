"""Gablaxy Penguin Unit Waddle: a tall blocky robot penguin with a visor for eyes, a beak, flippers, a belly
panel, flat feet and a little antenna. Print size in mm (print at 100%), no supports."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa
from petkit import *  # noqa

HERE = Path(__file__).resolve().parent


def build():
    parts, cuts = [], []
    parts.append(hull(box(-11, 11, -9, 9, 0, 43), box(-9, 9, -7, 7, 0, 46)))       # body with a chamfered top
    for sx in (-1, 1):                                                            # flat feet
        x0, x1 = sorted((sx * 1.6, sx * 9.5))
        parts.append(box(x0, x1, -15, -6, 0, 3))
        for t in (1 / 3, 2 / 3):
            x = x0 + (x1 - x0) * t
            cuts.append(box(x - 0.35, x + 0.35, -16, -12.5, 0.8, 4))
    belly = box(-7.5, 7.5, -9.8, -9, 6, 30)
    parts.append(hull(belly, box(-7.5, 7.5, -9.01, -9, 5.2, 5.21)))               # belly panel
    for z in (12, 18, 24):
        cuts.append(groove_x(-6.5, 6.5, -9.8, z, w=0.6, depth=0.4))
    # visor: a recess with a 45 deg roof, two light bars inside
    cuts.append(hull(box(-8.5, 8.5, -10, -9, 33, 39), box(-8.5, 8.5, -9, -7.8, 33, 37.8)))
    for sx in (-1, 1):
        x0, x1 = sorted((sx * 2.2, sx * 6.2))
        parts.append(hull(box(x0, x1, -8.7, -7.8, 34.8, 36.6), box(x0, x1, -7.81, -7.8, 34.0, 34.01)))
    parts.append(hull(box(-2.6, 2.6, -12.2, -9, 30.4, 32.4), box(-2.6, 2.6, -9.01, -9, 27.2, 27.21)))   # beak
    for sx in (-1, 1):                                                            # flippers
        pts = [(sx * 10.9, 40), (sx * 13.6, 38), (sx * 14.6, 19), (sx * 10.9, 12)]
        parts.append(prism_xz(pts, -4, 4))
        for z in (24, 29, 34):
            cuts.append(vgroove_y(sx * (14.6 - (z - 19) / 19 * 1.0), -4.5, 4.5, z, s=1.0))
    parts.append(chain([(0, 0, 45), (0, 0, 51.5)], 1.2))                          # antenna
    parts.append(ball_on_cone(2.1, (0, 0, 53.6)))
    cuts.append(groove_x(-9, 9, 9, 20, w=0.6, side=1))                            # hatch on the back
    cuts.append(groove_x(-9, 9, 9, 34, w=0.6, side=1))
    return finish(parts, cuts, HERE / "waddle.stl")


if __name__ == "__main__":
    build()
