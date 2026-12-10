"""Boot fit tester: three pairs of Melvin boot pockets, one gap per pair (mm per side).

Run:  python3 boot_fit_test.py                 -> 0.10 / 0.15 / 0.20, boot_fit_test.stl
      python3 boot_fit_test.py 0 0.05 0.10     -> any three gaps, boot_fit_test_0.00-0.05-0.10.stl
"""
import sys, numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'gablaxy-shuttle'))
from shuttle import rounded_rect, text_top, BOOT_W, BOOT_D, BOOT_R, BOOT_X, POCKET_DEPTH
from manifold3d import Manifold
H = 5.0
gaps = [float(a) for a in sys.argv[1:4]] if len(sys.argv) > 1 else [0.10, 0.15, 0.20]
name = 'boot_fit_test.stl' if len(sys.argv) == 1 else 'boot_fit_test_' + '-'.join(f'{g:.2f}' for g in gaps) + '.stl'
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
t.export(Path(__file__).resolve().parent / name); print('fit test', t.extents.round(1), t.is_watertight)
