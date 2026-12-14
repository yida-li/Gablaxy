"""Gablaxy Alien Pet Pip: a tiny one-eyed alien with two bobble antennae and two little feet.
About 25 mm tall, print size in mm (print at 100%). No supports: the body is a ball on a 45 deg cone,
the eye and the antenna balls have 45 deg cones under them, and the feet stand straight on the bed."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa
from round import onion, face

HERE = Path(__file__).resolve().parent
R, BASE_R = 8.5, 5.5
S2 = np.sqrt(2)


def dot(x, y, z):
    return cyl(0.01, 0.05, seg=8).translate([x, y, z])


def ball_on_cone(r, c, seg=48):
    return hull(sph(r, c, seg), dot(c[0], c[1], c[2] - r * S2))


def build():
    body, zc = onion(R, BASE_R)
    top = zc + R
    m = body
    # two round feet at the front
    for sx in (-1, 1):
        x, y = sx * 4.0, -3.5
        m = m + hull(cyl(0.01, 2.4).translate([x, y, 0]), sph(2.4, (x, y, 2.4), 40), sph(1.6, (x * 0.5, y * 0.5, 5.0), 24))
    # one big eye on the front of the head
    eye = (0.0, -4.6, top - 3.2, 4.4)
    m = m + ball_on_cone(eye[3], eye[:3])
    # two antennae that lean out, each with a bobble on top
    for sx in (-1, 1):
        a, b = (sx * 3.0, 1.0, top - 2.0), (sx * 6.0, 1.5, top + 5.5)
        m = m + hull(sph(1.2, a, 24), sph(1.1, b, 24))
        m = m + ball_on_cone(1.9, (b[0], b[1], b[2] + 1.2), 32)
    # pupil: a round hole in the front of the eye
    x, y, z, r = eye
    m = m - cyl(4.0, r * 0.45, r * 0.45, 32).rotate([90, 0, 0]).translate([x, y - r + 1.3, z + 0.3])
    # a small smile under the eye
    m = m - face(R, zc, smile_r=2.6, smile_dz=-3.2, depth=1.1, eyes=False)
    return m


if __name__ == "__main__":
    report(build(), HERE / "pip.stl")
