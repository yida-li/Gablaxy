"""Gablaxy War Tank T-1: a battle tank with an open turret hatch that a crew bot stands in,
a bit more than half his body inside. Print size in mm (print at 100%). Flat bottom, no supports:
every block has vertical walls or narrows going up, the track ends lean out less than 30 deg,
the gun lies level on the deck, held over the glacis by a thin fin. Boot pockets in the hatch floor are the same as on the saucer (bots at 85%)."""
from pathlib import Path
import numpy as np
from manifold3d import Manifold, CrossSection, FillRule
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

OUT = Path(__file__).parent
BOOT_W, BOOT_D, BOOT_R = 11.9, 17.0, 2.1       # Melvin's boot at 85 %
BOOT_X, BOOT_Y = 7.65, -1.28
POCKET_DEPTH, CLEAR = 3.5, 0.0
TRACK = 26.0          # track height
DECK = 42.0           # hull deck height
TURRET_TOP = 64.0
SEAT = (0.0, 16.0, 32.0)                        # bot centre and hatch floor height
HATCH_W, HATCH_D, HATCH_R = 49.0, 33.0, 6.0     # bots are 42.8 x 23 mm below the chest, the head 30.6 mm deep, at 85 %


def plate(poly, z0, z1):
    return CrossSection([np.array(poly, float)]).extrude(z1 - z0).translate([0, 0, z0])


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def frustum(pb, z0, pt, z1):
    return Manifold.batch_hull([plate(pb, z0, z0 + 0.01), plate(pt, z1 - 0.01, z1)])


def rounded_rect(w, d, r):
    return CrossSection.square([w - 2 * r, d - 2 * r], center=True).offset(r, circular_segments=32)


