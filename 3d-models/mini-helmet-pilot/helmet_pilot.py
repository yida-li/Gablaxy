"""Space Pilot Helmet for Melvin and the regular crew bots: a rounded flight helmet with the visor
down over the eyes, like a helicopter or motorcycle helmet. Original design.

Built in the bots' base coordinates; the print file is scaled to 85 %, like the bots.
Same proven inside as the mecha helmet (rests on the ears, antennae hidden in two pockets in
the crown), plus room in front for the face details, since the visor is closed.
Prints upright, rim on the bed, no supports: the dome narrows going up, the inside roof is
45 deg, the visor and side pods have 45 deg undersides, and the two short spans over the
mouth opening are small bridges (about 12 mm at print size)."""
import sys
from pathlib import Path
import numpy as np
from manifold3d import Manifold, CrossSection

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "mini-helmet-mecha"))
import helmet_base as v1
from helmet_bubble import gothic

RIM_Z = v1.RIM_Z           # 48: bottom of the helmet
VISOR_LOW = 55.0           # visor bottom edge: just under the eyes (they start at 56)
VISOR_TOP = 80.0
FACE_Y = -20.9             # the face details stick out to y = -19.9; this leaves 1 mm
SCALE = 0.85
# Snug fit (the mecha helmet's 0.9 / 0.45 left it loose). Model units; x 0.85 at print size.
CAV = 0.4                  # room around the head: 0.34 mm at print size
EAR_GAP = 0.15             # room each side of the ears: 0.13 mm, so the slot sides grip the ears
RIB_IN = 0.12              # crush ribs reach 0.12 into the head's sides (0.1 mm) and squash as it goes on
RIB_Y, RIB_W = 9.4, 1.6    # on the flat of the head's sides, just behind and in front of the ear slots
RIB_Z0, RIB_Z1 = RIM_Z, 70.0


def rbox(hw, hd, r, z, t=0.01):
    return CrossSection.square([2 * (hw - r), 2 * (hd - r)], center=True).offset(r, circular_segments=48).extrude(t).translate([0, 0, z])


def face_pocket(g):
    """Room in front of the head for the face details (grown by g for the wall check).
    It follows the face: full width up to the eyes, narrower above them."""
    def plate(hw, z, depth=4.0, y=FACE_Y + 2):
        return Manifold.cube([2 * (hw + g), depth + g, 0.01], center=True).translate([0, y - g / 2, z + (g if z > 70 else 0)])
    return Manifold.batch_hull([plate(22.4, RIM_Z - 1), plate(22.4, 73.5), plate(19.5, 79.5),
                                plate(14.0, 85.0, 0.5, -18.0)])     # ceiling steeper than 45 deg


def crush_ribs():
    """Four thin vertical ribs on the inside side walls. Each is a triangle in plan with its tip
    RIB_IN into the head; it grows from nothing at the rim (a 45 deg lead-in) so it slides on."""
    wall = v1.HEAD_W / 2 + CAV + 0.3            # rooted 0.3 into the wall
    tip = v1.HEAD_W / 2 - RIB_IN
    depth = wall - tip
    ribs = Manifold()
    for sx in (-1, 1):
        for sy in (-1, 1):
            tri = [(wall, -RIB_W / 2), (wall, RIB_W / 2), (tip, 0)]
            r = CrossSection([np.array(tri if sx > 0 else [(-x, y) for x, y in tri[::-1]], float)])
            rib = r.extrude(RIB_Z1 - RIB_Z0 - depth).translate([0, sy * RIB_Y, RIB_Z0 + depth])
            foot = Manifold.batch_hull([Manifold.cube([0.01, RIB_W, 0.01], center=True).translate([sx * wall, sy * RIB_Y, RIB_Z0]),
                                        r.extrude(0.01).translate([0, sy * RIB_Y, RIB_Z0 + depth])])
            ribs = ribs + rib + foot
    return ribs


def outside(d=0.0):
    """The helmet's outer surface, grown by d: a rounded neck band, full cheeks and a rounded dome."""
    return Manifold.batch_hull([rbox(28.3 + d, 25.0 + d, 11 + d, RIM_Z), rbox(28.6 + d, 25.3 + d, 11 + d, RIM_Z + 6),
                                rbox(28.8 + d, 25.6 + d, 13 + d, 74), rbox(28.0 + d, 25.0 + d, 11 + d, 81),
                                rbox(25.0 + d, 23.0 + d, 14 + d, 87),
                                Manifold.sphere(1, 96).scale([29.5 + d, 27.0 + d, 34 + d]).translate([0, -0.8, 67])])


