"""
The Gablaxy crew as recipes: one shared Melvin body with swappable faces, arms, antennae and extras.

Each bot is one line in CREW at the bottom. Melvin and Marvella rebuild exactly as the printed ones.
Regular bots keep Melvin's boots, head and antenna spots, so the saucer, the shuttle and the mecha
helmet fit them all (except Melvin Pro, whose headphone band covers the antenna slots).
Units are millimetres; Z is up, feet at Z=0. Every overhang is kept at 45 degrees or less,
so each bot prints upright without supports.

Scale: the model is drawn full size (Melvin 91.4 mm tall), but every STL is written at print size:
regular bots at 85% (77.7 mm tall), Mk. II at half that, Mega Melvin at twice. Load every file at 100%. Above 2.5x Mega no longer fits the MK4S and is split at the neck with pegs.

Run:  python3 crew.py [name ...]      (no names = the whole crew)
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


# ---------- helpers (same as melvin.py) ----------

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


def cyl_y(r, length, c, seg=0):
    return Manifold.cylinder(length, r, r, seg).rotate([90, 0, 0]).translate(c)


def cyl_x(r, length, c, seg=0, spin=0):
    return Manifold.cylinder(length, r, r, seg, center=True).rotate([0, 90, 0]).rotate([spin, 0, 0]).translate(c)


def front_shape(cs, cx, cz, y_face, depth):
    """Extrude a 2D shape so it sticks out of a front-facing (-Y) surface at y_face."""
    (x0, y0, x1, y1) = cs.bounds()
    cs = cs.translate([-(x0 + x1) / 2, -(y0 + y1) / 2])
    return cs.extrude(depth + 0.6).rotate([90, 0, 0]).translate([cx, y_face + 0.6, cz])


def text_on_front(text, size, cx, cz, y_face, depth):
    path = TextPath((0, 0), text, size=size, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    polys = [p for p in path.to_polygons() if len(p) >= 3]
    cs = CrossSection([np.asarray(p, dtype=float) for p in polys], fillrule=FillRule.EvenOdd)
    return front_shape(cs, cx, cz, y_face, depth)


def heart(size):
    t = np.linspace(0, 2 * math.pi, 120, endpoint=False)
    x = 16 * np.sin(t) ** 3
    y = 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)
    pts = np.stack([x, y], 1) * (size / 32)
    return CrossSection([pts], fillrule=FillRule.EvenOdd)


def wedge(part, dy, dz):
    """Fill under a convex part that sticks out of a front face: hull it with a copy pushed back and down."""
    return Manifold.batch_hull([part, part.translate([0, dy, -dz])]) if BIG else part


def union(parts):
    m = parts[0]
    for p in parts[1:]:
        m = m + p
    return m


# ---------- shared body ----------

FOOT_W, FOOT_D, FOOT_H = 14, 20, 6
LEG_X, LEG_R, LEG_TOP = 9, 5, 16
BODY_W, BODY_D, BODY_Z0, BODY_Z1 = 34, 26, 16, 42
HEAD_W, HEAD_D, HEAD_Z0, HEAD_Z1 = 46, 36, 42, 78
HEAD_FRONT = -HEAD_D / 2
BODY_FRONT = -BODY_D / 2
EYE_Z = HEAD_Z0 + 24
EYE_X = 10.5
SPIN = 30
BIG = False   # set for Mega Melvin: 45-degree wedges under everything that sticks out
TINY = False  # set for Mk. II: thicker rims and brows so small details still print  # hex pods: turned so a corner points down (no flat ceiling)


def feet_and_legs():
    parts = []
    for sx in (-1, 1):
        parts.append(rounded_box(sx * LEG_X, -1.5, -3, FOOT_W, FOOT_D, FOOT_H + 3, 2.5) ^ box(-60, 60, -60, 60, 0, 99))
        parts.append(Manifold.cylinder(LEG_TOP - FOOT_H + 1, LEG_R, LEG_R).translate([sx * LEG_X, 0, FOOT_H - 0.5]))
    return parts


def body(name, sub=None, screen=False, text_size=None):
    lo = slab(0, 0, BODY_Z0, 2 * (LEG_X + LEG_R), 2 * LEG_R, 4.9)
    b = Manifold.batch_hull([lo, slab(0, 0, BODY_Z0 + 8, BODY_W, BODY_D, 5), slab(0, 0, BODY_Z1, BODY_W, BODY_D, 5)])
    b = b - rounded_box(0, BODY_FRONT - 1, 24.5, 30, 2.6, 13, 1.2)
    if screen:
        # Melvin Pro: a raised screen bezel inside the panel, the name engraved into it.
        bezel = rounded_box(0, BODY_FRONT + 0.2, 25.5, 27, 2.0, 11, 1.0)
        b = b + bezel
        b = b - text_on_front(name, 3.6, 0, 31, BODY_FRONT - 0.8, 1.0).translate([0, 1.0, 0])
        return b
    size = text_size or min(6.6, 34.0 / max(len(name), 1))
    depth = 0.6 if BIG else 1.3
    if sub:
        b = b + text_on_front(name, size, 0, 32.6, BODY_FRONT + 0.8, depth)
        b = b + text_on_front(sub, 3.3, 0, 27.4, BODY_FRONT + 0.8, depth)
    else:
        b = b + text_on_front(name, size, 0, 31, BODY_FRONT + 0.8, depth)
    return b


def arms(pose="down", armour=False):
    parts = []
    for sx in (-1, 1):
        x = sx * (BODY_W / 2 + 3.2)
        parts.append(sphere(5, [x, 0, BODY_Z1 - 5]))
        if pose == "up":
            # Waving: the arm rises outward at 47 degrees, steep enough to print without supports.
            hx, hz = sx * 31.5, BODY_Z1 + 7
            parts.append(Manifold.batch_hull([sphere(3.8, [x, 0, BODY_Z1 - 5]), sphere(3.8, [hx, -0.5, hz - 3])]))
            parts.append(sphere(4.4, [hx, -0.5, hz]))
            for dx in (-1.8, 1.8):
                parts.append(sphere(1.6, [hx + dx, -0.5, hz + 3.4]))
            continue
        r = 5.0 if armour else 3.8
        if armour:   # the thicker armoured arm narrows to the hand at its bottom, so it does not start on air
            parts.append(Manifold.batch_hull([Manifold.cylinder(0.01, 4.2, 4.2).translate([x, 0, BODY_Z1 - 19]),
                                              Manifold.cylinder(13, r, r).translate([x, 0, BODY_Z1 - 18])]))
        else:
            parts.append(Manifold.cylinder(14, r, r).translate([x, 0, BODY_Z1 - 19]))
        hand = sphere(4.4, [x, -0.5, BODY_Z1 - 20])
        anchor = sphere(4.4, [sx * (BODY_W / 2 - 4), -0.5, BODY_Z1 - 20 - (abs(x) - (BODY_W / 2 - 4))])
        tip = [sphere(0.3, [x, -0.5, BODY_Z1 - 20 - 4.4 * 1.42])] if BIG else []
        parts.append(Manifold.batch_hull([hand, anchor] + tip))
        for dz in (-1.8, 1.8):
            parts.append(sphere(1.6, [x + sx * 3.4, -2.2, BODY_Z1 - 20 + dz]))
        if armour:
            # Shoulder pads: wider at the top, 45-degree chamfer underneath.
            pad = Manifold.batch_hull([
                slab(x + sx * 0.5, 0, BODY_Z1 - 14, 4, 6, 1.5),
                slab(x + sx * 1.5, 0, BODY_Z1 - 6, 15, 20, 4),
                rounded_box(x + sx * 1.5, 0, BODY_Z1 - 6, 15, 20, 9, 4),
            ])
            parts.append(pad)
            for dz in (-1, 3):
                parts.append(sphere(1.2, [x + sx * 1.5, -10.2, BODY_Z1 + dz - 1]))
    return parts


def head_shell():
    lo = slab(0, 0, HEAD_Z0, BODY_W - 2, BODY_D - 2, 5)
    return Manifold.batch_hull([lo, slab(0, 0, HEAD_Z0 + 6, HEAD_W, HEAD_D, 8),
                                rounded_box(0, 0, HEAD_Z0 + 6, HEAD_W, HEAD_D, HEAD_Z1 - HEAD_Z0 - 6, 8)])


# ---------- faces ----------
# Each eye style returns (parts to add, cuts to engrave into the head).

def eye_base(ex, pupil_r=3.0, pupil_dz=-2.2, white_r=6.6, rim_r=8.2, ez=None):
    f = HEAD_FRONT
    EYE_Z = globals()["EYE_Z"] if ez is None else ez
    if TINY:
        rim_r, white_r = rim_r + 0.6, white_r - 0.2
    if BIG:
        # One solid lens with a 45-degree wedge under it, then the white recessed back in.
        lens = wedge(cyl_y(rim_r, 2.6, [ex, f + 1.0, EYE_Z]), 2.6, 2.6)
        add = [lens - cyl_y(white_r, 3.0, [ex, f - 0.2, EYE_Z])]
    else:
        add = [cyl_y(rim_r, 2.6, [ex, f + 1.0, EYE_Z]) - cyl_y(white_r, 4, [ex, f - 0.4, EYE_Z]),
               cyl_y(white_r, 1.2, [ex, f + 1.0, EYE_Z])]
    if pupil_r:
        add.append(cyl_y(pupil_r, 2.1, [ex, f + 1.0, EYE_Z + pupil_dz]))
    return add


def lid(ex, tilt, cut_dz, keep="above", ez=None):
    """Eyelid: a disc over the eye, cut along a tilted line. keep='above' is a lid from the top."""
    f = HEAD_FRONT
    ez = EYE_Z if ez is None else ez
    disc = cyl_y(7.6, 2.9, [ex, f + 1.0, ez])
    z0, z1 = (-20, 0) if keep == "above" else (0, 20)
    cutter = box(-20, 20, -10, 10, z0, z1).rotate([0, tilt, 0]).translate([ex, f, ez + cut_dz])
    return wedge(disc - cutter, 2.9, 2.9)


def brow(ex, angle, dz, length=6.5, back=0.6):
    """back: how far the brow reaches into the head, so it stays joined where the top edge curves away."""
    h = 1.3 if TINY else 0.9
    b = box(-length, length, -1.6, back, -h, h).rotate([0, angle, 0]).translate([ex, HEAD_FRONT, EYE_Z + dz])
    return wedge(b, 2.2, 2.2)


def eyes(style):
    add, cut = [], []
    for sx in (-1, 1):
        ex = sx * EYE_X
        if style == "droopy":            # Melvin: heavy sad lids, looking down
            tilt = -sx * 18
            add += eye_base(ex) + [lid(ex, tilt, -0.8), brow(ex, -tilt * 0.9, 9.4)]
        elif style == "droopier":        # Mk. II: even heavier lids, brows sliding off
            tilt = -sx * 24
            add += eye_base(ex, pupil_dz=-3.0) + [lid(ex, tilt, -2.2), brow(ex, -tilt * 0.9, 9.0)]
        elif style == "worried":         # Mindi: wide open, tiny pupils, steep brows pulled up in the middle
            # Her eyes sit 2 mm lower so the steep brows clear the eye rims (0.5 mm gap) under the top edge.
            add += eye_base(ex, pupil_r=2.4, pupil_dz=0, ez=EYE_Z - 2) + [brow(ex, sx * 30, 9.0, 4.0, back=4)]
        elif style == "angry":           # Murt: lids slammed down toward the nose, V brows
            # His eyes sit 2 mm lower so the brows clear the eye rims (about 1 mm gap) under the top edge.
            tilt, ez = -sx * 26, EYE_Z - 2
            add += eye_base(ex, pupil_r=2.8, pupil_dz=-1.0, ez=ez) + [lid(ex, tilt, 1.2, ez=ez), brow(ex, -sx * 24, 9.0, 5.5, back=4)]
        elif style == "sleepy":          # Zed: lids almost shut, flat relaxed brows
            add += eye_base(ex, pupil_r=2.6, pupil_dz=-4.0) + [lid(ex, 0, -2.6), brow(ex, -sx * 6, 9.6, 6.0, back=4)]
        elif style == "hearts":          # Luma: raised hearts on the eye whites
            add += eye_base(ex, pupil_r=0)
            add.append(front_shape(heart(11.0), ex, EYE_Z, HEAD_FRONT + 0.2, 1.6))
        elif style == "glow":            # Mega Melvin: big round lenses with heavy brows
            add += eye_base(ex, pupil_r=4.2, pupil_dz=0) + [lid(ex, -sx * 14, 3.2), brow(ex, sx * 12, 9.0, 6.5)]
        elif style == "happy":           # Marvella: closed ^ ^ eyes, engraved
            ez = HEAD_Z0 + 22
            ring = cyl_y(6.4, 4, [ex, HEAD_FRONT + 2, ez]) - cyl_y(4.8, 6, [ex, HEAD_FRONT + 3, ez])
            cut.append(ring ^ box(ex - 8, ex + 8, HEAD_FRONT - 3, HEAD_FRONT + 1.4, ez + 0.6, ez + 10))
    return add, cut


def mouth(style):
    add, cut = [], []
    f = HEAD_FRONT
    if style in ("frown", "small_frown"):
        r, w = (7.4, 1.5) if style == "frown" else (5.6, 1.4)
        z = HEAD_Z0 + 4 if style == "frown" else HEAD_Z0 + 6
        ring = cyl_y(r, 4, [0, f + 2, z]) - cyl_y(r - w, 6, [0, f + 3, z])
        cut.append(ring ^ box(-6, 6, f - 3, f + (0.8 if BIG else 1.6), z + r - 3.6, z + 12))
    elif style == "smile":
        z = HEAD_Z0 + 18
        ring = cyl_y(5.4, 4, [0, f + 2, z]) - cyl_y(4.0, 6, [0, f + 3, z])
        cut.append(ring ^ box(-7, 7, f - 3, f + 1.4, z - 10, z - 0.6))
    elif style == "teeth":               # Murt: gritted teeth, engraved with the teeth left standing
        z = HEAD_Z0 + 10                 # 3 mm lower, clear of his lowered eye rims
        cut.append(rounded_box(0, f, z - 3.5, 17, 3.0, 7, 1.2))
        add.append(box(-8.9, 8.9, f - 0.2, f + 2.0, z - 0.5, z + 0.5))
        for x in (-4.5, 0, 4.5):
            add.append(box(x - 0.6, x + 0.6, f - 0.2, f + 2.0, z - 3.2, z + 3.2))
    elif style == "o":                   # Zed: a small sleepy "o"
        z = HEAD_Z0 + 13
        cut.append(cyl_y(2.8, 4, [0, f + 2, z]) - cyl_y(1.4, 6, [0, f + 3, z]))
    return add, cut


def cheeks():
    return [cyl_y(3.2, 1.0, [sx * 14.5, HEAD_FRONT + 0.3, HEAD_Z0 + 16.5]) for sx in (-1, 1)]


def ears(style="disc"):
    parts = []
    for sx in (-1, 1):
        if style == "headphones":        # Melvin Pro
            parts.append(cyl_x(9.5, 5.0, [sx * (HEAD_W / 2 + 2.3), 0, HEAD_Z0 + 20]))
            parts.append(cyl_x(6.0, 2.2, [sx * (HEAD_W / 2 + 5.4), 0, HEAD_Z0 + 20]))
            parts.append(box(sx * 22 - 2, sx * 22 + 2, -3.5, 3.5, HEAD_Z0 + 20, HEAD_Z1 + 3).translate([sx * 2.6, 0, 0]))
        elif style == "pods":            # Mega Melvin: hexagonal sensor pods
            pod = cyl_x(9.5, 5.0, [sx * (HEAD_W / 2 + 2.3), 0, HEAD_Z0 + 20], seg=6, spin=SPIN)
            hub = cyl_x(5.0, 2.4, [sx * (HEAD_W / 2 + 5.4), 0, HEAD_Z0 + 20], seg=6, spin=SPIN)
            if BIG:
                pod = Manifold.batch_hull([pod, pod.translate([-sx * 5, 0, -5])])
                hub = Manifold.batch_hull([hub, hub.translate([-sx * 2.4, 0, -2.4])])
            parts += [pod, hub]
        else:
            parts.append(cyl_x(8, 3.6, [sx * (HEAD_W / 2 + 1.4), 0, HEAD_Z0 + 20]))
            parts.append(cyl_x(4.5, 2.4, [sx * (HEAD_W / 2 + 3.6), 0, HEAD_Z0 + 20]))
    if style == "headphones":
        parts.append(rounded_box(0, 0, HEAD_Z1 - 5, 2 * 26.2, 6, 7, 2.5))
    return parts


def antennae(style="pair"):
    parts = []
    spots = [0] if style == "single" else [-1, 1]
    for sx in spots:
        x = sx * 11
        parts.append(Manifold.cylinder(1.6, 3.8, 3.8).translate([x, 2, HEAD_Z1 - 1.2]))
        h = 13 if style == "single" else 11
        parts.append(Manifold.cylinder(h, 2.1, 2.1).translate([x, 2, HEAD_Z1 - 2]))
        ball = sphere(3.4, [x, 2, HEAD_Z1 - 2 + h + 1])
        if BIG:  # teardrop: a 45-degree cone under the ball
            ball = Manifold.batch_hull([ball, Manifold.cylinder(0.01, 2.1, 2.1).translate([x, 2, HEAD_Z1 - 2 + h + 1 - 3.4 * 1.42 + 0.6])])
        parts.append(ball)
    return parts


# ---------- Mega Melvin armour ----------
# Every piece grows outward at 45 degrees or less from below, or stands up from a surface,
# so the whole suit prints in one go with no supports.

def ring(r_in, r_out, z0, z1, x=0, y=0):
    """Armour band around a vertical limb: 45-degree chamfer underneath, flat on top."""
    return Manifold.batch_hull([
        Manifold.cylinder(0.01, r_in, r_in).translate([x, y, z0]),
        Manifold.cylinder(0.01, r_out, r_out).translate([x, y, z0 + (r_out - r_in)]),
        Manifold.cylinder(0.01, r_out, r_out).translate([x, y, z1]),
    ])


def armour():
    parts = []
    # Shin guards and forearm bracers.
    for sx in (-1, 1):
        parts.append(ring(LEG_R, LEG_R + 1.8, 7.0, 14.0, sx * LEG_X))
        parts.append(ring(5.0, 6.3, 25.5, 32.0, sx * (BODY_W / 2 + 3.2)))
    # Belt: a sloped skirt around the waist, with a buckle.
    parts.append(Manifold.batch_hull([slab(0, 0, 19.0, 29.0, 16.0, 4.5),
                                      slab(0, 0, 24.0, BODY_W + 1.6, BODY_D + 1.6, 5.8),
                                      slab(0, 0, 24.4, BODY_W + 1.6, BODY_D + 1.6, 5.8)]))
    # (the buckle sits on top of the belt: hanging off its sloped front it would start in mid-air)
    parts.append(box(-4, 4, BODY_FRONT - 0.8, BODY_FRONT + 1, 24.3, 25.6))
    # Rivets at the chest panel corners.
    for sx in (-1, 1):
        for z in (26.3, 35.7):
            parts.append(sphere(1.0, [sx * 13.3, BODY_FRONT + 0.1, z]))
    # Backpack with two thruster nozzles recessed into its underside (cones hanging below it would start in mid-air).
    pack = Manifold.batch_hull([slab(0, BODY_D / 2 - 1, 24.5, 22, 2, 0.9),
                                      slab(0, BODY_D / 2 + 4, 31, 24, 8, 2),
                                      rounded_box(0, BODY_D / 2 + 4, 31, 24, 8, 11, 2)])
    for sx in (-1, 1):
        # a cone-shaped exhaust opening up into the pack: its walls lean 35 deg, so it needs no support
        pack = pack - Manifold.cylinder(4.0, 2.6, 0.3).translate([sx * 6, BODY_D / 2 + 4.0, 24.5])
        parts.append(Manifold.cylinder(1.0, 1.0, 1.0).translate([sx * 6, BODY_D / 2 + 5, 41]))
    parts.append(pack)
    # Head crest: a fin standing on top of the head, between the antennae.
    parts.append(Manifold.batch_hull([rounded_box(0, 1, HEAD_Z1 - 3, 3.2, 20, 7.5, 1.5),
                                      rounded_box(0, 4, HEAD_Z1 - 3, 3.2, 12, 10, 1.5)]))
    # Shoulder spikes: short cones standing on top of the pads.
    for sx in (-1, 1):
        for y in (-5, 0, 5):
            px = sx * (BODY_W / 2 + 4.7)
            parts.append(Manifold.cylinder(3.0, 1.8, 0.5).translate([px, y, BODY_Z1 + 2.8]))
    return parts


# ---------- recipes ----------

CREW = {
    "melvin":   dict(name="MELVIN",   eyes="droopy",   mouth="frown"),
    "marvella": dict(name="MARVELLA", eyes="happy",    mouth="smile", cheeks=True),
    "mk2":      dict(name="II", text_size=11, eyes="droopier", mouth="frown", antennae="single", size="tiny"),
    "mindi":    dict(name="MINDI",    eyes="worried",  mouth="small_frown"),
    "murt":     dict(name="MURT",     eyes="angry",    mouth="teeth"),
    "zed":      dict(name="ZED",      eyes="sleepy",   mouth="o"),
    "luma":     dict(name="LUMA",     eyes="hearts",   mouth="smile", cheeks=True, arms="up"),
    "pro":      dict(name="MELVIN PRO", eyes="droopy", mouth="frown", ears="headphones", screen=True),
    "mega":     dict(name="MEGA",     sub="MELVIN", eyes="glow", mouth="frown", ears="pods", armour=True, size="mega"),
}


def build(r):
    global BIG, TINY
    BIG, TINY = r.get("size") == "mega", r.get("size") == "tiny"
    parts = feet_and_legs()
    parts.append(body(r["name"], r.get("sub"), r.get("screen", False), r.get("text_size")))
    parts += arms(r.get("arms", "down"), r.get("armour", False))
    parts.append(Manifold.cylinder(4, 8, 8).translate([0, 0, BODY_Z1 - 1]))  # neck collar
    head = head_shell()
    e_add, e_cut = eyes(r["eyes"])
    m_add, m_cut = mouth(r["mouth"])
    for c in e_cut + m_cut:
        head = head - c
    parts.append(head)
    parts += e_add + m_add
    if r.get("cheeks"):
        parts += cheeks()
    parts += ears(r.get("ears", "disc"))
    parts += antennae(r.get("antennae", "pair"))
    if r.get("armour"):
        parts += armour()
    # Drop zero-volume slivers left where curved cuts meet (they are numerical dust, not parts).
    return union([p for p in union(parts).decompose() if p.volume() > 1.0])


# Print scale, relative to the full-size model. Regular bots print at 85% (scale it in the slicer).
# Mk. II and Mega Melvin are written at their final size: print them at 100%.
PRINT_SCALE = {"mk2": 0.85 * 0.5, "mega": 0.85 * 2}   # everything else: 0.85
FILES = {"mk2": "mk2_tiny", "mega": "mega_melvin"}
NECK_CUT = 45.5      # above 2.5x Mega no longer fits the MK4S, so he splits at the neck with pegs
PEG_R, PEG_H, PEG_GAP = 8.0, 10.0, 0.10   # print mm; 0.10 mm matched the boot fit test


def report(label, m):
    import trimesh

    mesh = m.to_mesh()
    tm = trimesh.Trimesh(vertices=mesh.vert_properties[:, :3], faces=mesh.tri_verts, process=True)
    tm.apply_translation([0, 0, -tm.bounds[0][2]])
    tm.export(OUT / f"{label}.stl")
    ext = tm.bounds[1] - tm.bounds[0]
    n, c, a = tm.face_normals, tm.triangles_center, tm.area_faces
    bad = (n[:, 2] < -math.sin(math.radians(55))) & (c[:, 2] > 0.3)
    print(f"{label:18s} {ext[0]:6.1f} x {ext[1]:6.1f} x {ext[2]:6.1f} mm  bodies={len(m.decompose())}  "
          f"watertight={tm.is_watertight}  vol={tm.volume/1000:7.1f} cm3  overhang={a[bad].sum():7.1f} mm2")
    return tm


def peg(x, z):
    body = Manifold.cylinder(PEG_H - 1, PEG_R, PEG_R).translate([x, 0, z])
    top = Manifold.cylinder(0.01, PEG_R - 1, PEG_R - 1).translate([x, 0, z + PEG_H])
    return Manifold.batch_hull([body, top])


def socket(x, z):
    r = PEG_R + PEG_GAP
    hole = Manifold.cylinder(PEG_H + 0.6, r, r).translate([x, 0, z - 0.01])
    cone = Manifold.cylinder(r, r, 0.01).translate([x, 0, z + PEG_H + 0.59])   # 45-degree roof, no bridge
    return hole + cone


def export(key):
    m = build(CREW[key])
    k = PRINT_SCALE.get(key, 0.85)
    m = m.scale([k, k, k])
    if key != "mega" or k < 2.5:
        return report(FILES.get(key, key), m)
    zc = NECK_CUT * k
    below = box(-500, 500, -500, 500, -1, zc)
    body, head = m ^ below, m - below
    for x in (-22, 22):
        body = body + peg(x, zc - 0.5)
        head = head - socket(x, zc)
    report("mega_melvin_body", body)
    report("mega_melvin_head", head)


if __name__ == "__main__":
    for k in sys.argv[1:] or CREW:
        export(k)
