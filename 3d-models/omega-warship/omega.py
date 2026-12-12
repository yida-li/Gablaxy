"""Gablaxy Omega Warship: a big flagship that carries the six regular crew bots.
Print size in mm (print at 100%). Flat bottom, no supports: every block either has vertical
walls or narrows going up, the guns point up at 45 deg, nozzle and window holes are diamonds.
Six seats on three terraces that rise toward the stern, two bots per terrace, all facing the bow
(-Y). Boot pockets are the same as on the saucer and shuttle (for bots printed at 85%)."""
from pathlib import Path
import numpy as np
from manifold3d import Manifold, CrossSection, FillRule
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

OUT = Path(__file__).parent
BOOT_W, BOOT_D, BOOT_R = 11.9, 17.0, 2.1       # Melvin's boot at 85 %
BOOT_X, BOOT_Y = 7.65, -1.28
POCKET_DEPTH, CLEAR = 3.5, 0.0
HULL = 14.0                                     # main hull height
# terraces: (y from, y to, half width, deck height); one row of two bots on each
TERRACES = [(-30, 14, 55, 20.0), (14, 54, 55, 29.0), (54, 92, 54, 38.0)]
SEAT_X = 31.0
SEATS = [(sx * SEAT_X, y, z) for (y, z) in [(-12, 20.0), (30, 29.0), (70, 38.0)] for sx in (-1, 1)]


def plate(poly, z0, z1):
    return CrossSection([np.array(poly, float)]).extrude(z1 - z0).translate([0, 0, z0])


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def frustum(poly_b, z0, poly_t, z1):
    return Manifold.batch_hull([plate(poly_b, z0, z0 + 0.01), plate(poly_t, z1 - 0.01, z1)])


def rounded_rect(w, d, r):
    return CrossSection.square([w - 2 * r, d - 2 * r], center=True).offset(r, circular_segments=32)


