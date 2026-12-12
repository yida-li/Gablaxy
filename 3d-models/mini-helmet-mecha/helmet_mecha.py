"""Mecha-style helmets for Mini Melvin / Mini Marvella (base coords, print at 85%).
Original designs: faceted armour crown, sharp brow, forehead crest. Same snug inside
as the other helmets (rests on the ears, antennae through two holes). Printed upright,
rim on the bed, no supports: armour narrows going up, inner roof 45 deg, openings have
pointed tops, crest blades lean at most ~40 deg from vertical.
Variants:  A = V-fin   B = single blade + side horns   C = swept-back twin fins"""
import sys
from pathlib import Path
import numpy as np
from manifold3d import Manifold, CrossSection
sys.path.insert(0, str(Path(__file__).parent))
import helmet_base as v1
from helmet_bubble import gothic

OUT = Path(__file__).parent
RIM_Z = v1.RIM_Z


def octa(z, hw, hd, bev, t=0.01):
    """Octagon (rectangle with 45 deg bevelled corners) at height z."""
    pts = [(hw - bev, hd), (-hw + bev, hd), (-hw, hd - bev), (-hw, -hd + bev),
           (-hw + bev, -hd), (hw - bev, -hd), (hw, -hd + bev), (hw, hd - bev)]
    return CrossSection([np.array(pts, float)]).extrude(t).translate([0, 0, z])


def blade(p0, p1, w0, w1, t=2.2):
    """Tapered flat blade from p0 to p1 lying in a plane facing -Y."""
    a = Manifold.cube([w0, t, 0.01], center=True).translate(p0)
    b = Manifold.cube([w1, t, 0.01], center=True).translate(p1)
    return Manifold.batch_hull([a, b])


def build(variant):
    inner, _ = v1.shell(v1.SNUG_CAV, 0)        # snug fit (was v1.CAV, which left it loose)
    outer = Manifold.batch_hull([
        octa(RIM_Z, 28.5, 23.5, 7),          # rim / neck guard
        octa(RIM_Z + 4, 27.5, 22.5, 7),
        octa(76, 27.5, 22.5, 8),             # side armour
        octa(90, 23, 17.5, 7),               # bevelled shoulder of the crown
        octa(101, 17.5, 9, 4),               # flat top (covers the antennae)
    ])
    # cheek guards: a small step out at the bottom (wider at the bottom = fine)
    outer = outer + Manifold.batch_hull([octa(RIM_Z, 30, 24.5, 8), octa(RIM_Z + 5, 28, 23, 7.5)])
    # top ridge plate front-to-back
    outer = outer + Manifold.batch_hull([Manifold.cube([3, 15, 0.01], center=True).translate([0, 0, 101]),
                                         Manifold.cube([1.4, 11, 0.01], center=True).translate([0, 0, 103.5])])
    h = outer - inner

    # forehead crest base: a gem-like block above the brow dip
    gem = Manifold.batch_hull([octa(76, 1.5, 0.5, 0.5).translate([0, -21.5, 0]), octa(80, 4.5, 1, 1.5).translate([0, -23.2, 0]), octa(87, 4.5, 1, 1.5).translate([0, -23.2, 0]),
                               octa(91, 1.5, 1, 0.5).translate([0, -22.5, 0])])
    gem = Manifold.batch_hull([gem, gem.translate([0, 3.5, 0])])
    h = h + gem

    y = -23.5
    if variant == "A":     # V-fin
        for sx in (-1, 1):
            h = h + blade([sx * 2, y + 1, 84], [sx * 21, y - 1, 111], 6, 1.2)
    elif variant == "B":   # single tall blade + short side horns
        h = h + blade([0, y + 1, 84], [0, y + 2, 116], 7, 1.2)
        for sx in (-1, 1):
            h = h + blade([sx * 23.5, -12, 78], [sx * 30, -10, 95], 5, 1.2)
    elif variant == "C":   # twin fins swept back along the crown
        for sx in (-1, 1):
            h = h + Manifold.batch_hull([
                Manifold.cube([6.0, 14, 0.01], center=True).translate([sx * 14, -8, 89]),
                Manifold.cube([5.6, 4, 0.01], center=True).translate([sx * 21, 12, 114])])
        h = h + blade([0, y + 1, 84], [0, y, 95], 6, 2)

    # face opening with an M-shaped brow (dips to a point under the crest)
    m_top = [(-21, RIM_Z - 10), (21, RIM_Z - 10), (21, 72), (11, 82), (6, 87), (0, 81), (-6, 87), (-11, 82), (-21, 72)]
    h = h - CrossSection([np.array(m_top, float)]).extrude(60).rotate([90, 0, 0]).translate([0, -17, 0])
    er = v1.EAR_R + v1.SNUG_EAR_GAP
    for sx in (-1, 1):
        s = CrossSection([np.array(gothic(er, v1.EAR_Z, RIM_Z - 10), float)]).extrude(30).rotate([90, 0, 90])
        h = h - s.translate([19 if sx > 0 else -49, 0, 0])
        pr = v1.ANT_R + 0.7
        pocket = Manifold.cylinder(92.4 - RIM_Z, pr, pr, 64) + Manifold.cylinder(pr, pr, 0.01, 64).translate([0, 0, 92.4 - RIM_Z])
        h = h - pocket.translate([sx * v1.ANT_X, v1.ANT_Y, RIM_Z])
    # side vents: three engraved slashes on each cheek (above the ear slot)
    for sx in (-1, 1):
        for k in range(3):
            vent = Manifold.cube([3, 1.2, 9], center=True).rotate([45, 0, 0]).translate([sx * 28, -9 + k * 4.5, 80])
            h = h - vent
    h = h + v1.crush_ribs()
    h = h ^ Manifold.cube([200, 200, 200]).translate([-100, -100, RIM_Z])
    # wall check: the inside grown by 1.8 must stay inside the armour
    thin = (v1.shell(v1.SNUG_CAV + 1.8, 0)[0] ^ Manifold.cube([200, 200, 200]).translate([-100, -100, 79])) - (outer)
    for sx in (-1, 1):
        pr = v1.ANT_R + 0.7 + 1.8
        g = (Manifold.cylinder(92.4 - 79, pr, pr, 64) + Manifold.cylinder(pr, pr, 0.01, 64).translate([0, 0, 92.4 - 79])).translate([sx * v1.ANT_X, v1.ANT_Y, 79])
        thin = thin + (g - outer)
    return h, thin.volume()


if __name__ == "__main__":
    import trimesh
    for var in sys.argv[1:] or ["A", "B", "C"]:
        h, thin = build(var)
        m = h.to_mesh()
        tm = trimesh.Trimesh(m.vert_properties[:, :3], m.tri_verts, process=True)
        tm.export(OUT / f"mecha_{var}_botcoords.stl")
        if var == "C":     # the print file: rim on the bed, scaled to 85 % like the bots
            p = tm.copy(); p.apply_translation([0, 0, -RIM_Z]); p.apply_scale(0.85)
            p.export(OUT / "mecha_helmet_C.stl")
        print(var, "bounds", np.round(tm.bounds, 1).tolist(), "watertight", tm.is_watertight,
              "bodies", len(tm.split(only_watertight=False)), "vol", round(tm.volume / 1000, 1), "thin-wall vol", round(thin, 2))
