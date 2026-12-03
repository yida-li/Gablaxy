"""
Mini Miao the Cosmic Cat, sleeping: printable figure for a Prusa MK4S.

She lies on her belly with her head down on the bed, so almost every part rests on the
plate. Round parts that touch the bed are cut where their surface is at 45 degrees, so
nothing overhangs more than 45 degrees and she prints with no supports.
Units are millimetres, at print size. Z is up; the face looks toward -Y.

Run:  python3 miao.py [scale]
"""

import math
import sys
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, FillRule, Manifold, set_circular_segments
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath

set_circular_segments(96)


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


OUT = Path(__file__).resolve().parent
K45 = 0.7071                          # centre height (x radius) at which a round part meets the bed at 45 degrees
FLOOR = box(-200, 200, -200, 200, 0, 200)


def on_bed(m):
    return m ^ FLOOR


def lying_capsule(a, b, r):
    """A limb lying on the bed: centre line at 0.71 r, cut flat underneath."""
    a = [a[0], a[1], r * K45]
    b = [b[0], b[1], r * K45]
    return on_bed(capsule(a, b, r))


# ---------- head: a soft, rounded pillow (cute = round, big head, big low eyes) ----------
HW, HH, HD = 42.0, 31.0, 31.0
HF = -HD / 2                          # front face
YAW = 10                              # head turned a little toward the viewer, like the photo


def head():
    rt, rb = 15.0, 10.0               # big rounding on top, still soft at the chin
    pts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            pts.append(sphere(rt, [sx * (HW / 2 - rt), sy * (HD / 2 - rt), HH - rt]))
            pts.append(sphere(rb, [sx * (HW / 2 - rb), sy * (HD / 2 - rb), rb * K45]))
    h = Manifold.batch_hull(pts)
    # Chubby cheeks: two soft bulges low on the face.
    for sx in (-1, 1):
        h = h + Manifold.sphere(7.5).scale([1, 0.55, 0.85]).translate([sx * 12.5, HF + 3.2, 7.0])
    return on_bed(h)


def cat_ear(sx):
    """Short, wide ear with a rounded tip and a recessed inner ear."""
    bx = sx * (HW / 2 - 10.5)
    base_z = HH - 7.5
    base = [sphere(3.0, [bx - 5.6, y, base_z]) for y in (-4.0, 3.5)] + \
           [sphere(3.0, [bx + 5.6, y, base_z]) for y in (-4.0, 3.5)]
    tip = sphere(2.9, [bx + sx * 2.6, -0.6, HH + 4.8])
    ear = Manifold.batch_hull(base + [tip])
    inner = Manifold.batch_hull([
        sphere(1.0, [bx - 3.2, -6.6, base_z + 4.2]), sphere(1.0, [bx + 3.2, -6.6, base_z + 4.2]),
        sphere(1.0, [bx + sx * 2.2, -3.8, HH + 3.2]),
    ])
    return ear - inner


def ear_pad(sx):
    """Round robot ear pad on the side of the head, with a 45 degree wedge underneath."""
    x_in, x_out, z = sx * (HW / 2 - 2.0), sx * (HW / 2 + 2.6), 16.5
    pad = Manifold.batch_hull([cyl_x(6.4, 0.6, [x_in, 0.5, z]), cyl_x(6.4, 0.6, [x_out, 0.5, z]),
                               cyl_x(6.4, 0.6, [x_in, 0.5, z - 4.6])])
    hub = cyl_x(4.6, 1.0, [sx * (HW / 2 + 3.0), 0.5, z])
    return pad + hub


def face(h):
    parts = []
    eye_z, eye_x, eye_r = 12.6, 11.8, 5.7           # big and low: a baby face
    for sx in (-1, 1):
        ex = sx * eye_x
        h = h - cyl_y(eye_r, 3, [ex, HF + 0.9, eye_z])
        parts.append(cyl_y(eye_r + 1.1, 1.5, [ex, HF + 0.9, eye_z]) - cyl_y(eye_r, 4, [ex, HF + 2, eye_z]))  # rim
        parts.append(cyl_y(eye_r, 0.7, [ex, HF + 0.9, eye_z]))                                              # closed lid
        # Sleepy lash line: a thick, curved smile across the lower half of the eye.
        arc = cyl_y(4.4, 1.7, [ex, HF + 0.2, eye_z + 1.3]) - cyl_y(3.2, 2, [ex, HF + 1, eye_z + 1.8])
        parts.append(arc ^ box(ex - 6, ex + 6, -40, 40, 0, eye_z - 0.2))
        # Small, soft brow high above the eye.
        brow = cyl_y(6.4, 1.0, [ex, HF + 0.6, eye_z + 1.2]) - cyl_y(5.4, 2, [ex, HF + 1, eye_z + 1.2])
        parts.append(brow ^ box(ex - 3.2, ex + 3.2, -40, 40, eye_z + 5.9, 99))
    # Little round muzzle: two small lobes and a tiny nose.
    mz = 6.0
    for sx in (-1, 1):
        parts.append(Manifold.sphere(2.9).scale([1, 0.8, 0.9]).translate([sx * 2.3, HF - 0.6, mz]))
    parts.append(Manifold.batch_hull([sphere(1.1, [-1.3, HF - 1.9, mz + 2.7]), sphere(1.1, [1.3, HF - 1.9, mz + 2.7]),
                                      sphere(0.9, [0, HF - 2.2, mz + 1.6])]))
    return h, parts


