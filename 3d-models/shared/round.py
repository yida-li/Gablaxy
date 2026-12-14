"""Round things that print without supports: a ball sits on a 45 deg cone (an onion shape), so no
part of its underside is flatter than 45 deg."""
import numpy as np
from gx import Manifold, cyl, sph, hull, box


def onion(R, base_r):
    """A ball of radius R on a 45 deg cone that stands on a flat disc of radius base_r. Returns (solid, centre z)."""
    zc = R * np.sqrt(2) - base_r
    # a wide base can push the bottom of the ball below the bed, so cut it flat at z = 0
    return hull(sph(R, (0, 0, zc), 96), cyl(0.01, base_r)) ^ box(-R - 1, R + 1, -R - 1, R + 1, 0, zc + R + 1), zc


def face(R, zc, eye_dx=4.0, eye_dz=2.5, eye_r=1.3, smile_r=4.0, depth=1.6, smile_dz=-1.5, eyes=True):
    """Cuts for a little face on the -y side of a ball: two round eyes and a smile."""
    cuts = Manifold()
    for sx in ((-1, 1) if eyes else ()):
        x, z = sx * eye_dx, zc + eye_dz
        y = -np.sqrt(max(R * R - x * x - (z - zc) ** 2, 0))
        cuts = cuts + cyl(depth + 2, eye_r, eye_r, 32).rotate([90, 0, 0]).translate([x, y + depth, z])
    zs = zc + smile_dz
    arc = (cyl(R + 4, smile_r, smile_r, 48) - cyl(R + 6, smile_r - 1.0, smile_r - 1.0, 48).translate([0, 0, -1])).rotate([90, 0, 0])
    arc = arc.translate([0, 2, zs]) ^ box(-smile_r - 1, smile_r + 1, -R - 3, 0, zs - smile_r - 1, zs - 0.8)
    ball_in = sph(R - depth, (0, 0, zc), 96)
    return cuts + (arc - ball_in)