def text_top(text, size, cx, cy, z_top, depth, angle=0):
    path = TextPath((0, 0), text, size=size, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    polys = [p for p in path.to_polygons() if len(p) >= 3]
    cs = CrossSection([np.asarray(p, float) for p in polys], fillrule=FillRule.EvenOdd)
    x0, y0, x1, y1 = cs.bounds()
    cs = cs.translate([-(x0 + x1) / 2, -(y0 + y1) / 2]).rotate(angle)
    return cs.extrude(depth + 1).translate([cx, cy, z_top - depth])


def octagon(r, cx, cy, z0, z1, r_top=None):
    return Manifold.cylinder(z1 - z0, r, r if r_top is None else r_top, 8).rotate([0, 0, 22.5]).translate([cx, cy, z0])


def build():
    body = Manifold()
    # ---- tracks: longer at the top than at the bottom, ends lean out under 30 deg
    for sx in (-1, 1):
        x0, x1 = sorted((sx * 38, sx * 57))
        tr = frustum(rect(x0, x1, -78, 78), 0, rect(x0, x1, -92, 90), TRACK)
        # road wheels: shallow octagon recesses on the outer face, with a hub left standing
        xo = sx * 57
        for y in (-60, -36, -12, 12, 36, 60):
            rec = Manifold.cylinder(1.6, 9, 9, 8).rotate([0, 0, 22.5]).rotate([0, 90, 0]).translate([xo - (1.0 if sx > 0 else 0.6), y, 12])
            hub = Manifold.cylinder(2.0, 3, 3, 8).rotate([0, 0, 22.5]).rotate([0, 90, 0]).translate([xo - 1.8 if sx > 0 else xo - 0.2, y, 12])
            tr = tr - rec + (hub ^ frustum(rect(x0 - 1, x1 + 1, -78, 78), 0, rect(x0 - 1, x1 + 1, -92, 90), TRACK))
        body = body + tr
    # lower hull between the tracks
    body = body + frustum(rect(-38.01, 38.01, -76, 76), 0, rect(-38.01, 38.01, -85, 85), TRACK)
    # ---- upper hull: sloped glacis at the front, sides lean in going up
    body = body + frustum(rect(-57, 57, -84, 84), TRACK - 0.01, rect(-50, 50, -58, 78), DECK)
    # stowage boxes and exhausts on the rear deck
    for sx in (-1, 1):
        x0, x1 = sorted((sx * 38, sx * 48))
        body = body + frustum(rect(x0, x1, 34, 62), DECK - 0.01, rect(x0 + 0.5, x1 - 0.5, 34.5, 61.5), DECK + 6)
        body = body + octagon(3.2, sx * 24, 72, DECK - 0.01, DECK + 7, 2.6)
    # engine grille: grooves on the rear deck
    for y in range(60, 74, 4):
        body = body - Manifold.cube([24, 1.6, 1.2]).translate([-12, y, DECK - 0.8])

    # ---- turret: an octagon that narrows going up, a bit behind the middle
    tc = (0.0, 12.0)
    body = body + octagon(38, tc[0], tc[1], DECK - 0.01, TURRET_TOP, 32)
    # gun mantlet and the main gun, level and lying on the deck (prints without supports)
    body = body + frustum(rect(-11, 11, -28, -14), DECK - 0.01, rect(-8, 8, -24, -16), 56)
    GR = 4.0                                   # barrel radius; a flat octagon face rests on the deck
    gz = DECK + GR * np.cos(np.pi / 8)         # barrel axis height
    gun = Manifold.cylinder(64, GR, GR, 8).rotate([0, 0, 22.5]).rotate([90, 0, 0]).translate([0, -20, gz])
    brake = Manifold.cylinder(9, 5.4, 5.4, 8).rotate([0, 0, 22.5]).rotate([90, 0, 0]).translate([0, -75, gz])
    # where the barrel runs past the deck over the glacis, a thin travel-lock fin holds it up
    pts = [(x, y, z) for x in (-2.1, 2.1) for (y, z) in ((-57, DECK - 0.5), (-57, DECK + 0.5), (-84, 25.5), (-84, DECK + 0.5))]
    fin = Manifold.hull_points(pts)
    body = body + gun + brake + fin
    # periscope and a small sensor block on the turret roof, beside the hatch
    body = body + frustum(rect(18, 27, -4, 4), TURRET_TOP - 0.01, rect(19.5, 25.5, -2.5, 2.5), TURRET_TOP + 6)
    body = body + frustum(rect(-27, -18, -4, 4), TURRET_TOP - 0.01, rect(-26, -19, -3, 3), TURRET_TOP + 4)

    # ---- the hatch: a well down into the hull, the lid standing open behind it
    x, y, zf = SEAT
    body = body - rounded_rect(HATCH_W, HATCH_D, HATCH_R).extrude(200).translate([x, y, zf])
    lid_y = y + HATCH_D / 2 + 1.5
    body = body + frustum(rect(-14, 14, lid_y, lid_y + 3.2), TURRET_TOP - 0.01, rect(-10, 10, lid_y, lid_y + 3.2), TURRET_TOP + 22)
    # boot pockets in the hatch floor
    for bx in (-1, 1):
        body = body - rounded_rect(BOOT_W + 2 * CLEAR, BOOT_D + 2 * CLEAR, BOOT_R + CLEAR).extrude(POCKET_DEPTH + 1).translate(
            [x + bx * BOOT_X, y + BOOT_Y, zf - POCKET_DEPTH])

    # ---- names on the rear deck and the turret sides
    body = body - text_top("GABLAXY", 6, 0, 52, DECK, 0.6)
    body = body - text_top("T-1", 6, -28, -40, DECK, 0.6)
    return body ^ Manifold.cube([400, 400, 400]).translate([-200, -200, 0])


if __name__ == "__main__":
    import trimesh
    m = build().to_mesh()
    tm = trimesh.Trimesh(m.vert_properties[:, :3], m.tri_verts, process=True)
    tm.export(OUT / "war_tank.stl")
    print("size", np.round(tm.extents, 1).tolist(), "bounds", np.round(tm.bounds, 1).tolist(),
          "watertight", tm.is_watertight, "bodies", len(tm.split(only_watertight=False)), "vol cm3", round(tm.volume / 1000, 1))