# ---------- body, paws and tail ----------
TW, TL, TH = 29.0, 24.0, 18.0         # a round bean of a body behind the head
TY = HD / 2 + TL / 2 - 5.0


def torso():
    r = 9.0
    return on_bed(rounded_box(0, TY, -r * (1 - K45), TW, TL, TH + r * (1 - K45), r))


def bean_paw(cx, cy, r=5.0, toes_dir=-1):
    """Chubby round paw with three toe beans on the side facing toes_dir (-1 front, +1 back)."""
    p = on_bed(Manifold.sphere(r).scale([1.05, 1.0, 0.78]).translate([cx, cy, r * 0.78 * K45]))
    for dx in (-2.6, 0, 2.6):
        p = p + on_bed(sphere(1.75, [cx + dx, cy + toes_dir * (r - 0.9), 1.75 * K45 + 0.5]))
    return p


def front_paws():
    """Front paws tucked under the chin, peeking out at the corners of the face."""
    parts = []
    for sx in (-1, 1):
        px, py = sx * (HW / 2 - 4.0), HF - 1.6
        shoulder = [sx * (TW / 2 - 3.0), TY - TL / 2 + 4.0]
        parts.append(lying_capsule(shoulder, [px, py + 4.0], 3.6))       # hidden under the head
        parts.append(bean_paw(px, py))
    return parts


def back_feet():
    """Short back legs tucked beside the body, chubby feet showing their toe beans."""
    parts = []
    for sx in (-1, 1):
        hip = [sx * (TW / 2 - 3.0), TY + TL / 2 - 7.0]
        foot = [sx * (TW / 2 + 2.0), TY + TL / 2 + 1.5]
        parts.append(lying_capsule(hip, foot, 4.2))
        parts.append(bean_paw(foot[0], foot[1] + 2.0, r=5.2, toes_dir=1))
    return parts


def tail():
    """Thick segmented tail in a tight curl on the bed."""
    y0 = TY + TL / 2
    pts = [(-2.0, y0 - 3.0), (-5.0, y0 + 3.5), (-2.5, y0 + 9.0), (3.0, y0 + 10.0), (6.5, y0 + 6.0), (4.5, y0 + 2.5)]
    parts = [lying_capsule(a, b, 2.8) for a, b in zip(pts[:-1], pts[1:])]
    for a, b in zip(pts[:-1], pts[1:]):
        x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        parts.append(on_bed(sphere(3.3, [x, y, 2.8 * K45])))
    parts.append(on_bed(sphere(3.1, [pts[-1][0], pts[-1][1], 2.8 * K45])))
    return parts


def build():
    h = head()
    h, face_parts = face(h)
    head_group = h
    for p in [cat_ear(-1), cat_ear(1), ear_pad(-1), ear_pad(1)] + face_parts:
        head_group = head_group + p
    head_group = head_group.rotate([0, 0, -YAW])
    model = head_group + torso()
    for p in front_paws() + back_feet() + tail():
        model = model + p
    return model


def main():
    scale = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
    m = build().scale([scale, scale, scale])
    mesh = m.to_mesh()
    import trimesh

    tm = trimesh.Trimesh(vertices=mesh.vert_properties[:, :3], faces=mesh.tri_verts, process=False)
    tm.apply_translation([0, 0, -tm.bounds[0][2]])
    stl = OUT / "mini_miao_sleeping.stl"
    tm.export(stl)
    ext = tm.bounds[1] - tm.bounds[0]
    print(f"scale {scale}: {ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f} mm")
    print(f"watertight={tm.is_watertight} volume={tm.volume/1000:.1f} cm3 triangles={len(tm.faces)}")


if __name__ == "__main__":
    main()
