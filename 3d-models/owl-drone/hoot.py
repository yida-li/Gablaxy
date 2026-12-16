"""Gablaxy Owl Drone Hoot: a square robot owl with huge round eye lenses, a pointed beak, ear tufts, folded wings
and two little propellers on top. Print size in mm (print at 100%), no supports."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa
from petkit import *  # noqa

HERE = Path(__file__).resolve().parent


def build():
    parts, cuts = [], []
    parts.append(hull(box(-12, 12, -9, 9, 0, 30), box(-10.5, 10.5, -7.5, 7.5, 0, 31.5)))
    for sx in (-1, 1):                                                            # talons
        x0, x1 = sorted((sx * 1.6, sx * 8.4))
        parts.append(box(x0, x1, -13, -6, 0, 3))
        for t in (1 / 3, 2 / 3):
            x = x0 + (x1 - x0) * t
            cuts.append(box(x - 0.35, x + 0.35, -14, -10.5, 0.8, 4))
    for sx in (-1, 1):                                                            # eye lenses with a 45 deg chin
        cx, cz = sx * 5.9, 20.5
        boss = cyl(2.0, 5.6, 5.6, 64).rotate([90, 0, 0]).translate([cx, -9, cz])
        parts.append(hull(boss, box(cx - 3.0, cx + 3.0, -9.01, -9, cz - 7.7, cz - 7.69)))
        cuts.append(cyl(3, 4.0, 4.0, 48).rotate([90, 0, 0]).translate([cx, -9.6, cz]))
        parts.append(cyl(2.4, 2.0, 2.0, 32).rotate([90, 0, 0]).translate([cx, -9.4, cz]))
    parts.append(hull(box(-1.6, 1.6, -12.4, -9, 14.2, 15.6), box(-0.3, 0.3, -9.01, -9, 10.4, 10.41)))  # beak
    for sx in (-1, 1):                                                            # ear tufts
        parts.append(prism_xz([(sx * 5.0, 31.4), (sx * 12.0, 29.9), (sx * 11.2, 37.0)], -8, -2))
    for sx in (-1, 1):                                                            # wings with feather lines
        wing = box(min(sx * 11.9, sx * 13.6), max(sx * 11.9, sx * 13.6), -6, 7, 7, 25)
        parts.append(hull(wing, box(min(sx * 11.9, sx * 11.91), max(sx * 11.9, sx * 11.91), -6, 7, 5.2, 5.21)))
        for z in (11, 15, 19):
            cuts.append(vgroove_y(sx * 13.6, -6.5, 7.5, z, s=0.9))
    for sx in (-1, 1):                                                            # propellers: post, hub, two blades in a V
        x, y = sx * 5.5, 3.0
        parts.append(chain([(x, y, 30.5), (x, y, 35.5)], 1.2))
        parts.append(hull(cyl(1.6, 2.2, 2.2, 32).translate([x, y, 35.6]), dot(x, y, 33.1)))
        for d in (-1, 1):
            parts.append(hull(box(x - 0.9, x + 0.9, y - 0.5, y + 0.5, 36.2, 37.2),
                              box(x - 0.9, x + 0.9, y + d * 6.2 - 0.5, y + d * 6.2 + 0.5, 42.6, 43.6)))
    cuts.append(groove_x(-9, 9, 9, 22, w=0.7, side=1))                            # back hatch
    cuts.append(groove_x(-9, 9, 9, 8, w=0.7, side=1))
    return finish(parts, cuts, HERE / "hoot.stl")


if __name__ == "__main__":
    build()
