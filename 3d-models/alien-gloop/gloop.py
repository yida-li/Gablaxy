"""Gablaxy Alien Pet Gloop: a big, friendly jelly alien with two eyes on stalks, little arms and spots.
About 65 mm tall, print size in mm (print at 100%). No supports: the body is half an egg standing on its
flat side (the walls start straight up), the drips round the bottom are half balls on the bed, and every
eye, arm tip and spot has a 45 deg cone under it."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa

HERE = Path(__file__).resolve().parent
RX, RY, RZ = 26.0, 22.0, 42.0      # half egg: width, depth, height
S2 = np.sqrt(2)


def dot(x, y, z):
    return cyl(0.01, 0.05, seg=8).translate([x, y, z])


def ball_on_cone(r, c, seg=48):
    return hull(sph(r, c, seg), dot(c[0], c[1], c[2] - r * S2))


def egg(rx, ry, rz, seg=128):
    return Manifold.sphere(1.0, seg).scale([rx, ry, rz])


def on_surface(x, z, side=-1, inset=0.0):
    """The y of the body surface at (x, z), on the front (side -1) or back (side +1)."""
    t = 1 - (x / RX) ** 2 - (z / RZ) ** 2
    return side * RY * np.sqrt(max(t, 0)) * (1 - inset / RY)


def build():
    floor = box(-60, 60, -60, 60, 0, 80)
    m = egg(RX, RY, RZ)
    # jelly drips round the bottom: half balls sitting on the bed
    for i in range(9):
        a = np.radians(i * 40 + 20)
        x, y = RX * np.cos(a) * 0.98, RY * np.sin(a) * 0.98
        r = 5.0 if i % 2 else 4.0
        m = m + sph(r, (x, y, 0), 48)
    m = m ^ floor
    # two eyes on stalks that lean out a little
    eyes = []
    for sx in (-1, 1):
        a, b = (sx * 7.0, -3.0, RZ - 6.0), (sx * 12.0, -5.0, RZ + 10.0)
        m = m + hull(sph(2.2, a, 32), sph(1.8, b, 32))
        e = (b[0], b[1] - 1.0, b[2] + 4.0, 6.2)
        m = m + ball_on_cone(e[3], e[:3], 64)
        eyes.append(e)
    # little arms that wave out and up
    for sx in (-1, 1):
        tip = (sx * 33.0, -3.0, 24.0)
        m = m + hull(sph(3.2, tip, 40), sph(4.2, (sx * 21.0, -3.0, 14.0), 40), dot(tip[0], tip[1], tip[2] - 3.2 * S2))
    # round spots on the back and the sides
    for x, z, r in [(-10, 30, 3.4), (8, 34, 2.6), (14, 18, 3.8), (-16, 14, 3.0), (0, 22, 2.4), (-2, 8, 3.2)]:
        y = on_surface(x, z, side=1)
        m = m + ball_on_cone(r, (x, y - r * 0.55, z), 40)
    # pupils: round holes in the front of each eye, looking a bit in
    for x, y, z, r in eyes:
        m = m - cyl(5.0, r * 0.42, r * 0.42, 32).rotate([90, 0, 0]).translate([x * 0.92, y - r + 1.6, z + 0.6])
    # a big engraved smile on the front of the body
    zs, sr = 22.0, 9.0
    ring = (cyl(80, sr, sr, 64) - cyl(82, sr - 1.4, sr - 1.4, 64).translate([0, 0, -1])).rotate([90, 0, 0]).translate([0, 40, zs])
    ring = ring ^ box(-sr - 1, sr + 1, -60, 0, zs - sr - 1, zs - 2.0)
    m = m - (ring - egg(RX - 1.8, RY - 1.8, RZ - 1.8))
    # two rosy cheeks next to the smile: shallow round dimples
    for sx in (-1, 1):
        x, z = sx * 12.5, 20.0
        y = on_surface(x, z)
        m = m - sph(2.6, (x, y - 1.6, z), 32)
    return m


if __name__ == "__main__":
    report(build(), HERE / "gloop.stl")
