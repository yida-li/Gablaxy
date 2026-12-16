"""Gablaxy Cube Croc Chomp: a long, low blocky crocodile with dice eyes on top of its head, a toothy jaw line,
spikes down its back and a stepped tail. Print size in mm (print at 100%), no supports."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa
from petkit import *  # noqa

HERE = Path(__file__).resolve().parent


def diamond_y(y0, y1, x, z, h):
    """A rod along y with a diamond section (half-diagonal h), for a groove with 45 deg roofs."""
    s = h * math.sqrt(2)
    return Manifold.cube([s, y1 - y0, s], center=True).rotate([0, 45, 0]).translate([x, (y0 + y1) / 2, z])


def diamond_x(x0, x1, y, z, h):
    s = h * math.sqrt(2)
    return Manifold.cube([x1 - x0, s, s], center=True).rotate([45, 0, 0]).translate([(x0 + x1) / 2, y, z])


def build():
    parts, cuts = [], []
    parts.append(box(-9, 9, -6, 28, 0, 12))                                       # body
    parts.append(box(-6.5, 6.5, 27, 38, 0, 9))                                    # stepped tail
    parts.append(box(-4, 4, 37, 47, 0, 6))
    parts.append(box(-2, 2, 46, 55, 0, 3.5))
    parts.append(box(-9, 9, -15, -5, 0, 15))                                      # back of the head
    parts.append(box(-7.5, 7.5, -37, -14, 0, 9.5))                               # snout
    zj = 4.6                                                                      # jaw line, all round the snout
    for sx in (-1, 1):
        cuts.append(diamond_y(-37.5, -14.5, sx * 7.5, zj, 1.5))
    cuts.append(diamond_x(-8, 8, -37, zj, 1.5))
    for i in range(6):                                                            # teeth: notches above the jaw line
        y = -34 + i * 3.4
        for sx in (-1, 1):
            cuts.append(prism_yz([(y - 0.9, zj), (y + 0.9, zj), (y, zj + 2.6)], sx * 7.5 - 0.9 if sx > 0 else -8.5, sx * 7.5 + 1 if sx > 0 else -6.6))
    for x in (-4.5, -1.5, 1.5, 4.5):
        cuts.append(prism_xz([(x - 0.9, zj), (x + 0.9, zj), (x, zj + 2.6)], -38, -36.1))
    for sx in (-1, 1):                                                            # nostrils
        x0, x1 = sorted((sx * 1.4, sx * 3.6))
        parts.append(box(x0, x1, -35.5, -33, 9.5, 11))
    for sx in (-1, 1):                                                            # dice eyes on top
        x0, x1 = sorted((sx * 1.6, sx * 8.4))
        parts.append(box(x0, x1, -14, -7.2, 14.9, 21.7))
        cuts.append(square_eye_front(sx * 5.0, -14, 18.6, s=2.6))
        cuts.append(groove_x(x0 + 0.6, x1 - 0.6, -14, 21.0, w=0.6, depth=0.4))
    for y in range(-2, 27, 6):                                                    # back spikes
        for x in (-4.5, 4.5):
            parts.append(hull(box(x - 1.6, x + 1.6, y - 1.6, y + 1.6, 11.9, 12.0), dot(x, y, 14.6)))
    for y in (31, 35):
        parts.append(hull(box(-1.6, 1.6, y - 1.6, y + 1.6, 8.9, 9.0), dot(0, y, 11.4)))
    for y in (40, 44):
        parts.append(hull(box(-1.3, 1.3, y - 1.3, y + 1.3, 5.9, 6.0), dot(0, y, 7.9)))
    for sx in (-1, 1):                                                            # feet on the floor
        x0, x1 = sorted((sx * 8.5, sx * 13.5))
        for y in (-3, 19):
            parts.append(box(x0, x1, y, y + 7, 0, 4))
            for t in (1 / 3, 2 / 3):
                yy = y + 7 * t
                cuts.append(box(min(sx * 11.2, sx * 14.5), max(sx * 11.2, sx * 14.5), yy - 0.35, yy + 0.35, 0.8, 5))
    for y in (2, 10, 18):                                                         # scale lines on the sides
        for sx in (-1, 1):
            cuts.append(box(sx * 9 - 0.5, sx * 9 + 0.5, y - 0.35, y + 0.35, 5, 11.2))
    return finish(parts, cuts, HERE / "chomp.stl")


if __name__ == "__main__":
    build()