def build():
    # ---- the inside: the mecha helmet's cavity plus a shallow pocket for the face details
    inner = v1.shell(CAV, 0)[0] + face_pocket(0)

    # ---- the outside: a rounded dome on a rounded neck band
    outer = outside()
    h = outer

    # ---- the visor: a raised plate over the eyes, wrapping round the front, 45 deg underside
    visor = Manifold()
    for d in (0.5, 1.0, 1.5):           # three 0.5 mm steps up = a 45 deg underside
        grown = outside(d)
        band = Manifold.cube([80, 40, VISOR_TOP - VISOR_LOW - d]).translate([-40, -51, VISOR_LOW + d])
        side_cut = Manifold.cube([80, 40, 60]).translate([-40, -1.5, 30])
        visor = visor + ((grown ^ band) - side_cut)
    h = h + visor

    # ---- a raised racing stripe over the top, front to back (faces up, prints clean)
    stripe = Manifold.cube([7, 70, 30], center=True).translate([0, 0, 100])
    h = h + ((outside(0.7) ^ stripe) ^ Manifold.cube([200, 200, 200]).translate([-100, -100, 86]))
    # visor pivots on the sides: chamfered discs (45 deg underside)
    for sx in (-1, 1):
        piv = Manifold.batch_hull([Manifold.cylinder(0.01, 4.2, 4.2, 48), Manifold.cylinder(0.01, 2.6, 2.6, 48).translate([0, 0, 1.6])])
        piv = piv.rotate([0, 90 * sx, 0]).translate([sx * 28.6, -2.5, 70])
        h = h + piv

    h = h - inner     # hollow it out after everything is added to the outside
    h = h + crush_ribs()

    # ---- the mouth opening under the visor, with a nose notch (45 deg sides)
    m = [(-20.5, RIM_Z - 10), (20.5, RIM_Z - 10), (20.5, VISOR_LOW), (6, VISOR_LOW), (0, VISOR_LOW + 6), (-6, VISOR_LOW), (-20.5, VISOR_LOW)]
    h = h - CrossSection([np.array(m, float)]).extrude(60).rotate([90, 0, 0]).translate([0, -17, 0])

    # ---- ear slots and the antenna pockets (as on the mecha helmet)
    er = v1.EAR_R + EAR_GAP
    for sx in (-1, 1):
        s = CrossSection([np.array(gothic(er, v1.EAR_Z, RIM_Z - 10), float)]).extrude(30).rotate([90, 0, 90])
        h = h - s.translate([19 if sx > 0 else -49, 0, 0])
        pr = v1.ANT_R + 0.7
        pocket = Manifold.cylinder(92.4 - RIM_Z, pr, pr, 64) + Manifold.cylinder(pr, pr, 0.01, 64).translate([0, 0, 92.4 - RIM_Z])
        h = h - pocket.translate([sx * v1.ANT_X, v1.ANT_Y, RIM_Z])

    h = h ^ Manifold.cube([200, 200, 200]).translate([-100, -100, RIM_Z])
    return h, outer


def wall_check(outer):
    """Volume of the inside grown by 1.6 mm that pokes out of the outside (0 = walls are all >= 1.6)."""
    g = v1.shell(CAV + 1.6, 0)[0] + face_pocket(1.6)
    return ((g ^ Manifold.cube([200, 200, 200]).translate([-100, -100, RIM_Z + 8])) - outer).volume()


if __name__ == "__main__":
    import trimesh
    h, outer = build()
    m = h.to_mesh()
    tm = trimesh.Trimesh(m.vert_properties[:, :3], m.tri_verts, process=True)
    if "--botcoords" in sys.argv:
        tm.export(HERE / "pilot_helmet_botcoords.stl")   # for checking the fit against the bots
    p = tm.copy(); p.apply_translation([0, 0, -RIM_Z]); p.apply_scale(SCALE)
    p.export(HERE / "pilot_helmet.stl")
    print("print size", np.round(p.extents, 1).tolist(), "watertight", p.is_watertight,
          "bodies", len(p.split(only_watertight=False)), "vol cm3", round(p.volume / 1000, 2), "thin wall", round(wall_check(outer), 2))
