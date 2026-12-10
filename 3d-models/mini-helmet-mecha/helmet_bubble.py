"""Big bubble space helmet for Mini Melvin / Mini Marvella (base coords, print at 85%).
Same snug inside as the small helmet (rests on the ears, antennae through two holes),
but the outside is a big round dome. Printed upright, rim on the bed, no supports:
the dome narrows going up, the hidden inside roof is 45 deg, and the visor and ear
slot tops are pointed 45 deg arches."""
import sys
from pathlib import Path
import numpy as np
from manifold3d import Manifold, CrossSection
sys.path.insert(0, str(Path(__file__).parent))
import helmet_base as v1

OUT = Path(__file__).parent
RIM_Z = v1.RIM_Z
RX, RY, RZ, CZ = 35, 30, 33, 63


def gothic(half_w, z_spring, bottom):
    """U opening: vertical sides, round shoulders up to 45 deg, then a pointed top."""
    arc = [(half_w * np.cos(a), z_spring + half_w * np.sin(a)) for a in np.radians(np.linspace(0, 45, 12))]
    apex = (0, z_spring + half_w * np.sqrt(2))
    return [(-half_w, bottom), (half_w, bottom)] + arc + [apex] + [(-x, z) for x, z in arc[::-1]]


def build():
    inner, _ = v1.shell(v1.CAV, 0)
    dome = Manifold.sphere(1, 128).scale([RX, RY, RZ]).translate([0, 0, CZ])
    dome = dome ^ Manifold.cube([200, 200, 200]).translate([-100, -100, RIM_Z])
    # neck ring: a band around the bottom, 45 deg top edge
    def ring(z0, h, grow):
        return Manifold.cylinder(h, 1, 1, 128).scale([RX * 0.9 + grow, RY * 0.9 + grow, 1]).translate([0, 0, z0])
    b = RIM_Z
    band = Manifold.batch_hull([ring(b, 4, 1.6), ring(b + 4, 0.01, 1.6), ring(b + 5.6, 0.01, 0)])
    h = (dome + band) - inner

    # visor: big pointed-arch window in the front
    vis = CrossSection([np.array(gothic(21, 66, RIM_Z - 10), float)]).extrude(60).rotate([90, 0, 0]).translate([0, -17, 0])
    h = h - vis
    # ear slots (same as the small helmet)
    er = v1.EAR_R + v1.EAR_GAP
    for sx in (-1, 1):
        s = CrossSection([np.array(gothic(er, v1.EAR_Z, RIM_Z - 10), float)]).extrude(30).rotate([90, 0, 90])
        h = h - s.translate([19 if sx > 0 else -49, 0, 0])
    # antenna holes
    for sx in (-1, 1):
        h = h - Manifold.cylinder(80, v1.ANT_R + 0.7, v1.ANT_R + 0.7, 64).translate([sx * v1.ANT_X, v1.ANT_Y, RIM_Z])
    return h


if __name__ == "__main__":
    import trimesh
    m = build().to_mesh()
    tm = trimesh.Trimesh(m.vert_properties[:, :3], m.tri_verts, process=True)
    tm.export(OUT / "helmet_botcoords.stl")
    print("bounds", np.round(tm.bounds, 1).tolist(), "watertight", tm.is_watertight,
          "bodies", len(tm.split(only_watertight=False)), "vol", round(tm.volume / 1000, 1))
