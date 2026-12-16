"""Gablaxy Turtle-Bot Tank: a blocky robot turtle with a stepped shell like a little pyramid, a square head
resting its chin on the floor, four flipper feet and a stubby tail. Print size in mm (print at 100%), no supports."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa
from petkit import *  # noqa

HERE = Path(__file__).resolve().parent


TIERS = [(16, 18, 0, 6), (13.5, 15.5, 6, 11), (11, 13, 11, 15.5), (8, 10, 15.5, 19), (5, 7, 19, 21.5)]
CY = 4.0


def build():
    parts, cuts = [], []
    for hx, hy, z0, z1 in TIERS:                                                  # stepped shell
        parts.append(box(-hx, hx, CY - hy, CY + hy, z0, z1))
    hx, hy = TIERS[0][:2]
    for x in (-8, 0, 8):                                                          # panel seams on the bottom tier
        if abs(x) > 6:                                                            # (none behind the head)
            cuts.append(box(x - 0.35, x + 0.35, CY - hy - 1, CY - hy + 0.6, 0.8, 6.5))
        cuts.append(box(x - 0.35, x + 0.35, CY + hy - 0.6, CY + hy + 1, 0.8, 6.5))
    for y in (CY - 9, CY, CY + 9):
        for sx in (-1, 1):
            cuts.append(box(sx * hx - 0.6, sx * hx + 0.6, y - 0.35, y + 0.35, 0.8, 6.5))
    for sx in (-1, 1):                                                            # rivets on the top
        for sy in (-1, 1):
            parts.append(hull(box(sx * 3 - 0.9, sx * 3 + 0.9, CY + sy * 5 - 0.9, CY + sy * 5 + 0.9, 21.4, 21.5), dot(sx * 3, CY + sy * 5, 22.6)))
    head = hull(box(-5.5, 5.5, -26, -12, 0, 9), box(-5.5, 5.5, -24.5, -12, 0, 10.5))   # chin on the floor
    parts.append(head)
    for sx in (-1, 1):
        c, a = eye_front(sx * 2.8, -26, 6.0, r=1.9, pupil=0.9, px=sx * 0.3, pz=-0.2)
        cuts.append(c); parts.append(a)
    cuts.append(groove_x(-3.5, 3.5, -26, 2.6, w=0.6))                             # mouth
    for sx in (-1, 1):                                                            # flipper feet, angled out
        for fy, ang in ((-9, -30), (13, 30)):
            f = box(-4, 4, -3, 3, 0, 4).rotate([0, 0, sx * ang]).translate([sx * 17.5, fy, 0])
            parts.append(f)
    parts.append(hull(box(-2.2, 2.2, CY + hy - 1, CY + hy + 1, 0, 3.5), dot(0, CY + hy + 6, 0.6)))   # tail
    return finish(parts, cuts, HERE / "tank.stl")


if __name__ == "__main__":
    build()
