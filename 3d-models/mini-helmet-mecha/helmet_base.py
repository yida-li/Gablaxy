"""Space helmet for Mini Melvin and Mini Marvella (same head).

Designed in the bots' base coordinates (print everything at 85%).
Slides down over the head: the antennae go up through two holes, the ears through
two slots that are open at the bottom, and the open face shows the bot's face.
The helmet rests on the ears (pointed slot tops sit on them), so it self-centres.
Support-free when printed upright, rim on the bed: inside roof is 45 deg, slot and
visor tops are pointed 45 deg arches, and the beacon is a cone.
"""
import sys
from pathlib import Path
import numpy as np
from manifold3d import Manifold, CrossSection

OUT = Path(__file__).parent
HEAD_W, HEAD_D, HEAD_Z1, HEAD_R = 46, 36, 78, 8
EAR_R, EAR_Z = 8, 62
ANT_X, ANT_Y, ANT_R = 11, 2, 3.8          # antenna collar radius (ball is 3.4)

CAV = 0.9      # gap head -> helmet inside (model units; 0.77 mm at 85%)
EAR_GAP = 0.45 # gap ear -> slot
WALL = 2.2
RIM_Z = 48     # bottom of the helmet in bot coordinates

# Snug fit, used by the mecha and pilot helmets (CAV / EAR_GAP above left the mecha helmet loose).
# Model units; x 0.85 at print size.
# Tight fit (zero clearance), used by the mecha and pilot helmets now: the snug fit with ribs was still
# loose on real prints, and the footprint test showed 0.0 mm clearance gives the best press-fit on the MK4S.
TIGHT_CAV = 0.0
TIGHT_EAR_GAP = 0.0
SNUG_CAV = 0.4             # room around the head: 0.34 mm at print size
SNUG_EAR_GAP = 0.15        # room each side of the ears: 0.13 mm, so the slot sides grip the ears
RIB_IN = 0.12              # crush ribs reach 0.12 into the head's sides (0.1 mm) and squash as it goes on
RIB_Y, RIB_W = 9.4, 1.6    # on the flat of the head's sides, just in front of and behind the ear slots
RIB_Z1 = 70.0              # the head's sides are flat from the rim up to here on every regular bot


def crush_ribs(cav=SNUG_CAV, rib_in=RIB_IN):
    """Four thin vertical ribs on the inside side walls. Each is a triangle in plan with its tip
    RIB_IN into the head; it grows from nothing at the rim (a 45 deg lead-in) so it slides on."""
    wall = HEAD_W / 2 + cav + 0.3            # rooted 0.3 into the wall
    tip = HEAD_W / 2 - rib_in
    depth = wall - tip
    ribs = Manifold()
    for sx in (-1, 1):
        for sy in (-1, 1):
            tri = [(wall, -RIB_W / 2), (wall, RIB_W / 2), (tip, 0)]
            r = CrossSection([np.array(tri if sx > 0 else [(-x, y) for x, y in tri[::-1]], float)])
            rib = r.extrude(RIB_Z1 - RIM_Z - depth).translate([0, sy * RIB_Y, RIM_Z + depth])
            foot = Manifold.batch_hull([Manifold.cube([0.01, RIB_W, 0.01], center=True).translate([sx * wall, sy * RIB_Y, RIM_Z]),
                                        r.extrude(0.01).translate([0, sy * RIB_Y, RIM_Z + depth])])
            ribs = ribs + rib + foot
    return ribs


def sphere(r, c):
    return Manifold.sphere(r, 48).translate(c)


def shell(off, ridge_extra):
    """Rounded head box grown by `off`, hulled with a ridge that makes 45 deg roof faces."""
    r = HEAD_R + off
    w, d = HEAD_W / 2 + off, HEAD_D / 2 + off
    pts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = sx * (w - r), sy * (d - r)
            pts.append(sphere(r, [cx, cy, HEAD_Z1 - HEAD_R]))
            pts.append(Manifold.cylinder(1, r, r, 48).translate([cx, cy, RIM_Z - 6]))
    # ridge: 45 deg tangent planes from the top-edge spheres meet here
    cy = HEAD_D / 2 - HEAD_R
    zr = (HEAD_Z1 - HEAD_R) + cy + r * np.sqrt(2) + ridge_extra
    half = (HEAD_W / 2 - HEAD_R) - cy
    pts.append(Manifold.cylinder(2 * half, 0.05, 0.05).rotate([0, 90, 0]).translate([-half, 0, zr]))
    return Manifold.batch_hull(pts), zr


