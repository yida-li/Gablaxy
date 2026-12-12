"""Gablaxy Sleep Pod Z-1: a horizontal sleeping pod a crew bot lies down in, on his back, with a hood
over his head. Print size in mm (print at 100%). Flat bottom, no supports: the base narrows going up,
the walls are vertical and the hood's underside slopes at 45 deg. Fits the regular bots at 85 %."""
from pathlib import Path
import numpy as np
from manifold3d import Manifold, CrossSection, FillRule
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

OUT = Path(__file__).parent
CAV_W, CAV_L, CAV_R = 64.0, 84.0, 22.0     # the bed well: bots are 47-61 mm wide and 77.7 mm long lying down
OUT_W, OUT_L, OUT_R = 78.0, 100.0, 18.0    # the tub
BASE = 6.0            # base height (narrows going up)
FLOOR = 10.0          # mattress height
RIM = 30.0            # tub rim height
BACK_Y = 50.0         # the head end of the tub
BOARD_T = 5.0         # headboard thickness
TOP = 80.0            # headboard and hood top
HOOD = 25.0           # how far the hood reaches over the bed


def rounded_rect(w, d, r):
    return CrossSection.square([w - 2 * r, d - 2 * r], center=True).offset(r, circular_segments=48)


def slab(cs, z0, z1):
    return cs.extrude(z1 - z0).translate([0, 0, z0])


def frustum_cs(cs0, z0, cs1, z1):
    return Manifold.batch_hull([slab(cs0, z0, z0 + 0.01), slab(cs1, z1 - 0.01, z1)])


def text_cs(text, size, angle=0):
    path = TextPath((0, 0), text, size=size, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    cs = CrossSection([np.asarray(p, float) for p in path.to_polygons() if len(p) >= 3], fillrule=FillRule.EvenOdd)
    x0, y0, x1, y1 = cs.bounds()
    return cs.translate([-(x0 + x1) / 2, -(y0 + y1) / 2]).rotate(angle)


def text_top(text, size, cx, cy, z_top, depth, angle=0):
    return text_cs(text, size, angle).extrude(depth + 1).translate([cx, cy, z_top - depth])


def text_front(text, size, cx, y_face, cz, depth):
    """Text cut into a face looking toward -Y, readable from the front."""
    return text_cs(text, size).extrude(depth + 1).translate([0, 0, -depth]).rotate([90, 0, 0]).translate([cx, y_face, cz])


def yz_prism(poly, x0, x1):
    """A prism from a polygon in the (y, z) plane, between x0 and x1."""
    pts = [(x, y, z) for x in (x0, x1) for (y, z) in poly]
    return Manifold.hull_points(pts)


def build():
    body = frustum_cs(rounded_rect(OUT_W + 10, OUT_L + 10, OUT_R + 5), 0, rounded_rect(OUT_W, OUT_L, OUT_R), BASE)
    body = body + slab(rounded_rect(OUT_W, OUT_L, OUT_R), BASE - 0.01, RIM)
    # the bed well, with a quilted mattress (shallow grooves) and a raised pillow edge at the head
    body = body - slab(rounded_rect(CAV_W, CAV_L, CAV_R), FLOOR, RIM + 10)
    grooves = Manifold()
    for y in np.arange(-34, 35, 8.5):
        grooves = grooves + Manifold.cube([CAV_W, 1.4, 1.2]).translate([-CAV_W / 2, y - 0.7, FLOOR - 0.8])
    body = body - (grooves ^ slab(rounded_rect(CAV_W - 6, CAV_L - 6, CAV_R - 3), 0, 50))   # kept off the walls
    # rim: a groove around the top like a lid seam
    seam = slab(rounded_rect(OUT_W - 4, OUT_L - 4, OUT_R - 2), RIM - 1.0, RIM + 1) - slab(rounded_rect(OUT_W - 6, OUT_L - 6, OUT_R - 3), RIM - 2, RIM + 2)
    body = body - seam
    # status lights: diamond recesses along both sides (diamonds have no flat ceiling)
    light = Manifold.hull_points([(0, 0, 2.2), (0, 0, -2.2), (0, 2.2, 0), (0, -2.2, 0), (-1.2, 0, 0), (1.2, 0, 0)])
    for sx in (-1, 1):
        for y in (-24, -16, -8):
            body = body - light.translate([sx * OUT_W / 2, y, 20])

    # ---- headboard, standing on the base behind the bed, with a hood leaning over the head
    board = yz_prism([(BACK_Y - 8, 0), (BACK_Y + BOARD_T, 0), (BACK_Y + BOARD_T, TOP), (BACK_Y - 8, TOP)], -OUT_W / 2, OUT_W / 2)
    body = body + board
    # the hood: a wedge whose underside rises at 45 deg toward the foot of the bed
    hz = TOP - 10      # hood front: 10 mm deep face
    body = body + yz_prism([(BACK_Y - 7, hz - HOOD + 7), (BACK_Y - HOOD, hz), (BACK_Y - HOOD, TOP), (BACK_Y - 7, TOP)], -OUT_W / 2, OUT_W / 2)
    # name on the hood's front face, and a moon with Z z z on the headboard above the pillow
    body = body - text_front("SLEEP POD", 6.2, 0, BACK_Y - HOOD, hz + 5, 0.7)
    body = body - text_front("Z z Z", 7, 0, BACK_Y - 8, RIM + 9, 0.8)
    return body ^ Manifold.cube([400, 400, 400]).translate([-200, -200, 0])


if __name__ == "__main__":
    import trimesh
    m = build().to_mesh()
    tm = trimesh.Trimesh(m.vert_properties[:, :3], m.tri_verts, process=True)
    tm.export(OUT / "sleep_pod.stl")
    print("size", np.round(tm.extents, 1).tolist(), "bounds", np.round(tm.bounds, 1).tolist(),
          "watertight", tm.is_watertight, "bodies", len(tm.split(only_watertight=False)), "vol cm3", round(tm.volume / 1000, 1))
