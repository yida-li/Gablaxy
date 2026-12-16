"""Shared parts for the blocky robot pets (the Sprocket family). Print size in mm, Z up, front toward -y.

Rules every pet follows so it prints standing up with no supports:
- nothing hangs out flatter than 45 degrees: ledges are hulled down to the face below at 45 degrees or steeper;
- the belly between legs is two crossing pointed vaults steeper than 45 degrees, so even the creases where
  they meet rise at 45 degrees or more (see `belly_vaults`);
- thin parts (tails, stalks, antennae) are chains of spheres that rise at 45 degrees or more.
"""
import math
import numpy as np
import trimesh
from gx import Manifold, box, cyl, sph, hull, poly  # noqa: F401

S2 = math.sqrt(2)


def dot(x, y, z):
    return cyl(0.01, 0.05, seg=8).translate([x, y, z])


def ball_on_cone(r, c, seg=40):
    """A ball with a 45 degree cone under it, so it can sit on a stalk."""
    return hull(sph(r, c, seg), dot(c[0], c[1], c[2] - r * S2))


def chain(points, r, seg=24):
    """Spheres hulled pairwise along a path: a round rod that bends. Keep each step rising 45 deg or more."""
    parts = [hull(sph(r, a, seg), sph(r, b, seg)) for a, b in zip(points[:-1], points[1:])]
    return Manifold.batch_boolean(parts, __import__("manifold3d").OpType.Add) if len(parts) > 1 else parts[0]


def union(parts):
    return Manifold.batch_boolean(list(parts), __import__("manifold3d").OpType.Add)


def vault_cut(half_w, z_spring, slope, y0, y1):
    """A tunnel between y0 and y1 (along y): straight sides up to z_spring, then a pointed roof rising at `slope`."""
    pts = [(-half_w, -1), (half_w, -1), (half_w, z_spring), (0, z_spring + half_w * slope), (-half_w, z_spring)]
    return poly(pts).extrude(y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])


def belly_vaults(w, y0, y1, leg, spring=5.0, s_long=1.5, s_cross=1.45):
    """Cut under a body box (x -w..w, y y0..y1) to leave four square legs `leg` wide at the corners.
    Roofs at 56 and 55 deg: the creases where they cross rise at about 46 deg."""
    a = vault_cut(w - leg, spring, s_long, y0 - 1, y1 + 1)
    b = vault_cut((y1 - y0) / 2 - leg, spring, s_cross, -w - 1, w + 1).rotate([0, 0, 90]).translate([0, (y0 + y1) / 2, 0])
    return a + b


def ledge45(top, x0, x1, y0, y1, z_top):
    """Hull a part with a sliver lower down so its underside slopes at 45 deg back to the footprint x0..x1, y0..y1.
    The sliver sits as far below z_top as the part reaches out past the footprint."""
    b = top.bounding_box()
    reach = max(x0 - b[0], b[3] - x1, y0 - b[1], b[4] - y1, 0)
    return hull(top, box(x0, x1, y0, y1, z_top - reach - 0.01, z_top - reach))


def eye_front(cx, y_face, cz, r=2.8, pupil=1.2, px=0.0, pz=-0.4):
    """Round eye on a face looking toward -y: a 1.4 mm deep socket and a raised pupil. Returns (cut, add)."""
    cut = cyl(3, r, r, 40).rotate([90, 0, 0]).translate([cx, y_face + 1.4, cz])
    add = cyl(1.6, pupil, pupil, 24).rotate([90, 0, 0]).translate([cx + px, y_face + 1.4, cz + pz])
    return cut, add


def square_eye_front(cx, y_face, cz, s=2.4, depth=0.8):
    """A square pixel eye pressed into a face looking toward -y (a cut)."""
    return box(cx - s / 2, cx + s / 2, y_face - 1, y_face + depth, cz - s / 2, cz + s / 2)


def groove_x(x0, x1, y_face, z, w=0.7, depth=0.6, side=-1):
    """A thin groove along x on a face looking toward -y (side=-1) or +y (side=1). It has a diamond section,
    so its roof slopes at 45 deg (no flat ceiling); `w` is its height on the face, `depth` is ignored."""
    s = w / math.sqrt(2) * 1.0
    return Manifold.cube([x1 - x0, s, s], center=True).rotate([45, 0, 0]).translate([(x0 + x1) / 2, y_face, z])


def check(path, lim=44.0):
    """Area of downward faces flatter than `lim` degrees (above the first layer). Prints and returns it."""
    m = trimesh.load(path)
    n, c, a = m.face_normals, m.triangles_center, m.area_faces
    bad = (n[:, 2] < -math.cos(math.radians(lim))) & (c[:, 2] > 0.3)
    return round(float(a[bad].sum()), 1)


def prism_xz(pts, y0, y1):
    """A flat shape drawn in x-z (seen from the front), extruded from y0 to y1."""
    return poly(pts).extrude(y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])


def prism_yz(pts, x0, x1):
    """A flat shape drawn in y-z (seen from the side), extruded from x0 to x1."""
    return poly(pts).extrude(x1 - x0).rotate([90, 0, 0]).rotate([0, 0, 90]).translate([x0, 0, 0])


def vgroove_y(x_face, y0, y1, z, s=0.9):
    """A V-shaped groove along y on a side face at x = x_face (diamond section, so its roof slopes at 45 deg)."""
    return Manifold.cube([s, y1 - y0, s], center=True).rotate([0, 45, 0]).translate([x_face, (y0 + y1) / 2, z])


def vgroove_x(y_face, x0, x1, z, s=0.9):
    """A V-shaped groove along x on a front or back face at y = y_face."""
    return Manifold.cube([x1 - x0, s, s], center=True).rotate([45, 0, 0]).translate([(x0 + x1) / 2, y_face, z])


def chain_box(points, s):
    """Square rods hulled between points (a blocky bent bar). Keep each step rising 45 deg or more."""
    cubes = [Manifold.cube([s, s, s], center=True).translate(list(p)) for p in points]
    return union([hull(a, b) for a, b in zip(cubes[:-1], cubes[1:])])


def finish(parts, cuts, path):
    """Union the parts, take away the cuts, write the STL, and print the checks."""
    from gx import report
    m = union(parts)
    if cuts:
        m = m - union(cuts)
    tm = report(m, path)
    print(f"    flatter than 44 deg: {check(path)} mm2   bodies={len(m.decompose())}")
    return m
