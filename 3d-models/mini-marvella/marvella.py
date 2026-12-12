"""
Mini Marvella the Merry Bot: printable figure for a Prusa MK4S.

Proportions are measured from the product photo (1 px = 0.18 mm at scale 1).
Units are millimetres. Z is up; the figure stands on its boots at Z=0.
Every downward-facing surface slopes at 45 degrees or steeper: she prints upright with no supports.

Run:  python3 marvella.py [scale]
"""

import math
import sys
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, FillRule, Manifold, set_circular_segments
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath

set_circular_segments(96)
OUT = Path(__file__).resolve().parent


# ---------- helpers ----------

def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def sphere(r, c):
    return Manifold.sphere(r).translate(c)


def rounded_box(cx, cy, z0, w, d, h, r):
    pts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            for z in (z0 + r, z0 + h - r):
                pts.append(sphere(r, [cx + sx * (w / 2 - r), cy + sy * (d / 2 - r), z]))
    return Manifold.batch_hull(pts)


def slab(cx, cy, z, w, d, r, t=0.01):
    pts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            pts.append(Manifold.cylinder(t, r, r).translate([cx + sx * (w / 2 - r), cy + sy * (d / 2 - r), z]))
    return Manifold.batch_hull(pts)


def cyl_y(r, length, c):
    """Cylinder along Y: from c.y toward -Y (out of the front face)."""
    return Manifold.cylinder(length, r, r).rotate([90, 0, 0]).translate(c)


def cyl_x(r, length, c):
    return Manifold.cylinder(length, r, r, center=True).rotate([0, 90, 0]).translate(c)


def capsule(a, b, r):
    return Manifold.batch_hull([sphere(r, a), sphere(r, b)])


