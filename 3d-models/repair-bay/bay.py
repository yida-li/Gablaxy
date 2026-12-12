"""Gablaxy Repair Bay R-1: a workshop bay where a crew bot lies on a repair table while two tool arms
(a drill and a gripper) lean over him. Tool wall, toolbox, oil can, a spare gear and a wrench.
Print size in mm (print at 100%). Flat bottom, no supports: the base narrows going up, walls are
vertical, and the arms rise at 45 deg. Fits the regular bots at 85 %."""
from pathlib import Path
import numpy as np
from manifold3d import Manifold, CrossSection, FillRule
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

OUT = Path(__file__).parent
BASE_W, BASE_L = 104.0, 120.0
BASE = 5.0            # platform height
TABLE_W, TABLE_L = 58.0, 86.0
TABLE = 18.0          # table top, where the bot lies
WALL_Y, WALL_T, WALL_H = 50.0, 6.0, 76.0
ARM_X, POST_TOP, ARM_REACH = 45.0, 36.0, 21.0


def rounded_rect(w, d, r):
    return CrossSection.square([w - 2 * r, d - 2 * r], center=True).offset(r, circular_segments=48)


def slab(cs, z0, z1):
    return cs.extrude(z1 - z0).translate([0, 0, z0])


def frustum_cs(cs0, z0, cs1, z1):
    return Manifold.batch_hull([slab(cs0, z0, z0 + 0.01), slab(cs1, z1 - 0.01, z1)])