def prism_xz(poly, y0, y1):
    """Extrude a polygon drawn in (x, z) through y0..y1."""
    cs = CrossSection([np.array(poly, float)])
    return cs.extrude(y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0]).mirror([0, 0, 0]) if False else \
        cs.extrude(y1 - y0).rotate([-90, 0, 0]).translate([0, y0, 0]).mirror([0, 0, 1]).mirror([0, 0, 1])


def prism_yz(poly, x0, x1):
    cs = CrossSection([np.array(poly, float)])
    return cs.extrude(x1 - x0).rotate([0, 90, 0]).rotate([0, 0, 0]).translate([x0, 0, 0])


def build():
    inner, zr_in = shell(CAV, 0)
    outer, zr_out = shell(CAV + WALL, 0)
    helmet = outer - inner

    # Open face: straight sides up to the eyes, then a 45 deg pointed top above the brows.
    fx, fz = 20.5, 72.5
    face = [(-fx, RIM_Z - 10), (fx, RIM_Z - 10), (fx, fz), (0, fz + fx), (-fx, fz)]
    cs = CrossSection([np.array(face, float)])
    cut = cs.extrude(40).rotate([90, 0, 0]).translate([0, -HEAD_D / 2 + 1.0, 0])   # from y=-17 toward -Y
    # extrude makes polygon (x,y)->(x,z) after rotating about X by 90: check orientation below
    helmet = helmet - cut

    # Ear slots: open at the bottom, pointed (45 deg) top that rests on the ear.
    er = EAR_R + EAR_GAP
    arc = [(er * np.cos(a), EAR_Z + er * np.sin(a)) for a in np.radians(np.linspace(0, 45, 10))]
    slot = [(-er, RIM_Z - 10), (er, RIM_Z - 10)] + arc + [(0, EAR_Z + er * np.sqrt(2))] + [(-x, z) for x, z in arc[::-1]]
    for sx in (-1, 1):
        s = CrossSection([np.array(slot, float)]).extrude(20).rotate([90, 0, 90])
        s = s.translate([sx * (HEAD_W / 2 - 4) if sx > 0 else -(HEAD_W / 2 + 16), 0, 0])
        helmet = helmet - s

    # Antenna holes.
    for sx in (-1, 1):
        helmet = helmet - Manifold.cylinder(60, ANT_R + 0.7, ANT_R + 0.7, 64).translate([sx * ANT_X, ANT_Y, RIM_Z])

    # Neck seal ring: a slightly thicker band at the rim.
    w = HEAD_W / 2 + CAV + WALL + 1.0
    d = HEAD_D / 2 + CAV + WALL + 1.0
    r = HEAD_R + CAV + WALL + 1.0
    band = Manifold.batch_hull([Manifold.cylinder(3.5, r, r, 48).translate([sx * (w - r), sy * (d - r), RIM_Z])
                                for sx in (-1, 1) for sy in (-1, 1)])
    # band top chamfered 45 deg back into the wall
    band = band + Manifold.batch_hull([Manifold.cylinder(1.0, r - u, r - u, 48).translate([sx * (w - r), sy * (d - r), RIM_Z + 3.5 + u - 1.0])
                                        for sx in (-1, 1) for sy in (-1, 1) for u in (0, 1.0)])
    band = band - inner - cut
    for sx in (-1, 1):
        s = CrossSection([np.array(slot, float)]).extrude(20).rotate([90, 0, 90])
        s = s.translate([sx * (HEAD_W / 2 - 4) if sx > 0 else -(HEAD_W / 2 + 16), 0, 0])
        band = band - s
    helmet = helmet + band

    # Beacon on top: cone + ball, sitting on the ridge.
    zt = zr_out - 0.6
    helmet = helmet + Manifold.cylinder(3, 3.2, 1.6, 48).translate([0, 0, zt]) + sphere(2.4, [0, 0, zt + 3.6])
    # keep the cone's ball support-free: hull it to the cone
    helmet = helmet + Manifold.batch_hull([Manifold.cylinder(0.1, 3.2, 3.2, 48).translate([0, 0, zt]), sphere(2.4, [0, 0, zt + 3.6])])

    return helmet ^ Manifold.cube([200, 200, 200]).translate([-100, -100, RIM_Z])


if __name__ == "__main__":
    import trimesh
    h = build()
    m = h.to_mesh()
    tm = trimesh.Trimesh(m.vert_properties[:, :3], m.tri_verts, process=True)
    tm.export(OUT / "helmet_botcoords.stl")
    print("bounds", np.round(tm.bounds, 2).tolist(), "watertight", tm.is_watertight, "bodies", len(tm.split(only_watertight=False)))
