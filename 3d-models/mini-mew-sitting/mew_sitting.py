"""
Mini Mew the Rat Robot, sitting with her cheese: printable figure for a Prusa MK4S.

She sits on her bottom with her legs stretched forward on the bed and her feet upright, holding a
cheese wedge in both hands. The cheese stands on her lap, her hands rest on her thighs, and every
arm segment is braced back into the body at 45 degrees, so the whole figure prints upright with
no supports. Units are millimetres at full size. Z is up; the face looks toward -Y.

Run:  python3 mew_sitting.py [scale]
"""

import sys
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, FillRule, Manifold, set_circular_segments
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath

set_circular_segments(80)
OUT = Path(__file__).resolve().parent
K45 = 0.7071
FLOOR = Manifold.cube([400, 400, 200]).translate([-200, -200, 0])


# ---------- helpers ----------

def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def sphere(r, c):
    return Manifold.sphere(r).translate(list(c))


def capsule(a, b, r):
    return Manifold.batch_hull([sphere(r, a), sphere(r, b)])


def cyl_y(r, length, c):
    """Cylinder along Y: from c.y toward -Y (out of a front face)."""
    return Manifold.cylinder(length, r, r).rotate([90, 0, 0]).translate(list(c))


def cyl_x(r, length, c):
    return Manifold.cylinder(length, r, r, center=True).rotate([0, 90, 0]).translate(list(c))


def on_bed(m):
    return m ^ FLOOR


def rounded_box(cx, cy, z0, w, d, h, r):
    pts = [sphere(r, [cx + sx * (w / 2 - r), cy + sy * (d / 2 - r), z]) for sx in (-1, 1) for sy in (-1, 1)
           for z in (z0 + r, z0 + h - r)]
    return Manifold.batch_hull(pts)


def slab(cx, cy, z, w, d, r, t=0.01):
    pts = [Manifold.cylinder(t, r, r).translate([cx + sx * (w / 2 - r), cy + sy * (d / 2 - r), z])
           for sx in (-1, 1) for sy in (-1, 1)]
    return Manifold.batch_hull(pts)