def text_top(text, size, cx, cy, z_top, depth, angle=0):
    path = TextPath((0, 0), text, size=size, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    polys = [p for p in path.to_polygons() if len(p) >= 3]
    cs = CrossSection([np.asarray(p, float) for p in polys], fillrule=FillRule.EvenOdd)
    x0, y0, x1, y1 = cs.bounds()
    cs = cs.translate([-(x0 + x1) / 2, -(y0 + y1) / 2]).rotate(angle)
    return cs.extrude(depth + 1).translate([cx, cy, z_top - depth])


def turret(cx, cy, z0, r, aim, barrels=2, length=26):
    """Octagonal turret that narrows going up, with barrels raised 45 deg toward `aim` (degrees, 0 = +X)."""
    t = Manifold.cylinder(9, r, r * 0.72, 8).rotate([0, 0, 22.5]).translate([cx, cy, z0])
    a = np.radians(aim)
    side = np.array([-np.sin(a), np.cos(a)])
    for i in range(barrels):
        off = (i - (barrels - 1) / 2) * 6.0
        b = Manifold.cylinder(length, 1.9, 1.6, 8)          # along +Z, then tilt 45 deg toward aim
        b = b.rotate([0, 45, 0]).rotate([0, 0, aim])
        t = t + b.translate([cx + side[0] * off, cy + side[1] * off, z0 + 5])
    return t


def build():
    # ---- main hull: arrow-shaped planform, sides lean in 4 mm going up
    plan = [(0, -116), (34, -70), (62, -30), (74, 10), (74, 66), (64, 100), (52, 104),
            (-52, 104), (-64, 100), (-74, 66), (-74, 10), (-62, -30), (-34, -70)]
    top = [(0, -106), (31, -68), (58, -30), (70, 10), (70, 64), (60, 97), (50, 100),
           (-50, 100), (-60, 97), (-70, 64), (-70, 10), (-58, -30), (-31, -68)]
    body = frustum(plan, 0, top, HULL)
    # keel stripe of armour plates down the bow
    body = body + frustum([(0, -100), (10, -78), (10, -58), (-10, -58), (-10, -78)], HULL - 0.01,
                          [(0, -94), (6, -78), (6, -60), (-6, -60), (-6, -78)], HULL + 3)

    # ---- terraces, each a block whose sides lean in 3 mm
    for y0, y1, hw, h in TERRACES:
        body = body + frustum(rect(-hw - 3, hw + 3, y0, y1), HULL - 0.01, rect(-hw, hw, y0, y1), h)
    # ---- bridge tower behind the last row
    body = body + frustum(rect(-30, 30, 92, 114), 0, rect(-24, 24, 96, 112), 52)
    body = body + frustum(rect(-24, 24, 96, 112), 51.99, rect(-14, 14, 100, 110), 66)
    body = body + frustum(rect(-14, 14, 100, 110), 65.99, rect(-9, 9, 102, 108), 74)
    body = body + Manifold.cylinder(18, 2.2, 1.4, 8).translate([0, 105, 73.99])                 # mast
    body = body + Manifold.cylinder(4, 1.5, 5, 8).translate([0, 105, 80]) + Manifold.cylinder(2, 5, 1.5, 8).translate([0, 105, 83.99])   # dish, tapered both ways
    # bridge windows: a row of diamond holes in the tower front (pointed top and bottom)
    for wx in (-15, -7.5, 0, 7.5, 15):
        body = body - Manifold.cylinder(12, 2.6, 2.6, 4).rotate([-90, 0, 0]).translate([wx, 88, 46])

    # ---- side pods: long octagonal armour pods on the bed, pointed at the front, engines at the back
    def octa_y(r, y0, y1, cx, cz):
        return Manifold.cylinder(y1 - y0, r, r, 8).rotate([0, 0, 22.5]).rotate([-90, 0, 0]).translate([cx, y0, cz])
    PR = 12.0
    pcz = PR * np.cos(np.radians(22.5))
    for sx in (-1, 1):
        px = sx * 80
        pod = octa_y(PR, -30, 104, px, pcz)
        nose = Manifold.batch_hull([octa_y(PR, -30, -29.99, px, pcz), octa_y(2.5, -62, -61.99, px, 2.5 * np.cos(np.radians(22.5)))])
        strut = frustum(rect(min(px, sx * 66), max(px, sx * 66), -20, 90), 0, rect(min(px, sx * 68), max(px, sx * 68), -14, 84), HULL)
        body = body + pod + nose + strut
        body = body - Manifold.cylinder(12, 7, 7, 4).rotate([-90, 0, 0]).translate([px, 104 - 12 + 0.01, pcz])
        for y in (8, 62):
            body = body + turret(px, y, 2 * pcz - 8, 7.5, 0 if sx > 0 else 180, barrels=2, length=16)
    # rails along the outer edge of each terrace (vertical walls, low enough to stay under the bots' arms)
    for y0, y1, hw, h in TERRACES:
        for sx in (-1, 1):
            body = body + plate(rect(min(sx * hw, sx * (hw - 2.4)), max(sx * hw, sx * (hw - 2.4)), y0 + 1.5, y1 - 1.5), h - 0.01, h + 3.0)

    # ---- guns: a big twin turret on the bow, two on each side
    body = body + turret(0, -70, HULL - 0.01, 13, -90, barrels=2, length=30)
    for sx in (-1, 1):
        for y in (-2, 46):
            body = body + turret(sx * 57, y, HULL - 0.01, 8, 0 if sx > 0 else 180, barrels=2, length=18)

    # ---- engines: three octagonal bells on the bed with diamond nozzles
    def octa_y(r, y0, y1, cx, cz):
        return Manifold.cylinder(y1 - y0, r, r, 8).rotate([0, 0, 22.5]).rotate([-90, 0, 0]).translate([cx, y0, cz])
    for cx, r in ((-38, 11), (0, 13), (38, 11)):
        cz = r * np.cos(np.radians(22.5))
        body = body + octa_y(r, 100, 122, cx, cz)
        body = body - Manifold.cylinder(12, r * 0.65, r * 0.65, 4).rotate([-90, 0, 0]).translate([cx, 122 - 12 + 0.01, cz])

    # ---- boot pockets
    w, d, rr = BOOT_W + 2 * CLEAR, BOOT_D + 2 * CLEAR, BOOT_R + CLEAR
    for x, y, z in SEATS:
        for bx in (-1, 1):
            body = body - rounded_rect(w, d, rr).extrude(POCKET_DEPTH + 1).translate([x + bx * BOOT_X, y + BOOT_Y, z - POCKET_DEPTH])

    return body


def build_final():
    body = build()
    body = body - text_top("\u03a9 OMEGA", 7, 0, -44, HULL, 0.6)
    body = body - text_top("GABLAXY", 7, -66, 22, HULL, 0.6, angle=90)
    body = body - text_top("O-1", 7, 66, 22, HULL, 0.6, angle=-90)
    return body ^ Manifold.cube([400, 400, 400]).translate([-200, -200, 0])


if __name__ == "__main__":
    import trimesh
    m = build_final().to_mesh()
    tm = trimesh.Trimesh(m.vert_properties[:, :3], m.tri_verts, process=True)
    tm.export(OUT / "omega_warship.stl")
    print("size", np.round(tm.extents, 1).tolist(), "bounds", np.round(tm.bounds, 1).tolist(),
          "watertight", tm.is_watertight, "bodies", len(tm.split(only_watertight=False)), "vol cm3", round(tm.volume / 1000, 1))
