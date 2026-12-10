"""Boot fit tester: three pairs of Melvin boot pockets at 0.10 / 0.15 / 0.20 mm gap."""
import sys, numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'gablaxy-shuttle'))
from shuttle import rounded_rect, text_top, BOOT_W, BOOT_D, BOOT_R, BOOT_X, POCKET_DEPTH
from manifold3d import Manifold
H = 5.0
gaps = [0.10, 0.15, 0.20]
plate = Manifold.cube([3 * 34 + 4, 30, H]).translate([-53, -12, 0])
for i, g in enumerate(gaps):
    cx = -34 + i * 34
    w, d, r = BOOT_W + 2 * g, BOOT_D + 2 * g, BOOT_R + g
    for sx in (-1, 1):
        plate = plate - rounded_rect(w, d, r).extrude(POCKET_DEPTH + 1).translate([cx + sx * BOOT_X, 0, H - POCKET_DEPTH])
for i, g in enumerate(gaps):
    plate = plate - text_top(f"{g:.2f}", 3.6, -34 + i * 34, 14, H, 0.6)
import trimesh
m = plate.to_mesh(); t = trimesh.Trimesh(m.vert_properties[:, :3], m.tri_verts)
t.export(Path(__file__).resolve().parent / 'boot_fit_test.stl'); print('fit test', t.extents.round(1), t.is_watertight)
