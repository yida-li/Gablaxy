"""Gablaxy Shuttle: a big swept-wing starship for Mini Melvin and Mini Marvella.
Print size in mm (print at 100%). SCALE sets the size: at 0.75 it is 180 x 160 x 68 mm,
with the deck and boot pockets kept at true size so the bots still fit. Flat bottom, no supports: every shape narrows going
up, wing edges are chamfered, the upper engine has a pointed (45 deg) underside,
nozzle holes are diamonds. Two sets of boot pockets on the spine (same as the saucer,
for bots printed at 85%), bots ride one behind the other facing the nose."""
from pathlib import Path
import numpy as np
from manifold3d import Manifold, CrossSection, FillRule
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

OUT = Path(__file__).parent
BOOT_W, BOOT_D, BOOT_R = 11.9, 17.0, 2.1       # Melvin's boot at 85 %
BOOT_X, BOOT_Y = 7.65, -1.28
POCKET_DEPTH, CLEAR = 3.5, 0.0
DECK = 30.0
SEATS = [-22.0, 40.0]                           # bot centres along the spine at full size (nose is -Y)
SCALE = 0.75     # shrinks length, wingspan and the tail; the deck width, deck height and boot pockets stay true size
FUSE_HALF = 25.0 # half-width of the fuselage, never scaled


def section(y, hw_b, hw_t, h):
    """Fuselage cross-section at y: vertical lower sides, 45 deg-or-steeper upper sides."""
    pts = [(-hw_b, 0), (hw_b, 0), (hw_b, 0.5 * h), (hw_t, h), (-hw_t, h), (-hw_b, 0.5 * h)]
    return CrossSection([np.array(pts, float)]).extrude(0.01).rotate([90, 0, 0]).translate([0, y, 0])


def plate_xy(poly, z0, z1):
    return CrossSection([np.array(poly, float)]).extrude(z1 - z0).translate([0, 0, z0])


def rounded_rect(w, d, r):
    return CrossSection.square([w - 2 * r, d - 2 * r], center=True).offset(r, circular_segments=32)


