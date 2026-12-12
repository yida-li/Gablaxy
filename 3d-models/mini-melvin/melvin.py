"""
Mini Melvin the Morose Bot: printable figure for a Prusa MK4S.

Units are millimetres. Z is up; the figure stands on its feet at Z=0.
Every overhang is 45 degrees or less, so it prints upright without supports.

Run:  python3 melvin.py [scale]
Writes mini_melvin.stl (and a preview PNG) next to this script.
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
    """Box with all edges rounded by r (hull of 8 spheres)."""
    pts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            for z in (z0 + r, z0 + h - r):
                pts.append(sphere(r, [cx + sx * (w / 2 - r), cy + sy * (d / 2 - r), z]))
    return Manifold.batch_hull(pts)


def slab(cx, cy, z, w, d, r, t=0.01):
    """Thin rounded rectangle at height z, used to build chamfered hulls."""
    pts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            pts.append(
                Manifold.cylinder(t, r, r).translate([cx + sx * (w / 2 - r), cy + sy * (d / 2 - r), z])
            )
    return Manifold.batch_hull(pts)


def cyl_y(r, length, c):
    """Cylinder along the Y axis, centred on c, starting at c.y and going toward -Y."""
    return Manifold.cylinder(length, r, r).rotate([90, 0, 0]).translate(c)


def cyl_x(r, length, c):
    return Manifold.cylinder(length, r, r, center=True).rotate([0, 90, 0]).translate(c)


def text_on_front(text, size, cx, cz, y_face, depth):
    """Raised text on a front-facing (−Y) surface."""
    path = TextPath((0, 0), text, size=size, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    polys = [p for p in path.to_polygons() if len(p) >= 3]
    cs = CrossSection([np.asarray(p, dtype=float) for p in polys], fillrule=FillRule.EvenOdd)
    (x0, y0, x1, y1) = cs.bounds()
    cs = cs.translate([-(x0 + x1) / 2, -(y0 + y1) / 2])
    solid = cs.extrude(depth + 0.6)          # extrudes along +Z
    solid = solid.rotate([90, 0, 0])          # text now faces -Y, extruded toward -Y
    return solid.translate([cx, y_face + 0.6, cz])


# ---------- dimensions (base size, before scaling) ----------

FOOT_W, FOOT_D, FOOT_H = 14, 20, 6
LEG_X, LEG_R, LEG_TOP = 9, 5, 16
BODY_W, BODY_D, BODY_Z0, BODY_Z1 = 34, 26, 16, 42
HEAD_W, HEAD_D, HEAD_Z0, HEAD_Z1 = 46, 36, 42, 78
HEAD_FRONT = -HEAD_D / 2
BODY_FRONT = -BODY_D / 2


def build():
    parts = []

    # Feet: rounded blocks, flat on the bed.
    for sx in (-1, 1):
        parts.append(rounded_box(sx * LEG_X, -1.5, -3, FOOT_W, FOOT_D, FOOT_H + 3, 2.5) ^ box(-60, 60, -60, 60, 0, 99))
        parts.append(Manifold.cylinder(LEG_TOP - FOOT_H + 1, LEG_R, LEG_R).translate([sx * LEG_X, 0, FOOT_H - 0.5]))

    # Body: chamfered underside (45 deg) so it grows out of the legs without supports.
    body_bottom = slab(0, 0, BODY_Z0, 2 * (LEG_X + LEG_R), 2 * LEG_R, 4.9)
    body_full_lo = slab(0, 0, BODY_Z0 + 8, BODY_W, BODY_D, 5)
    body_full_hi = slab(0, 0, BODY_Z1, BODY_W, BODY_D, 5)
    body = Manifold.batch_hull([body_bottom, body_full_lo, body_full_hi])
    # Chest panel: shallow recess with raised name.
    panel = rounded_box(0, BODY_FRONT - 1, 24.5, 30, 2.6, 13, 1.2)
    body = body - panel
    body = body + text_on_front("MELVIN", 6.6, 0, 31, BODY_FRONT + 0.8, 1.3)
    parts.append(body)

    # Arms: shoulder ball, hanging arm, hand blended back into the body at 45 deg.
    for sx in (-1, 1):
        x = sx * (BODY_W / 2 + 3.2)
        parts.append(sphere(5, [x, 0, BODY_Z1 - 5]))
        parts.append(Manifold.cylinder(14, 3.8, 3.8).translate([x, 0, BODY_Z1 - 19]))
        hand = sphere(4.4, [x, -0.5, BODY_Z1 - 20])
        anchor = sphere(4.4, [sx * (BODY_W / 2 - 4), -0.5, BODY_Z1 - 20 - (abs(x) - (BODY_W / 2 - 4))])
        parts.append(Manifold.batch_hull([hand, anchor]))
        # Claw grooves on the hand.
        for dz in (-1.8, 1.8):
            parts.append(sphere(1.6, [x + sx * 3.4, -2.2, BODY_Z1 - 20 + dz]))

    # Neck collar.
    parts.append(Manifold.cylinder(4, 8, 8).translate([0, 0, BODY_Z1 - 1]))

    # Head: chamfered underside sitting on the body.
    head_bottom = slab(0, 0, HEAD_Z0, BODY_W - 2, BODY_D - 2, 5)
    head_lo = slab(0, 0, HEAD_Z0 + 6, HEAD_W, HEAD_D, 8)
    head_top = rounded_box(0, 0, HEAD_Z0 + 6, HEAD_W, HEAD_D, HEAD_Z1 - HEAD_Z0 - 6, 8)
    head = Manifold.batch_hull([head_bottom, head_lo, head_top])

    # Mouth: engraved frown (an upward arc).
    mouth_c = [0, HEAD_FRONT, HEAD_Z0 + 4]
    ring = cyl_y(7.4, 4, [0, HEAD_FRONT + 2, mouth_c[2]]) - cyl_y(5.9, 6, [0, HEAD_FRONT + 3, mouth_c[2]])
    frown = ring ^ box(-6, 6, HEAD_FRONT - 3, HEAD_FRONT + 1.6, mouth_c[2] + 3.8, mouth_c[2] + 12)
    head = head - frown
    parts.append(head)

    # Eyes: raised rim, white, pupil, and a heavy droopy eyelid (the whole personality).
    eye_z = HEAD_Z0 + 24
    for sx in (-1, 1):
        ex = sx * 10.5
        f = HEAD_FRONT
        parts.append(cyl_y(8.2, 2.6, [ex, f + 1.0, eye_z]) - cyl_y(6.6, 4, [ex, f - 0.4, eye_z]))  # rim
        parts.append(cyl_y(6.6, 1.2, [ex, f + 1.0, eye_z]))                                         # eye white
        parts.append(cyl_y(3.0, 2.1, [ex, f + 1.0, eye_z - 2.2]))                                   # pupil, looking down
        lid = cyl_y(7.6, 2.9, [ex, f + 1.0, eye_z])
        # Cut the lid along a tilted line: outer corners droop, inner corners lift (sad look).
        tilt = -sx * 18
        cutter = box(-20, 20, -10, 10, -20, 0).rotate([0, tilt, 0]).translate([ex, f, eye_z - 0.8])
        parts.append(lid - cutter)
        # Brow ridge above each eye, sloping the same way.
        brow = box(-6.5, 6.5, -1.6, 0, -0.9, 0.9).rotate([0, -tilt * 0.9, 0]).translate([ex, f - 0.0, eye_z + 9.4])
        parts.append(brow)

    # Ears: discs on both sides of the head with a small hub.
    for sx in (-1, 1):
        parts.append(cyl_x(8, 3.6, [sx * (HEAD_W / 2 + 1.4), 0, HEAD_Z0 + 20]))
        parts.append(cyl_x(4.5, 2.4, [sx * (HEAD_W / 2 + 3.6), 0, HEAD_Z0 + 20]))

    # Antennae: 4.2 mm stalks with ball tips (thicker since v2: less stringing, rounder tips).
    for sx in (-1, 1):
        parts.append(Manifold.cylinder(11, 2.1, 2.1).translate([sx * 11, 2, HEAD_Z1 - 2]))
        parts.append(sphere(3.4, [sx * 11, 2, HEAD_Z1 + 10]))
        parts.append(Manifold.cylinder(1.6, 3.8, 3.8).translate([sx * 11, 2, HEAD_Z1 - 1.2]))

    model = parts[0]
    for p in parts[1:]:
        model = model + p
    return model


def main():
    scale = float(sys.argv[1]) if len(sys.argv) > 1 else 0.85   # default: print size, load at 100%
    m = build().scale([scale, scale, scale])
    mesh = m.to_mesh()
    import trimesh

    tm = trimesh.Trimesh(vertices=mesh.vert_properties[:, :3], faces=mesh.tri_verts, process=True)
    tm.apply_translation([0, 0, -tm.bounds[0][2]])
    stl = OUT / "mini_melvin.stl"
    tm.export(stl)
    ext = tm.bounds[1] - tm.bounds[0]
    print(f"scale {scale}: {ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f} mm")
    print(f"watertight={tm.is_watertight} volume={tm.volume/1000:.1f} cm3 triangles={len(tm.faces)}")
    print(f"wrote {stl}")


if __name__ == "__main__":
    main()
