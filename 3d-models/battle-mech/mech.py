"""Gablaxy Battle Mech MX-1: a big walking battle robot with an open cockpit in its chest that a bot walks
into (Melvin, Yida and the rest of the crew). Boot pockets in the cockpit floor hold the pilot.
Print size in mm (print at 100%), about 21 cm tall. Prints standing up with no supports: the cockpit and the
crotch are pointed 45 deg arches, everything that hangs (fists, shoulder pads, chest, back pack) has a 45 deg
chamfer under it, and the cannon leans 35 deg off vertical."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa

HERE = Path(__file__).resolve().parent
S2 = np.sqrt(2)

# cockpit: a pointed arch tunnel, open at the front
CW = 28.0                 # half width inside (Melvin is 47.3 mm wide with his arms, Yida 54)
SPRING = 66.0             # straight walls this high above the floor, then 45 deg to a point (apex 92 mm up)
FLOOR = 74.0              # top of the cockpit floor
CY0, CY1 = -20.0, 18.0    # cockpit front (open) and back wall
TX, TY0, TY1 = 32.0, -20.0, 22.0   # torso half width, front, back
TOP = FLOOR + SPRING + CW + 8.0     # top of the torso


def hang(x0, x1, y0, y1, z0, z1, inset):
    """A block that hangs in the air with a 45 deg chamfer all round its bottom."""
    ix = min(inset, (x1 - x0) / 2 - 0.05)   # thin blocks get a steeper (still printable) chamfer
    iy = min(inset, (y1 - y0) / 2 - 0.05)
    return hull(box(x0, x1, y0, y1, z0 + inset, z1), box(x0 + ix, x1 - ix, y0 + iy, y1 - iy, z0, z0 + 0.01))


def dot(x, y, z):
    return cyl(0.01, 0.05, seg=8).translate([x, y, z])


def ball_on_cone(r, c, seg=40):
    return hull(sph(r, c, seg), dot(c[0], c[1], c[2] - r * S2))


def star(r_out, r_in, n=5):
    pts = [((r_out if i % 2 == 0 else r_in) * np.sin(np.pi * i / n), (r_out if i % 2 == 0 else r_in) * np.cos(np.pi * i / n)) for i in range(2 * n)]
    return poly(pts)


def legs():
    m = Manifold()
    for sx in (-1, 1):
        x0, x1 = sorted((sx * 5.0, sx * 30.0))
        m = m + box(x0 - (1 if sx < 0 else 0), x1 + (1 if sx > 0 else 0), -26, 20, 0, 12)   # big boots, toes forward
        m = m + box(x0, x1, -16, 18, 12, 56)                              # shins, as deep as the hips
        # toe armour: a sloped wedge on top of the boot
        m = m + hull(box(x0 + 2, x1 - 2, -26, -16, 12, 12.01), box(x0 + 2, x1 - 2, -17, -16, 12, 21))
        # pointed knee armour: a wedge that sticks out at the knee, 45 deg below
        xm = (x0 + x1) / 2
        m = m + hull(box(x0 + 2, x1 - 2, -16.1, -16, 32, 54), box(xm - 4, xm + 4, -23, -22.9, 39, 47))
        # calf armour on the outer side, 45 deg bottom
        xo = sx * 30.0
        ca, cb = sorted((xo, xo + sx * 3.5))
        m = m + hull(box(ca, cb, -10, 14, 22, 50), box(*sorted((xo, xo + sx * 0.05)), -10, 14, 18.5, 50))
        # heel thruster on the back of each boot
        m = m + hull(box(x0 + 5, x1 - 5, 20, 24, 0, 8), box(x0 + 7, x1 - 7, 20, 21, 0, 11))
    # hips: one block over both legs, with a pointed arch between the legs that reaches up into it
    m = m + box(-30, 30, -16, 18, 52, FLOOR - 4)
    m = m - door_cut(5.0, 52.5, -1, -40, 40)
    # hip skirt plates on the front, steep bottoms
    for sx in (-1, 1):
        x0, x1 = sorted((sx * 7.0, sx * 28.0))
        m = m + hang(x0, x1, -19, -16, 48, FLOOR - 6, 3)
    m = m - text_front("MX-1", 6.5, 0, -16, 62, 0.8)
    return m


def torso():
    # torso block on a 45 deg chamfer over the hips
    t = hull(box(-TX, TX, TY0, TY1, FLOOR, TOP), box(-30, 30, -16, 18, FLOOR - 4, FLOOR - 3.99))
    # the cockpit: pointed arch tunnel from the open front to the back wall
    t = t - door_cut(CW, FLOOR + SPRING, FLOOR, CY0 - 3, CY1)
    t = t - boot_pockets(FLOOR, 0.0, 0.0)
    # a raised frame round the cockpit opening
    outer = poly(gothic(CW + 3.5, FLOOR + SPRING, FLOOR)).extrude(2.0).rotate([90, 0, 0]).translate([0, TY0, 0])
    inner = poly(gothic(CW, FLOOR + SPRING, FLOOR - 1)).extrude(4.0).rotate([90, 0, 0]).translate([0, TY0 + 1, 0])
    t = t + (outer - inner)
    # angular chest armour in the corners beside the cockpit arch, with slanted vents
    sz = FLOOR + SPRING
    for sx in (-1, 1):
        tri = [(TX, sz - 1), (TX, TOP - 1), (CW + 3.5 - (TOP - 1 - sz), TOP - 1)]
        plate = poly([(sx * x, z) for x, z in tri]).extrude(2.5).rotate([90, 0, 0]).translate([0, TY0, 0])
        for k in range(3):
            z0 = TOP - 9 - k * 5
            slot = hull(box(*sorted((sx * (TX - 2), sx * (TX - 9))), TY0 - 3, TY0 + 0.5, z0, z0 + 1.6))
            plate = plate - slot
        t = t + plate
    # panel lines on the sides
    for sx in (-1, 1):
        x = sx * TX
        t = t - box(x - 0.6, x + 0.6, TY0 - 1, TY1 + 1, 108, 109.2)
    return t


def arms():
    m = Manifold()
    for sx in (-1, 1):
        def bx(a, b, *r):
            lo, hi = sorted((sx * a, sx * b))
            return lo, hi
        xa, xb = bx(TX - 1, TX + 13)
        m = m + box(xa, xb, -9, 11, 108, TOP - 8)                        # upper arm
        xa, xb = bx(TX - 1, TX + 16)
        m = m + hang(xa, xb, -12, 14, 86, 110, 3)                         # forearm
        xa, xb = bx(TX + 1, TX + 15)
        m = m + hang(xa, xb, 11, 18, 98, 116, 3)                          # elbow guard on the back
        xa, xb = bx(TX + 2, TX + 14)
        m = m + hang(xa, xb, -8, 10, 72, 87, 5.9)                           # fist
        for z in (76, 80):                                                # knuckle lines
            m = m - box(xa + 1, xb - 1, -9, -7.2, z, z + 0.7)
        # big shoulder armour
        xa, xb = bx(TX - 4, TX + 20)
        m = m + hang(xa, xb, -17, 19, TOP - 22, TOP - 2, 7)
        m = m + hull(box(xa + 2, xb - 2, -15, 17, TOP - 2, TOP - 1.99), box(xa + 5, xb - 5, -12, 14, TOP + 3, TOP + 3.01))
    # left arm: a shield with a star on it
    sh = hull(box(-TX - 21, -TX - 16, -22, 22, 96, 124), box(-TX - 21, -TX - 16, -0.5, 0.5, 74, 74.01))
    sh = sh - star(8, 3.4).extrude(2).rotate([0, -90, 0]).translate([-TX - 20.2, 0, 108])
    m = m + sh + box(-TX - 17, -TX - 15, -6, 8, 92, 104)                 # shield grip on the forearm
    # right shoulder: a cannon that leans forward 35 deg off vertical
    tilt = np.radians(35)
    base = np.array([TX + 8, 6.0, TOP + 2])
    tip = base + 38 * np.array([0, -np.sin(tilt), np.cos(tilt)])
    barrel = hull(sph(4.2, base, 40), sph(3.6, tip, 40))
    bore = hull(sph(1.8, tip + 6 * np.array([0, -np.sin(tilt), np.cos(tilt)]), 24), sph(1.8, tip - 10 * np.array([0, -np.sin(tilt), np.cos(tilt)]), 24))
    m = m + hull(box(TX + 2, TX + 14, -2, 14, TOP + 2, TOP + 10), box(TX + 4, TX + 12, 0, 12, TOP + 2, TOP + 2.01)) + barrel - bore
    return m


def back():
    m = hull(box(-20, 20, TY1, TY1 + 12, 124, TOP - 4), box(-20, 20, TY1, TY1 + 0.01, 112, 113))
    for sx in (-1, 1):
        c = (sx * 10.0, TY1 + 7.0)
        m = m + cyl(5.5, 1.0, 6.0, 48).translate([c[0], c[1], 108])       # nozzle tapering down (42 deg)
        m = m + cyl(4, 6.0, 6.0, 48).translate([c[0], c[1], 113.5])       # nozzle ring
        m = m + cyl(12, 4.2, 4.2, 48).translate([c[0], c[1], 117])        # thruster body up into the pack
    # vents on the back pack
    for z in (136, 142, 148, 154):
        m = m - hull(box(-14, 14, TY1 + 11.2, TY1 + 13, z, z + 0.4), box(-14, 14, TY1 + 12.9, TY1 + 13, z, z + 2.3))
    return m


def head():
    m = box(-10, 10, -6, 12, TOP, TOP + 4)                                # neck
    m = m + hull(box(-15, 15, -13, 15, TOP + 10, TOP + 22), box(-12, 12, -10, 12, TOP + 25, TOP + 25.01),
                 box(-10, 10, -6, 12, TOP + 4, TOP + 4.01))                # head, 45 deg chin down to the neck
    m = m - hull(box(-12, 12, -14, -11.5, TOP + 12, TOP + 14.5), box(-12, 12, -14, -13.9, TOP + 12, TOP + 16.9))  # visor slit
    for sx in (-1, 1):                                                    # two lights in the visor
        m = m + cyl(2.2, 1.7, 1.7, 24).rotate([90, 0, 0]).translate([sx * 5.5, -11.5, TOP + 14])
    for sx in (-1, 1):                                                    # cheek guards
        ca, cb = sorted((sx * 15, sx * 17.5))
        m = m + hull(box(ca, cb, -12, 6, TOP + 12, TOP + 22), box(*sorted((sx * 15, sx * 15.05)), -12, 6, TOP + 9.5, TOP + 22))
    # a crest along the middle of the head, rising toward the back
    m = m + hull(box(-1.2, 1.2, -9, -7, TOP + 25, TOP + 25.5), box(-1.2, 1.2, 4, 10, TOP + 25, TOP + 33))
    for sx in (-1, 1):                                                    # antennae, like Melvin's
        x = sx * 8.0
        m = m + cyl(8, 1.2, 1.2, 24).translate([x, 4, TOP + 24])
        m = m + ball_on_cone(2.4, (x, 4, TOP + 33.5))
    return m


def build():
    return legs() + torso() + arms() + back() + head()


if __name__ == "__main__":
    m = build()
    report(m, HERE / "mech.stl")
    print("pilot fit (mm3 overlap, 0 = fits):", fit_check(m, FLOOR))
