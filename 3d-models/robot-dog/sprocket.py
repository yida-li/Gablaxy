"""Gablaxy Robot Dog Sprocket: a blocky little robot dog with floppy square ears, a big snout, square paws
and an antenna tail. Print size in mm (print at 100%). No supports: the belly is a pointed 45 deg vault
between the four legs, the chest, the chin and the bottoms of the ears slope at 45 deg, and the tail ball
has a 45 deg cone under it."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa

HERE = Path(__file__).resolve().parent
S2 = np.sqrt(2)
W = 12.5              # half width of the body
Y0, Y1 = -14.0, 24.0  # body front and back
TOP = 27.0            # top of the body
LEG = 7.5             # legs are 7.5 x 7.5 mm
HW = 11.0             # half width of the head


def dot(x, y, z):
    return cyl(0.01, 0.05, seg=8).translate([x, y, z])


def ball_on_cone(r, c, seg=40):
    return hull(sph(r, c, seg), dot(c[0], c[1], c[2] - r * S2))


def build():
    # body: one block with a pointed vault cut under it, so four square legs are left at the corners
    m = box(-W, W, Y0, Y1, 0, TOP)
    m = m - door_cut(W - LEG, 7.0, -1, Y0 - 1, Y1 + 1)
    m = m - door_cut((Y1 - Y0) / 2 - LEG, 7.0, -1, -W - 1, W + 1).rotate([0, 0, 90]).translate([0, (Y0 + Y1) / 2, 0])
    # square paws that poke out in front of each leg, with two toe grooves on the front ones
    for sx in (-1, 1):
        x0, x1 = sorted((sx * (W - LEG), sx * W))
        for y in (Y0, Y1 - LEG):
            m = m + box(x0, x1, y - 3.0, y + 0.5, 0, 3.0)
            for t in (1 / 3, 2 / 3):
                x = x0 + (x1 - x0) * t
                m = m - box(x - 0.35, x + 0.35, y - 4, y - 1.2, 0.8, 4)
    # head on a 45 deg chest, and a snout on a 45 deg chin
    m = m + hull(box(-HW, HW, -24, -6, 21, 43), box(-HW, HW, Y0, Y0 + 0.1, 12.5, 12.51))
    m = m + hull(box(-6.5, 6.5, -30, -24, 27, 34), box(-6.5, 6.5, -24.1, -24, 21, 21.01))
    m = m + box(-3.2, 3.2, -30.2, -26.5, 33.9, 36.2)                 # nose, on top of the snout
    m = m - box(-4.0, 4.0, -31, -29.2, 29.6, 30.4)                    # mouth line
    # floppy square ears on the sides of the head, with 45 deg bottoms
    for sx in (-1, 1):
        x0, x1 = sorted((sx * HW, sx * (HW + 2.5)))
        xi = sx * HW
        m = m + hull(box(x0, x1, -21, -13, 31, 44), box(min(xi, xi + sx * 0.1), max(xi, xi + sx * 0.1), -21, -13, 28.5, 44))
    # round eyes, each with a raised pupil
    for sx in (-1, 1):
        c = (sx * 5.5, -24.0, 38.5)
        m = m - cyl(3, 2.8, 2.8, 40).rotate([90, 0, 0]).translate([c[0], c[1] + 1.4, c[2]])
        m = m + cyl(1.6, 1.2, 1.2, 24).rotate([90, 0, 0]).translate([c[0] + sx * 0.7, c[1] + 1.4, c[2] - 0.5])
    # antenna tail that sticks up and back, with a ball on the end
    m = m + hull(sph(1.8, (0, Y1 - 1.5, TOP - 2), 24), sph(1.5, (0, Y1 + 5.0, TOP + 8.0), 24))
    m = m + ball_on_cone(2.6, (0, Y1 + 5.6, TOP + 10.5))
    # robot details: a hatch on the back and bolts on the sides
    m = m - rounded_rect(14, 18, 1.5).extrude(2).translate([0, 6, TOP - 0.8])
    m = m + rounded_rect(10, 3, 1.0).extrude(0.8).translate([0, 6, TOP - 0.8])
    for sx in (-1, 1):
        for y in (Y0 + 3.5, Y1 - 3.5):
            m = m - cyl(1.8, 1.0, 1.0, 20).rotate([0, 90, 0]).translate([-W - 1.0 if sx < 0 else W - 0.8, y, TOP - 4])
    return m


if __name__ == "__main__":
    report(build(), HERE / "sprocket.stl")