def text_solid(text, size, cx, cz, y_face, depth):
    path = TextPath((0, 0), text, size=size, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    polys = [p for p in path.to_polygons() if len(p) >= 3]
    cs = CrossSection([np.asarray(p, dtype=float) for p in polys], fillrule=FillRule.EvenOdd)
    (x0, y0, x1, y1) = cs.bounds()
    cs = cs.translate([-(x0 + x1) / 2, -(y0 + y1) / 2])
    return cs.extrude(depth + 3).rotate([90, 0, 0]).translate([cx, y_face + depth, cz])


def braced(a, b, r, anchor_y):
    """Capsule a-b plus a 45 degree web back to anchor_y (inside the body), so its underside never overhangs."""
    pts = [sphere(r, a), sphere(r, b)]
    for p in (a, b):
        d = abs(p[1] - anchor_y)
        pts.append(sphere(0.4, [p[0], anchor_y, p[2] - r - d + 0.4]))
    return Manifold.batch_hull(pts)


# ---------- body: a pear that sits on the bed (wider at the bottom, so no overhang) ----------
BODY_Y = 2.0                       # the body sits a little back, legs and cheese in front
BODY_TOP = 35.0
BODY_FRONT_TOP = BODY_Y - 13.0     # front surface at the top of the torso
BODY_FRONT_BOT = BODY_Y - 17.0     # front surface at the bed


def body_front_y(z):
    return BODY_FRONT_BOT + (BODY_FRONT_TOP - BODY_FRONT_BOT) * z / BODY_TOP


def body():
    r = 6.0
    top = [sphere(r, [sx * (16 - r), BODY_Y + sy * (13 - r), BODY_TOP - r]) for sx in (-1, 1) for sy in (-1, 1)]
    bottom = slab(0, BODY_Y, 0, 40, 34, 9)
    b = Manifold.batch_hull(top + [bottom])
    b = b - text_solid("MINI", 4.2, 0, 28.2, body_front_y(28.2), 0.9)
    b = b - text_solid("MEW", 6.2, 0, 22.6, body_front_y(22.6), 1.0)
    return b


# ---------- head: rests on the torso through a hidden 45 degree bevel ----------
HEAD_W, HEAD_D, HEAD_H = 46.0, 34.0, 38.0
HEAD_Z0 = BODY_TOP - 2.5
HEAD_Z1 = HEAD_Z0 + HEAD_H
HF = BODY_Y - HEAD_D / 2           # front face of the head


def head():
    cw, cd = 30.0, 24.0                                           # contact patch on top of the torso
    ix, iy = (HEAD_W - cw) / 2, (HEAD_D - cd) / 2
    rt = 12.5
    top = [sphere(rt, [sx * (HEAD_W / 2 - rt), BODY_Y + sy * (HEAD_D / 2 - rt), HEAD_Z1 - rt])
           for sx in (-1, 1) for sy in (-1, 1)]
    return Manifold.batch_hull(top + [
        slab(0, BODY_Y, HEAD_Z0, cw, cd, 4),
        slab(0, BODY_Y, HEAD_Z0 + iy, cw + 2 * iy, HEAD_D, 4 + iy * 0.3),
        slab(0, BODY_Y, HEAD_Z0 + ix, HEAD_W, HEAD_D, 7.5),
    ])


def mouse_ear(sx):
    cx, cz = sx * (HEAD_W / 2 - 8.0), HEAD_Z1 + 4.5
    ear = Manifold.cylinder(4.4, 10.5, 10.5, center=True).rotate([90, 0, 0]).translate([cx, BODY_Y + 1.5, cz])
    inner = Manifold.cylinder(2.0, 7.3, 7.3, center=True).rotate([90, 0, 0]).translate([cx, BODY_Y + 1.5 - 2.4, cz + 0.6])
    return (ear - inner) - box(-60, 60, -60, 60, 0, HEAD_Z1 - 8.0)


def ear_pad(sx):
    x_in, x_out, z = sx * (HEAD_W / 2 - 1.5), sx * (HEAD_W / 2 + 3.2), HEAD_Z0 + 18.5
    pad = Manifold.batch_hull([cyl_x(6.4, 0.6, [x_in, BODY_Y, z]), cyl_x(6.4, 0.6, [x_out, BODY_Y, z]),
                               cyl_x(6.4, 0.6, [x_in, BODY_Y, z - 4.7])])
    return pad + cyl_x(4.4, 1.0, [sx * (HEAD_W / 2 + 3.6), BODY_Y, z])


EYE_Z, EYE_X, EYE_R = HEAD_Z0 + 22.5, 10.8, 7.2
NOSE_Z = HEAD_Z0 + 14.0


def face(h):
    parts = []
    for sx in (-1, 1):
        ex = sx * EYE_X
        h = h - cyl_y(EYE_R, 3, [ex, HF + 1.0, EYE_Z])
        parts.append(cyl_y(EYE_R + 1.2, 1.4, [ex, HF + 0.8, EYE_Z]) - cyl_y(EYE_R, 4, [ex, HF + 2, EYE_Z]))
        px, pz = ex - sx * 0.6, EYE_Z - 2.0                       # looking down at the cheese
        pupil = cyl_y(4.7, 1.9, [px, HF + 1.0, pz])
        pupil = pupil - cyl_y(1.5, 3, [px + 1.5, HF - 0.3, pz + 1.7]) - cyl_y(0.7, 3, [px - 1.5, HF - 0.3, pz - 1.6])
        parts.append(pupil)
        brow = cyl_y(9.8, 1.0, [ex, HF + 0.5, EYE_Z - 1.4]) - cyl_y(8.8, 2, [ex, HF + 1, EYE_Z - 1.4])
        parts.append(brow ^ box(ex - 4.8, ex + 4.8, -40, 40, EYE_Z + 6.6, 99))
    # Snout and button nose.
    parts.append(Manifold.sphere(5.4).scale([1.0, 0.55, 0.78]).translate([0, HF + 0.2, NOSE_Z - 0.8]))
    parts.append(sphere(2.3, [0, HF - 2.8, NOSE_Z + 0.8]))
    # Whiskers: raised lines fanning out on each cheek.
    for sx in (-1, 1):
        for dz, tilt in ((1.6, 2.2), (0.0, 0.0), (-1.6, -2.2)):
            parts.append(capsule([sx * 6.0, HF + 0.4, NOSE_Z - 0.6 + dz],
                                 [sx * 15.5, HF + 0.4, NOSE_Z - 0.6 + dz + tilt], 0.55))
    # Open, happy mouth: a recessed D-shaped smile with two buck teeth hanging from the top lip.
    mz = NOSE_Z - 6.0
    mouth = Manifold.batch_hull([cyl_y(1.0, 4, [-5.0, HF + 1.6, mz + 1.2]), cyl_y(1.0, 4, [5.0, HF + 1.6, mz + 1.2]),
                                 cyl_y(2.4, 4, [-2.4, HF + 1.6, mz - 1.3]), cyl_y(2.4, 4, [2.4, HF + 1.6, mz - 1.3])])
    h = h - (mouth ^ box(-9, 9, -60, 60, mz - 6, mz + 2.2))
    for sx in (-1, 1):
        parts.append(Manifold.cube([2.2, 1.6, 2.9]).translate([sx * 1.25 - 1.1, HF - 0.4, mz - 1.0]))
    return h, parts


# ---------- legs, feet, cheese, arms, tail ----------
LEG_R = 6.2
LEG_Z = LEG_R * K45                    # leg centre height: cut flat at 45 degrees on the bed
HIP_Y, KNEE_Y, FOOT_Y = BODY_Y - 8.0, BODY_Y - 25.0, BODY_Y - 29.5
LEG_X = 10.0


def legs_and_feet():
    parts = []
    for sx in (-1, 1):
        x = sx * LEG_X
        parts.append(on_bed(capsule([x, HIP_Y, LEG_Z], [x + sx * 0.8, KNEE_Y, LEG_Z], LEG_R)))
        parts.append(on_bed(sphere(LEG_R + 0.6, [x + sx * 0.8, KNEE_Y + 4.0, (LEG_R + 0.6) * K45])))   # ankle joint
        # Upright foot at the end of the leg: sole facing the viewer, with toe beans and a heel pad.
        fx = x + sx * 0.8
        foot = on_bed(rounded_box(fx, FOOT_Y, -3.0, 12.4, 6.6, 18.0, 3.0))
        sole = FOOT_Y - 3.3
        for dx, dz in ((-3.3, 11.6), (0.0, 12.6), (3.3, 11.6)):
            foot = foot + Manifold.sphere(1.6).scale([1, 0.55, 1]).translate([fx + dx, sole, dz])
        foot = foot + Manifold.sphere(3.2).scale([1, 0.45, 0.85]).translate([fx, sole, 6.4])
        parts.append(foot)
    return parts


CHEESE_Y0, CHEESE_Y1 = BODY_Y - 25.0, None      # front face of the cheese; back is pushed into the belly


def cheese():
    """A thick cheese wedge standing on her lap: triangular face toward the viewer, with holes."""
    z0 = LEG_Z + LEG_R - 1.2                    # sits on the tops of the thighs
    z1 = z0 + 10.2
    yf = CHEESE_Y0
    yb = body_front_y(z0) + 2.0                 # back pushed into the belly
    tri = [(-8.6, z0), (8.6, z0), (3.4, z1)]
    pts = [sphere(0.7, [x, y, z]) for (x, z) in tri for y in (yf, yb)]
    w = Manifold.batch_hull(pts)
    lap = Manifold.batch_hull([sphere(0.6, [x, y, z]) for x in (-8.0, 8.0) for y in (yf + 1.5, yb) for z in (0.6, z0 + 0.6)])
    w = w + lap
    for hx, hz, hr in ((-3.8, z0 + 3.0, 1.6), (2.8, z0 + 5.0, 1.8), (2.0, z0 + 7.6, 1.0), (5.4, z0 + 1.8, 0.9)):
        w = w - sphere(hr, [hx, yf - 0.4, hz])
    return w, z0, z1


def arms(cheese_z0):
    """Shoulder at the side, upper arm hugging the body, forearm resting on the thigh, hand on the cheese."""
    parts = []
    hand_z = cheese_z0 + 3.6
    for sx in (-1, 1):
        sh = [sx * 18.2, BODY_Y - 2.0, BODY_TOP - 6.5]
        el = [sx * 17.6, BODY_Y - 11.0, 15.6]
        hand = [sx * 9.4, BODY_Y - 19.0, hand_z]
        anchor_side = sx * 14.0
        # Shoulder ball with a 45 degree fillet into the body side.
        parts.append(Manifold.batch_hull([sphere(3.8, sh), sphere(0.8, [anchor_side, sh[1], sh[2] - 5.0])]))
        # Upper arm: braced back into the body.
        parts.append(braced(sh, el, 3.2, BODY_Y - 2.0))
        parts.append(Manifold.batch_hull([sphere(3.7, el), sphere(0.6, [el[0], body_front_y(el[2]) + 3.0, el[2] - 5.0])]))
        # Forearm toward the cheese, braced down onto the thigh below it.
        fore = [sphere(3.1, el), sphere(3.3, hand)]
        for p in (el, hand):
            fore.append(sphere(0.5, [p[0], p[1], LEG_Z + LEG_R - 1.0]))
        parts.append(Manifold.batch_hull(fore))
        # Hand: a mitt hugging the side of the cheese, with three finger bumps on top.
        parts.append(Manifold.sphere(4.0).scale([0.85, 1.0, 1.0]).translate(hand))
        for k, dy in enumerate((-2.6, 0.0, 2.6)):
            parts.append(sphere(1.5, [hand[0] - sx * 2.6, hand[1] + dy, hand[2] + 2.6 - abs(dy) * 0.25]))
    return parts


def tail():
    """Segmented tail lying on the bed, curling around her right side toward the front."""
    pts = [(-4.0, BODY_Y + 15.0), (-14.0, BODY_Y + 17.0), (-22.0, BODY_Y + 11.0), (-24.5, BODY_Y + 1.0),
           (-23.0, BODY_Y - 9.0), (-19.5, BODY_Y - 15.5)]
    r = 2.7
    parts = [on_bed(capsule([a[0], a[1], r * K45], [b[0], b[1], r * K45], r)) for a, b in zip(pts[:-1], pts[1:])]
    for a, b in zip(pts[:-1], pts[1:]):
        for t in (0.33, 0.66):
            parts.append(on_bed(sphere(r + 0.55, [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, r * K45])))
    parts.append(on_bed(sphere(r + 0.2, [pts[-1][0], pts[-1][1], r * K45])))
    return parts


def build():
    h = head()
    h, face_parts = face(h)
    c, cz0, _ = cheese()
    parts = [body(), h, mouse_ear(-1), mouse_ear(1), ear_pad(-1), ear_pad(1), c] + face_parts
    parts += legs_and_feet() + arms(cz0) + tail()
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
    stl = OUT / "mini_mew_sitting.stl"
    tm.export(stl)
    ext = tm.bounds[1] - tm.bounds[0]
    print(f"scale {scale}: {ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f} mm")
    print(f"watertight={tm.is_watertight} volume={tm.volume/1000:.1f} cm3 triangles={len(tm.faces)}")


if __name__ == "__main__":
    main()
