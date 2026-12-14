"""Shared helpers for the galaxy gear (escape pod, jetpack, moon base, launch pad, planet pals, Blip).
Everything is in print size (mm): load the STLs at 100%. Bots stand 77.7 mm tall; their boots are
11.9 x 17.0 mm (2.1 mm corners) at x = +/-7.65, y = -1.28, the same exact-size pockets as the saucer."""
import math
from pathlib import Path
import numpy as np
import trimesh
from manifold3d import Manifold, CrossSection, FillRule
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

ROOT = Path(__file__).resolve().parent.parent
BOOT_W, BOOT_D, BOOT_R = 11.9, 17.0, 2.1
BOOT_X, BOOT_Y = 7.65, -1.28
POCKET = 3.5            # pocket depth, as on the saucer and shuttle
BOTS = {"melvin": "mini-melvin/mini_melvin.stl", "marvella": "mini-marvella/mini_marvella_v3.stl",
        "yida": "mini-yida/yida.stl", "pro": "crew/pro.stl", "luma": "crew/luma.stl",
        "mindi": "crew/mindi.stl", "murt": "crew/murt.stl", "zed": "crew/zed.stl"}


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def cyl(h, r, r2=None, seg=96):
    return Manifold.cylinder(h, r, r if r2 is None else r2, seg)


def sph(r, c=(0, 0, 0), seg=64):
    return Manifold.sphere(r, seg).translate(list(c))


def hull(*parts):
    return Manifold.batch_hull(list(parts))


def poly(pts):
    pts = np.array(pts, float)
    cs = CrossSection([pts])
    return cs if cs.area() > 0 else CrossSection([pts[::-1]])


def rounded_rect(w, d, r):
    return CrossSection.square([w - 2 * r, d - 2 * r], center=True).offset(r, circular_segments=32)


def text_cs(text, size):
    path = TextPath((0, 0), text, size=size, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    cs = CrossSection([np.asarray(p, float) for p in path.to_polygons() if len(p) >= 3], fillrule=FillRule.EvenOdd)
    x0, y0, x1, y1 = cs.bounds()
    return cs.translate([-(x0 + x1) / 2, -(y0 + y1) / 2])


def text_top(text, size, cx, cy, z_top, depth, angle=0):
    """Text engraved into a flat top face, readable from the front (-y)."""
    return text_cs(text, size).rotate(angle).extrude(depth + 1).translate([cx, cy, z_top - depth])


def text_front(text, size, cx, y_face, cz, depth):
    """Text engraved into a face looking toward -y."""
    return text_cs(text, size).extrude(depth + 1).translate([0, 0, -depth]).rotate([90, 0, 0]).translate([cx, y_face, cz])


def text_back(text, size, cx, y_face, cz, depth):
    """Text engraved into a face looking toward +y, readable from behind."""
    return text_front(text, size, 0, 0, 0, depth).rotate([0, 0, 180]).translate([cx, y_face, cz])


def boot_pockets(z_top, cx=0.0, cy=0.0, depth=POCKET):
    """Two exact-size boot pockets (0.0 mm gap: a press fit, like the saucer)."""
    p = Manifold()
    for sx in (-1, 1):
        p = p + rounded_rect(BOOT_W, BOOT_D, BOOT_R).extrude(depth + 1).translate([cx + sx * BOOT_X, cy + BOOT_Y, z_top - depth])
    return p


def gothic(half_w, z_spring, bottom):
    """Door outline (x, z): vertical sides, then a pointed top at 45 degrees (no bridging)."""
    return [(-half_w, bottom), (half_w, bottom), (half_w, z_spring), (0, z_spring + half_w), (-half_w, z_spring)]


def door_cut(half_w, z_spring, bottom, y0, y1):
    """A door-shaped hole through anything between y0 and y1."""
    return poly(gothic(half_w, z_spring, bottom)).extrude(y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])


def load_bot(key):
    t = trimesh.load(ROOT / BOTS[key])
    return Manifold.from_mesh(_mesh(t)) if hasattr(Manifold, "from_mesh") else _to_manifold(t)


def _to_manifold(t):
    from manifold3d import Mesh
    return Manifold(Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))


def _mesh(t):
    from manifold3d import Mesh
    return Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32))


def fit_check(item, floor_top, cx=0.0, cy=0.0, keys=None):
    """Stand each bot in the pockets and measure how much of it, above the floor, overlaps the item (should be 0)."""
    out = {}
    for k in keys or BOTS:
        bot = load_bot(k)
        bb = bot.bounding_box()
        bot = bot.translate([cx, cy, floor_top - POCKET - bb[2]])
        above = bot ^ box(-300, 300, -300, 300, floor_top + 0.05, 400)
        out[k] = round((above ^ item).volume(), 2)
    return out


def report(m, path):
    """Write the STL and print size, bodies, watertightness and the overhang check (faces steeper than 55 deg down)."""
    mesh = m.to_mesh()
    tm = trimesh.Trimesh(mesh.vert_properties[:, :3], mesh.tri_verts, process=False)
    tm.apply_translation([0, 0, -tm.bounds[0][2]])
    tm.export(path)
    back = trimesh.load(path)
    n, c, a = tm.face_normals, tm.triangles_center, tm.area_faces
    bad = (n[:, 2] < -math.sin(math.radians(55))) & (c[:, 2] > 0.3)
    e = tm.extents
    print(f"{Path(path).name:24s} {e[0]:6.1f} x {e[1]:6.1f} x {e[2]:6.1f} mm  bodies={len(m.decompose())}  "
          f"watertight={back.is_watertight}  vol={tm.volume / 1000:6.1f} cm3  overhang={a[bad].sum():6.1f} mm2")
    return tm
