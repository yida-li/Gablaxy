"""
Melvin's Saucer: a small flying-saucer stand that Plastic Melvin (85% print) stands in.

Units are millimetres AT PRINT SIZE: print this STL at 100%.
The two boot pockets are measured from mini_melvin.stl at 85%: each boot is 11.9 x 17.0 mm
with 2.1 mm rounded corners, centred at x = +/-7.65, y = -1.28. Pockets add the clearance per side (default 0.0 mm: the boot fit test showed an exact-size pocket is a perfect press fit).

Prints flat on the bed with no supports: the lower hull flares out at 45 degrees,
everything above it steps inward.

Run:  python3 saucer.py [clearance_mm]
"""

import sys
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, FillRule, Manifold, set_circular_segments
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath

set_circular_segments(128)
OUT = Path(__file__).resolve().parent

# Melvin's boots (85% print), from the STL
BOOT_W, BOOT_D, BOOT_R = 11.9, 17.0, 2.1
BOOT_X, BOOT_Y = 7.65, -1.28
POCKET_DEPTH = 3.5


def cone(r0, r1, z0, z1):
    return Manifold.cylinder(z1 - z0, r0, r1).translate([0, 0, z0])


def rounded_rect(w, d, r):
    sq = CrossSection.square([w - 2 * r, d - 2 * r], center=True)
    return sq.offset(r, CrossSection.JoinType.Round) if hasattr(CrossSection, "JoinType") else sq.offset(r)


def text_top(text, size, cx, cy, z_top, depth):
    path = TextPath((0, 0), text, size=size, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    polys = [p for p in path.to_polygons() if len(p) >= 3]
    cs = CrossSection([np.asarray(p, dtype=float) for p in polys], fillrule=FillRule.EvenOdd)
    x0, y0, x1, y1 = cs.bounds()
    cs = cs.translate([cx - (x0 + x1) / 2, cy - (y0 + y1) / 2])
    return cs.extrude(depth + 1).translate([0, 0, z_top - depth])


def build(clear=0.0):
    # --- hull ---
    R = 36.0
    hull = (cone(R - 8, R, 0, 8)                 # lower hull: 45 degree flare from a flat bottom
            + cone(R, R, 8, 10.5)                # rim band
            + cone(R - 1.5, 25, 10.5, 15)        # upper hull steps in
            + cone(25, 25, 15, 16))              # deck
    DECK = 16.0

    # rim lights: little domes sitting on the upper hull slope, all the way round
    for k in range(12):
        a = 2 * np.pi * k / 12
        r = R - 3.2
        hull = hull + Manifold.sphere(1.6).translate([r * np.cos(a), r * np.sin(a), 11.4])


    # low cockpit ring around the boots (a raised lip on the deck)
    lip = cone(23.5, 22.5, DECK, DECK + 1.2) - cone(21.5, 21.5, DECK - 0.1, DECK + 2)
    hull = hull + lip

    # --- boot pockets ---
    w, d, r = BOOT_W + 2 * clear, BOOT_D + 2 * clear, BOOT_R + clear
    for sx in (-1, 1):
        pocket = rounded_rect(w, d, r).extrude(POCKET_DEPTH + 1).translate([sx * BOOT_X, BOOT_Y, DECK - POCKET_DEPTH])
        hull = hull - pocket

    # name plate engraved on the deck, in front of his feet
    hull = hull - text_top("GABLAXY", 3.4, 0, -15.6, DECK, 0.6)
    return hull, DECK


def main():
    clear = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
    m, deck = build(clear)
    mesh = m.to_mesh()
    import trimesh
    tm = trimesh.Trimesh(vertices=mesh.vert_properties[:, :3], faces=mesh.tri_verts, process=False)
    tm.export(OUT / "melvin_saucer.stl")
    e = tm.extents
    print(f"saucer {e[0]:.1f} x {e[1]:.1f} x {e[2]:.1f} mm, deck at z={deck}, watertight={tm.is_watertight}, "
          f"volume={tm.volume/1000:.1f} cm3")


if __name__ == "__main__":
    main()
