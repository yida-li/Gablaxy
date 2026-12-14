"""Gablaxy Alien Pet Blip: a round little alien with three eyes, an antenna and four stubby feet.
Print size in mm (print at 100%). No supports: the body sits on a 45 deg cone, every eye, the antenna ball
and the arm tips have a 45 deg cone under them, and the feet stand straight on the bed."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa
from round import onion, face

HERE = Path(__file__).resolve().parent
R, BASE_R = 15.0, 7.0
S2 = np.sqrt(2)


def dot(x, y, z):
    return cyl(0.01, 0.05, seg=8).translate([x, y, z])


def ball_on_cone(r, c, seg=48):
    """A ball with a 45 deg cone under it, so it prints without support."""
    return hull(sph(r, c, seg), dot(c[0], c[1], c[2] - r * S2))


def build():
    body, zc = onion(R, BASE_R)
    top = zc + R
    m = body
    # four stubby feet, straight sides
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * 7.5, sy * 6.0
            m = m + hull(cyl(0.01, 3.2).translate([x, y, 0]), sph(3.2, (x, y, 3.2), 48), sph(2.0, (x * 0.6, y * 0.6, 7.0), 32))
    # three eyes on top, looking forward (-y)
    eyes = [(-6.5, -4.0, top - 3.0, 4.0), (0.0, -6.0, top - 0.5, 4.6), (6.5, -4.0, top - 3.0, 4.0)]
    for x, y, z, r in eyes:
        m = m + ball_on_cone(r, (x, y, z))
    # antenna with a ball on the end
    m = m + cyl(9.0, 1.1, 1.0, 32).translate([0, 3.0, top - 3.0])
    m = m + ball_on_cone(2.4, (0, 3.0, top + 7.5), 40)
    # two little arms that point out and up
    for sx in (-1, 1):
        tip = (sx * 19.0, -1.0, zc + 1.0)
        m = m + hull(sph(2.4, tip, 32), sph(2.6, (sx * 12.0, -1.0, zc - 6.0), 32), dot(tip[0], tip[1], tip[2] - 2.4 * S2))
    # pupils: a round hole in the front of each eye
    for x, y, z, r in eyes:
        m = m - cyl(4.0, r * 0.42, r * 0.42, 32).rotate([90, 0, 0]).translate([x, y - r + 1.3, z + 0.4])
    # an engraved smile on the front of the body
    m = m - face(R, zc, smile_r=4.5, smile_dz=-3.0, eyes=False)
    return m


if __name__ == "__main__":
    report(build(), HERE / "blip.stl")
