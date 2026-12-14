"""Gablaxy Planet Pals: three little planets with faces, printed together as a set.
  Ringo: a ringed planet. Crater: a small cratered moon. Stripes: a banded gas planet.
Print size in mm (print at 100%). No supports: each planet sits on a 45 deg cone, the ring's
underside is a 45 deg cone, the stripes have 45 deg undersides and the craters are on the top half."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa
from round import onion, face

HERE = Path(__file__).resolve().parent


def disc(r, z):
    return cyl(0.01, r).translate([0, 0, z])


def ringo(R=15.0):
    p, zc = onion(R, 6.5)
    ring_r, t = 23.0, 1.8
    # the ring's underside is a 45 deg cone that runs all the way down to the bed, so nothing hangs in the air
    ring = hull(disc(ring_r - zc, 0), disc(ring_r, zc), disc(ring_r, zc + t))
    ring = ring - (cyl(0.8, ring_r - 3.2) - cyl(0.8, ring_r - 4.4)).translate([0, 0, zc + t - 0.6])   # a groove on the ring
    p = p + ring
    return p - face(R, zc, eye_dx=4.2, eye_dz=7.5, smile_dz=5.0, smile_r=3.2), zc


def crater(R=11.0):
    p, zc = onion(R, 4.5)
    for el, az, cr in ((55, 40, 3.0), (40, 150, 2.4), (65, 230, 2.6), (35, 300, 2.0), (75, 120, 1.8)):
        e, a = np.radians(el), np.radians(az)
        c = (R * np.cos(e) * np.cos(a), R * np.cos(e) * np.sin(a), zc + R * np.sin(e))
        p = p - sph(cr, c, 32)
    return p - face(R, zc, eye_dx=3.4, eye_dz=1.5, eye_r=1.1, smile_r=2.8, smile_dz=-1.0), zc


def stripes(R=13.0):
    p, zc = onion(R, 5.5)
    rs = lambda z: np.sqrt(max(R * R - (z - zc) ** 2, 0.01))
    for dz in (4.6, 9.2):
        z0 = zc + dz
        band = hull(disc(rs(z0), z0), disc(rs(z0 + 0.9) + 0.9, z0 + 0.9), disc(rs(z0 + 2.0) + 0.9, z0 + 2.0))
        p = p + band
    return p - face(R, zc, eye_dx=4.0, eye_dz=1.8, smile_dz=-1.2, smile_r=3.4), zc


def build():
    a, _ = ringo()
    b, _ = crater()
    c, _ = stripes()
    return a + b.translate([-42, 4, 0]) + c.translate([40, 2, 0])


if __name__ == "__main__":
    m = build()
    report(m, HERE / "planet_pals.stl")