def text_solid(text, size, cx, cz, y_face, depth):
    """Text solid on a front (-Y) face, from y_face - 0.2 into the part by `depth` (for engraving)."""
    path = TextPath((0, 0), text, size=size, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    polys = [p for p in path.to_polygons() if len(p) >= 3]
    cs = CrossSection([np.asarray(p, dtype=float) for p in polys], fillrule=FillRule.EvenOdd)
    (x0, y0, x1, y1) = cs.bounds()
    cs = cs.translate([-(x0 + x1) / 2, -(y0 + y1) / 2])
    solid = cs.extrude(depth + 2).rotate([90, 0, 0])      # faces -Y, extends toward -Y
    return solid.translate([cx, y_face + depth, cz])


# ---------- dimensions measured from the photo ----------
# Every downward-facing surface slopes at 45 degrees or steeper, so she prints upright with no supports.

BOOT_X, BOOT_W, BOOT_D, BOOT_H = 10, 14, 18, 11.5
LEG_X = 8.5                                   # legs sit under the hips, not at their edges
LEG_R, HIP_Z0, HIP_Z1, HIP_W, HIP_D = 4.6, 18, 24, 25, 17
BODY_W, BODY_D, BODY_Z0, BODY_Z1, BODY_R = 34, 26, 23, 45, 5
HEAD_W, HEAD_D, HEAD_Z0, HEAD_Z1, HEAD_R = 47.5, 35, 43.0, 82, 9.5
HEAD_FRONT = -HEAD_D / 2
BODY_FRONT = -BODY_D / 2


def build():
    parts = []

    # ----- boots and legs -----
    for sx in (-1, 1):
        bx = sx * BOOT_X
        parts.append(rounded_box(bx, -1.8, -5.5, BOOT_W, BOOT_D + 1, BOOT_H + 5.5, 5.6) ^ box(-60, 60, -60, 60, 0, 99))
        lx = sx * LEG_X
        parts.append(Manifold.cylinder(2.4, LEG_R + 1.2, LEG_R + 0.6).translate([lx, 0, BOOT_H - 0.6]))   # ankle cuff
        parts.append(Manifold.cylinder(HIP_Z0 - BOOT_H + 0.5, LEG_R, LEG_R).translate([lx, 0, BOOT_H]))
        parts.append(sphere(LEG_R + 0.6, [lx, 0, 15.4]))                                               # knee

    # ----- hips: bridge between the legs, slopes front and back (hidden from the front) -----
    hip = Manifold.batch_hull([
        slab(0, 0, HIP_Z0, HIP_W, 2 * LEG_R, LEG_R - 0.1),
        slab(0, 0, HIP_Z0 + (HIP_D / 2 - LEG_R), HIP_W, HIP_D, 3),
        slab(0, 0, HIP_Z1 + 1, HIP_W, HIP_D, 3),
    ])
    parts.append(hip)

    # ----- torso: grows out of the hips at 45 degrees, then a rounded box like the photo -----
    # The hips are exactly 4.5 mm inside the torso on every side, so the torso can grow out of them
    # as a uniform 45 degree offset (corners included).
    g = (BODY_W - HIP_W) / 2
    torso = Manifold.batch_hull([
        slab(0, 0, BODY_Z0, HIP_W, HIP_D, 3),
        slab(0, 0, BODY_Z0 + g, BODY_W, BODY_D, 3 + g),
    ] + [sphere(BODY_R, [sx * (BODY_W / 2 - BODY_R), sy * (BODY_D / 2 - BODY_R), BODY_Z1 - BODY_R])
         for sx in (-1, 1) for sy in (-1, 1)])
    torso = torso - text_solid("MINI", 4.6, 0, 37.6, BODY_FRONT, 0.9)
    torso = torso - text_solid("MARVELLA", 4.6, 0, 31.4, BODY_FRONT, 0.9)
    parts.append(torso)

    # ----- arms raised at 50 degrees; each part rests on the one below -----
    for sx in (-1, 1):
        sh = [sx * 19.6, 0, 38.6]
        el = [sx * 23.6, -0.4, 43.4]
        wr = [sx * 28.4, -0.8, 49.2]
        # Shoulder ball with a 45 degree fillet underneath, back into the torso side.
        parts.append(Manifold.batch_hull([sphere(2.6, sh), sphere(0.8, [sx * (BODY_W / 2 - 0.8), 0, sh[2] - 4.4])]))
        parts.append(capsule(sh, el, 2.2))
        parts.append(sphere(2.6, el))
        parts.append(Manifold.batch_hull([sphere(2.7, el), sphere(3.2, wr)]))
        # Palm tapered into the wrist so its underside stays at 45 degrees.
        hc = [sx * 31.4, -0.9, 53.4]
        palm = rounded_box(0, 0, -2.6, 7.6, 4.4, 6.2, 1.8).rotate([0, -sx * 22, 0]).translate(hc)
        parts.append(Manifold.batch_hull([palm, sphere(3.0, wr)]))
        for (ox, oz, tx, tz) in [(-1.9, 2.8, -1.7, 6.2), (0.6, 3.2, 1.0, 6.8), (3.0, 2.4, 3.7, 5.6)]:
            parts.append(capsule([hc[0] + sx * ox, hc[1] - 0.3, hc[2] + oz], [hc[0] + sx * tx, hc[1] - 0.9, hc[2] + tz], 1.5))
        parts.append(capsule([hc[0] - sx * 3.2, hc[1] - 0.4, hc[2] + 0.6], [hc[0] - sx * 4.3, hc[1] - 0.8, hc[2] + 4.0], 1.45))

    # ----- head: rests on the torso through a hidden 45 degree slope -----
    cw, cd = BODY_W - 2.0, BODY_D - 2.0                       # contact patch, 2 mm down inside the torso top
    ix, iy = (HEAD_W - cw) / 2, (HEAD_D - cd) / 2
    rt = HEAD_R
    top = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            top.append(sphere(rt, [sx * (HEAD_W / 2 - rt), sy * (HEAD_D / 2 - rt), HEAD_Z1 - rt]))
    head = Manifold.batch_hull(top + [
        slab(0, 0, HEAD_Z0, cw, cd, 4),
        slab(0, 0, HEAD_Z0 + iy, cw + 2 * iy, HEAD_D, 4 + iy * 0.3),
        slab(0, 0, HEAD_Z0 + ix, HEAD_W, HEAD_D, 4.5),
    ])

    eye_z, eye_x, eye_r = 60.7, 12.8, 7.3
    for sx in (-1, 1):
        head = head - cyl_y(eye_r + 0.9, 3, [sx * eye_x, HEAD_FRONT + 0.9, eye_z])

    mouth_z = 53.6
    mouth = Manifold.batch_hull([
        cyl_y(1.0, 4, [-6.0, HEAD_FRONT + 1.6, mouth_z + 1.6]),
        cyl_y(1.0, 4, [6.0, HEAD_FRONT + 1.6, mouth_z + 1.6]),
        cyl_y(2.0, 4, [-3.4, HEAD_FRONT + 1.6, mouth_z - 0.9]),
        cyl_y(2.0, 4, [3.4, HEAD_FRONT + 1.6, mouth_z - 0.9]),
    ]) ^ box(-9, 9, -40, 40, mouth_z - 6, mouth_z + 2.4)
    head = head - mouth
    parts.append(head)
    parts.append(Manifold.batch_hull([
        cyl_y(1.5, 1.0, [-2.0, HEAD_FRONT + 1.6, mouth_z - 1.7]),
        cyl_y(1.5, 1.0, [2.0, HEAD_FRONT + 1.6, mouth_z - 1.7]),
    ]))

    # Eyes: raised rim, nearly flat lens, crescent highlight engraved low in the lens.
    for sx in (-1, 1):
        ex = sx * eye_x
        f = HEAD_FRONT
        parts.append(cyl_y(eye_r + 0.9, 1.4, [ex, f + 0.9, eye_z]) - cyl_y(eye_r, 4, [ex, f + 2, eye_z]))
        lens = sphere(eye_r * 3.2, [ex, f + 0.9 + eye_r * 3.2 - 1.3, eye_z]) ^ cyl_y(eye_r, 6, [ex, f + 0.9, eye_z])
        crescent = cyl_y(4.2, 8, [ex + sx * 0.4, f + 2, eye_z - 1.9]) - cyl_y(4.3, 10, [ex + sx * 0.9, f + 3, eye_z - 0.1])
        parts.append(lens - (crescent ^ box(-60, 60, f - 4, f + 0.5, 0, 99)))
        parts.append(capsule([ex + sx * 5.6, f + 0.5, eye_z + 8.6], [ex - sx * 3.8, f + 0.5, eye_z + 11.0], 0.9))

    # Ears: rounded top, underside sloped at 45 degrees back into the head.
    for sx in (-1, 1):
        xin, xout = sx * (HEAD_W / 2 - 0.5), sx * (HEAD_W / 2 + 4.1)
        parts.append(Manifold.batch_hull([
            cyl_x(4.6, 0.6, [xin, 0, 65.4]), cyl_x(4.6, 0.6, [xout, 0, 65.4]),
            cyl_x(4.6, 0.6, [xin, 0, 58.6]), cyl_x(4.6, 0.6, [xout, 0, 62.7]),
        ]))
        parts.append(Manifold.batch_hull([cyl_x(3.0, 1.0, [sx * (HEAD_W / 2 + 4.6), 0, 65.0]),
                                          cyl_x(3.0, 1.0, [sx * (HEAD_W / 2 + 4.6), 0, 63.4])]))

    # Antennae: thin stalks with ball tips, set wide apart.
    for sx in (-1, 1):
        x = sx * 16.5
        parts.append(Manifold.cylinder(1.4, 3.0, 3.0).translate([x, 1.5, HEAD_Z1 - 1.0]))
        parts.append(Manifold.cylinder(7.5, 1.9, 1.9).translate([x, 1.5, HEAD_Z1 - 1.5]))
        parts.append(sphere(2.9, [x, 1.5, HEAD_Z1 + 7.5]))

    model = parts[0]
    for p in parts[1:]:
        model = model + p
    return model


def main():
    scale = float(sys.argv[1]) if len(sys.argv) > 1 else 0.85   # default: print size, load at 100%
    m = build().scale([scale, scale, scale])
    mesh = m.to_mesh()
    import trimesh

    tm = trimesh.Trimesh(vertices=mesh.vert_properties[:, :3], faces=mesh.tri_verts, process=False)
    tm.apply_translation([0, 0, -tm.bounds[0][2]])
    stl = OUT / "mini_marvella.stl"
    tm.export(stl)
    ext = tm.bounds[1] - tm.bounds[0]
    print(f"scale {scale}: {ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f} mm")
    print(f"watertight={tm.is_watertight} volume={tm.volume/1000:.1f} cm3 triangles={len(tm.faces)}")


if __name__ == "__main__":
    main()
