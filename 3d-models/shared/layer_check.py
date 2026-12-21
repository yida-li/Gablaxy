"""Layer-by-layer print check: slices an STL like the printer does and flags every spot where a layer is not
sitting on the layer below (anything printed onto empty air), allowing at most a 45 deg overhang.

  python3 layer_check.py part.stl [more.stl ...] [--layer 0.15] [--min 2]

Prints each problem spot (height, size, where) and OK when there are none. An ISLAND is a part that starts with
nothing at all under it (it will print as spaghetti); a ledge is a small flat overhang on the side of a part
(usually prints fine when it is short). The exit code is 1 when there is any island."""
import sys, math, argparse
import numpy as np, trimesh
from manifold3d import Manifold, Mesh


def check(path, layer=0.15, min_area=2.0, slack=0.1):
    t = trimesh.load(path)
    t.apply_translation([0, 0, -t.bounds[0][2]])
    m = Manifold(Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))
    reach = layer * math.tan(math.radians(45)) + slack      # how far a layer may stick out past the one below
    prev, z, spots = None, layer / 2, []
    while z < t.bounds[1][2]:
        cur = m.slice(z)
        if prev is not None:
            grown = prev.offset(reach, join_type=1)          # round joins
            loose = cur - grown
            touch = prev.offset(reach + 0.3, join_type=1)
            for g in loose.decompose():
                a = g.area()
                if a >= min_area:
                    b = g.bounds()
                    # island: the whole patch of this layer it belongs to has nothing under it
                    island = all((p ^ touch).area() < 0.05 for p in cur.decompose() if (p ^ g).area() > 0.01)
                    spots.append((z, a, b, island))
        prev, z = cur, z + layer
    # merge spots that continue layer after layer at the same place
    groups = []
    for z, a, b, island in spots:
        for gr in groups:
            if z - gr["z1"] <= layer * 1.5 and not (b[2] < gr["b"][0] or b[0] > gr["b"][2] or b[3] < gr["b"][1] or b[1] > gr["b"][3]):
                gr["z1"], gr["area"], gr["island"] = z, gr["area"] + a, gr["island"] or island
                gr["b"] = (min(b[0], gr["b"][0]), min(b[1], gr["b"][1]), max(b[2], gr["b"][2]), max(b[3], gr["b"][3]))
                break
        else:
            groups.append(dict(z0=z, z1=z, area=a, b=b, island=island))
    return groups


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("stl", nargs="+")
    ap.add_argument("--layer", type=float, default=0.15)
    ap.add_argument("--min", type=float, default=2.0, help="ignore spots smaller than this (mm2 per layer)")
    a = ap.parse_args()
    bad = 0
    for p in a.stl:
        g = check(p, a.layer, a.min)
        isl = [s for s in g if s["island"]]
        msg = "OK" if not g else f"{len(isl)} ISLAND(S) starting on air, {len(g) - len(isl)} small ledge(s)"
        print(f"{p.split('/')[-1]:28s} {msg}")
        for s in g:
            b = s["b"]
            print(f"    {'ISLAND' if s['island'] else 'ledge '} z {s['z0']:6.1f}-{s['z1']:6.1f} mm  x {b[0]:6.1f}..{b[2]:6.1f}  y {b[1]:6.1f}..{b[3]:6.1f}  ({s['area']:.0f} mm2 in total)")
        bad += len(isl)
    sys.exit(1 if bad else 0)