def text_cs(text, size):
    path = TextPath((0, 0), text, size=size, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    cs = CrossSection([np.asarray(p, float) for p in path.to_polygons() if len(p) >= 3], fillrule=FillRule.EvenOdd)
    x0, y0, x1, y1 = cs.bounds()
    return cs.translate([-(x0 + x1) / 2, -(y0 + y1) / 2])


def on_top(cs, cx, cy, z_top, depth):
    return cs.extrude(depth + 1).translate([cx, cy, z_top - depth])


def on_front(cs, cx, y_face, cz, depth):
    """Cut a 2D shape into a face looking toward -Y (x right, y up as seen from the front)."""
    return cs.extrude(depth + 1).translate([0, 0, -depth]).rotate([90, 0, 0]).translate([cx, y_face, cz])


def octagon(r, cx, cy, z0, z1, r_top=None):
    return Manifold.cylinder(z1 - z0, r, r if r_top is None else r_top, 8).rotate([0, 0, 22.5]).translate([cx, cy, z0])


def bar(x0, y0, x1, y1, w):
    """A 2D bar from (x0, y0) to (x1, y1)."""
    a = np.arctan2(y1 - y0, x1 - x0)
    n = np.array([-np.sin(a), np.cos(a)]) * w / 2
    p0, p1 = np.array([x0, y0]), np.array([x1, y1])
    return CrossSection([np.array([p0 - n, p1 - n, p1 + n, p0 + n])])


def circle(r, x, y):
    return CrossSection.circle(r, 32).translate([x, y])


def wrench_cs(length, s=1.0):
    """A flat open-end wrench along +y, centred on (0, 0)."""
    h = length / 2
    shape = bar(0, -h + 4 * s, 0, h - 4 * s, 3.2 * s) + circle(4.2 * s, 0, h - 3 * s) + circle(3.4 * s, 0, -h + 3 * s)
    shape = shape - CrossSection.square([2.6 * s, 4 * s], center=True).translate([0, h - 1.2 * s]) - circle(1.6 * s, 0, -h + 3 * s)
    return shape


def hammer_cs(length):
    h = length / 2
    return bar(0, -h, 0, h - 3, 2.6) + CrossSection.square([12, 5], center=True).translate([0, h - 2.5])


def screwdriver_cs(length):
    h = length / 2
    handle = CrossSection.square([5, length * 0.42], center=True).translate([0, -h + length * 0.21]).offset(0.8, circular_segments=16)
    shaft = bar(0, -h + length * 0.42, 0, h - 2, 1.6)
    tip = CrossSection([np.array([[-1.4, h - 2.5], [1.4, h - 2.5], [0.5, h], [-0.5, h]])])
    return handle + shaft + tip


def gear_cs(r, teeth, tooth):
    g = CrossSection.circle(r, 48)
    for i in range(teeth):
        a = 360 / teeth * i
        g = g + CrossSection.square([tooth, tooth * 1.4], center=True).translate([0, r + tooth * 0.4]).rotate(a)
    return g - CrossSection.circle(r * 0.35, 24)


def arm(sx, tool):
    """A post beside the table, then a 45 deg arm reaching in over it, ending in a tool."""
    x0 = sx * ARM_X
    m = octagon(6.2, x0, 0, BASE - 0.01, POST_TOP + 2)
    m = m + octagon(7.6, x0, 0, BASE - 0.01, BASE + 4, 6.2)                  # foot, narrowing up
    x1, z1 = x0 - sx * ARM_REACH, POST_TOP + ARM_REACH
    c0 = Manifold.cube([8, 8, 8], center=True).translate([x0, 0, POST_TOP])
    c1 = Manifold.cube([8, 8, 8], center=True).translate([x1, 0, z1])
    m = m + Manifold.batch_hull([c0, c1])
    m = m + Manifold.cylinder(10, 4.6, 4.6, 8).rotate([0, 0, 22.5]).rotate([90, 0, 0]).translate([x0, 5, POST_TOP])   # elbow joint
    d = np.array([-sx, 0, 1]) / np.sqrt(2)          # arm direction: inward and up
    tip0 = np.array([x1, 0, z1])
    ang = -45 * sx                                  # cylinders along +z, tilted to point along d
    if tool == "drill":
        m = m + Manifold.cylinder(6, 4.8, 4.8, 8).rotate([0, 0, 22.5]).rotate([0, ang, 0]).translate(tip0.tolist())
        m = m + Manifold.cylinder(14, 2.2, 0.5, 8).rotate([0, ang, 0]).translate((tip0 + d * 6).tolist())
    else:   # gripper: a wrist and two fingers
        m = m + Manifold.cylinder(5, 4.8, 4.0, 8).rotate([0, 0, 22.5]).rotate([0, ang, 0]).translate(tip0.tolist())
        for sy in (-1, 1):
            f = Manifold.cylinder(10, 1.6, 1.2, 8).rotate([sy * 18, 0, 0]).rotate([0, ang, 0])
            m = m + f.translate((tip0 + d * 4.5 + np.array([0, sy * 1.6, 0])).tolist())
    return m


def build():
    body = frustum_cs(rounded_rect(BASE_W + 6, BASE_L + 6, 12), 0, rounded_rect(BASE_W, BASE_L, 9), BASE)
    # hazard stripes on the platform's front edge
    for x in np.arange(-44, 45, 8):
        body = body - on_top(bar(x - 2, -BASE_L / 2 + 1, x + 2, -BASE_L / 2 + 6, 2.4), 0, 0, BASE, 0.6)

    # ---- the repair table, with a shallow tray and a head mark
    body = body + slab(rounded_rect(TABLE_W, TABLE_L, 6), BASE - 0.01, TABLE)
    body = body - on_top(rounded_rect(TABLE_W - 6, TABLE_L - 6, 4) - rounded_rect(TABLE_W - 8, TABLE_L - 8, 3), 0, 0, TABLE, 0.6)
    # a recessed panel on the table's front face
    body = body - on_front(rounded_rect(TABLE_W - 14, 7, 2), 0, -TABLE_L / 2, (BASE + TABLE) / 2, 0.8)

    # ---- tool wall behind the head end
    wall = Manifold.cube([BASE_W - 6, WALL_T, WALL_H]).translate([-(BASE_W - 6) / 2, WALL_Y, BASE - 0.01])
    body = body + wall
    f = WALL_Y
    body = body - on_front(text_cs("REPAIR BAY", 7), 0, f, BASE + WALL_H - 8, 0.8)
    body = body - on_front(wrench_cs(34), -36, f, 50, 0.9)
    body = body - on_front(hammer_cs(32), -22, f, 50, 0.9)
    body = body - on_front(screwdriver_cs(30), 22, f, 50, 0.9)
    body = body - on_front(wrench_cs(26, 0.8), 36, f, 48, 0.9)
    body = body - on_front(bar(-7, 0, 7, 0, 4) + bar(0, -7, 0, 7, 4), 0, f, 52, 0.9)          # a repair cross
    # pegboard holes: diamonds (no flat ceiling)
    peg = Manifold.hull_points([(0, 0.0, 1.4), (0, 0.0, -1.4), (1.0, 0.0, 0), (-1.0, 0.0, 0), (0, 1.5, 0)])
    for x in np.arange(-42, 43, 7):
        for z in (BASE + 26, BASE + 58):
            body = body - peg.translate([x, f - 0.01, z])

    # ---- the two tool arms
    body = body + arm(-1, "drill") + arm(1, "gripper")

    # ---- toolbox, oil can, a spare gear and a wrench on the floor
    tb = frustum_cs(rounded_rect(24, 13, 2), BASE - 0.01, rounded_rect(23, 12, 1.5), BASE + 12)
    tb = tb + Manifold.cube([12, 2.2, 3]).translate([-6, -1.1, BASE + 11.9])           # handle (solid)
    tb = tb - on_front(bar(-11, 0, 11, 0, 0.9), 0, -6.25, BASE + 8.5, 0.6)              # lid line
    body = body + tb.translate([-38, -44, 0])
    body = body + octagon(6.2, 38, -46, BASE - 0.01, BASE + 12, 5.2)
    body = body + octagon(2.6, 38, -46, BASE + 11.9, BASE + 15, 1.8)
    spout = Manifold.cylinder(10, 1.4, 0.9, 8).rotate([0, -45, 0])                    # rises toward -x at 45
    body = body + spout.translate([36.5, -46, BASE + 9])
    body = body + on_top(gear_cs(6.5, 8, 2.6), 40, 30, BASE + 3, 3)
    body = body + on_top(wrench_cs(22, 0.75).rotate(70), -40, 28, BASE + 1.4, 1.4)
    return body ^ Manifold.cube([400, 400, 400]).translate([-200, -200, 0])


if __name__ == "__main__":
    import trimesh
    m = build().to_mesh()
    tm = trimesh.Trimesh(m.vert_properties[:, :3], m.tri_verts, process=True)
    tm.export(OUT / "repair_bay.stl")
    print("size", np.round(tm.extents, 1).tolist(), "bounds", np.round(tm.bounds, 1).tolist(),
          "watertight", tm.is_watertight, "bodies", len(tm.split(only_watertight=False)), "vol cm3", round(tm.volume / 1000, 1))