def text_top(text, size, cx, cy, z_top, depth, angle=0):
    path = TextPath((0, 0), text, size=size, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    polys = [p for p in path.to_polygons() if len(p) >= 3]
    cs = CrossSection([np.asarray(p, float) for p in polys], fillrule=FillRule.EvenOdd)
    x0, y0, x1, y1 = cs.bounds()
    cs = cs.translate([-(x0 + x1) / 2, -(y0 + y1) / 2]).rotate(angle)
    return cs.extrude(depth + 1).translate([cx, cy, z_top - depth])


def build():
    # ---- fuselage
    st = [(-118, 2, 1, 5), (-104, 11, 6, 15), (-80, 20, 13, 24), (-55, 25, 18, DECK), (100, 25, 18, DECK), (112, 24, 17, 29)]
    body = Manifold.batch_hull([section(*s) for s in st])
    # cockpit canopy on the nose
    canopy = Manifold.batch_hull([section(-100, 7, 4, 17), section(-78, 13, 7, 30), section(-62, 13, 7, 31), section(-56, 13, 9, DECK)])
    body = body + canopy
    # canopy windows: engraved, pointed tops
    for wx in (-8.5, 0, 8.5):
        win = CrossSection([np.array([(-3.2, 0), (3.2, 0), (3.2, 3), (0, 6.2), (-3.2, 3)], float)]).extrude(20)
        # cut 1 mm deep into the sloped canopy front
        w3 = win.rotate([90, 0, 0]).translate([wx, -60, 18])
        body = body - (w3 ^ (Manifold.batch_hull([section(-100, 7, 4, 17), section(-78, 13, 7, 30)]) - Manifold.batch_hull([section(-99, 6, 3, 16), section(-77, 12, 6, 29)]).translate([0, 1.2, -1.0])))

    # ---- delta wings (thick root, thin tip, chamfered top edges)
    wings = Manifold()
    for sx in (-1, 1):
        root_b = [(sx * 18, -40), (sx * 18, 104)]
        tip_b = [(sx * 98, 82), (sx * 98, 104)]
        bot = plate_xy([(0, -40), (sx * 98, 82), (sx * 98, 104), (0, 104)][::sx], 0, 0.01)
        top = plate_xy([(sx * 4, -30), (sx * 95, 85), (sx * 95, 101.5), (sx * 4, 101.5)][::sx], 4.6, 4.61)
        tip_top = plate_xy([(sx * 60, 40), (sx * 95, 85), (sx * 95, 101.5), (sx * 60, 101.5)][::sx], 0, 0.01)
        wing = Manifold.batch_hull([bot, top])
        # winglet: small upright fin at each tip, tapered
        winglet = Manifold.batch_hull([plate_xy([(sx * 95, 84), (sx * 98, 84), (sx * 98, 104), (sx * 95, 104)][::sx], 0, 0.01),
                                       plate_xy([(sx * 96.2, 96), (sx * 97.4, 96), (sx * 97.4, 104), (sx * 96.2, 104)][::sx], 20, 20.01)])
        wings = wings + wing + winglet
    body = body + wings

    # ---- tail fin (vertical, tapered, swept leading edge)
    fin_prof = CrossSection([np.array([(66, DECK - 2), (110, DECK - 2), (110, 80), (98, 80)], float)])
    fin = Manifold.batch_hull([fin_prof.extrude(0.01).rotate([90, 0, 90]).translate([-1.8, 0, 0]),
                               fin_prof.extrude(0.01).rotate([90, 0, 90]).translate([1.8, 0, 0])])
    # taper the fin: keep it inside a wedge that narrows going up
    wedge = Manifold.batch_hull([plate_xy([(-1.8, 0), (1.8, 0), (1.8, 200), (-1.8, 200)], DECK - 2, DECK - 1.99),
                                 plate_xy([(-0.9, 0), (0.9, 0), (0.9, 200), (-0.9, 200)], 80, 80.01)])
    body = body + (fin ^ wedge)

    # ---- engines: two octagonal bells on the bed, one diamond-bottomed bell above
    def octa_y(r, y0, y1, cx, cz):
        return Manifold.cylinder(y1 - y0, r, r, 8).rotate([0, 0, 22.5]).rotate([-90, 0, 0]).translate([cx, y0, cz])
    for sx in (-1, 1):
        r = 10
        cz = r * np.cos(np.radians(22.5))
        body = body + octa_y(r, 96, 122, sx * 13, cz)
    up = Manifold.cylinder(26, 9.5, 9.5, 4).rotate([-90, 0, 0]).translate([0, 96, 22])   # square on its point: 45 deg underside
    body = body + up
    # nozzle holes: diamonds (pointed top and bottom) so they print without supports
    def diamond_hole(cx, cz, r, depth=10):
        return Manifold.cylinder(depth, r, r, 4).rotate([-90, 0, 0]).translate([cx, 122 - depth + 0.01, cz])
    for sx in (-1, 1):
        body = body - diamond_hole(sx * 13, 10 * np.cos(np.radians(22.5)), 6.5)
    body = body - diamond_hole(0, 22, 6, 10)

    # ---- shrink: length (y), wings beyond the fuselage (x) and everything above the deck (z)
    k = SCALE
    def warp(v):
        x, y, z = v
        ax = abs(x)
        x2 = (ax if ax <= FUSE_HALF else FUSE_HALF + k * (ax - FUSE_HALF)) * (1 if x >= 0 else -1)
        z2 = z if z <= DECK else DECK + k * (z - DECK)
        return [x2, y * k, z2]
    body = body.warp(warp)

    # ---- boot pockets on the spine
    w, d, r = BOOT_W + 2 * CLEAR, BOOT_D + 2 * CLEAR, BOOT_R + CLEAR
    for yc in [y * k for y in SEATS]:
        for sx in (-1, 1):
            body = body - rounded_rect(w, d, r).extrude(POCKET_DEPTH + 1).translate([sx * BOOT_X, yc + BOOT_Y, DECK - POCKET_DEPTH])

    # ---- name on the wings
    wx = FUSE_HALF + k * (52 - FUSE_HALF)
    body = body - text_top("GABLAXY", 9 * k, -wx, 68 * k, 4.6, 0.6)
    body = body - text_top("G-01", 9 * k, wx, 68 * k, 4.6, 0.6)
    return body ^ Manifold.cube([400, 400, 400]).translate([-200, -200, 0])


if __name__ == "__main__":
    import trimesh
    m = build().to_mesh()
    tm = trimesh.Trimesh(m.vert_properties[:, :3], m.tri_verts, process=True)
    tm.export(OUT / "gablaxy_shuttle.stl")
    print("size", np.round(tm.extents, 1).tolist(), "watertight", tm.is_watertight,
          "bodies", len(tm.split(only_watertight=False)), "vol cm3", round(tm.volume / 1000, 1))
