"""
Write a `_print.stl` next to every full-size bot file, already scaled to 85%, so it loads at 100%.

Every regular crew bot is drawn full size (91.4 mm tall) and prints at 85% (77.7 mm tall).
Loading the full-size file and forgetting the 85% gives a bot that's too big: the helmets,
the saucer and the shuttle won't fit. The `_print.stl` files remove that step.
Mk. II, Mega Melvin and Miao are already written at print size, so they have no `_print` file.

Run after changing any bot:  python3 crew/make_print_files.py   (from 3d-models/)
"""
from pathlib import Path

import trimesh

ROOT = Path(__file__).resolve().parent.parent
SCALE = 0.85
BOT_HEIGHT = 77.69        # every regular bot at print size (91.4 x 0.85)

FILES = [
    "mini-melvin/mini_melvin.stl",
    "mini-marvella/mini_marvella_v3.stl",
    "crew/pro.stl",
    "crew/luma.stl",
    "crew/mindi.stl",
    "crew/murt.stl",
    "crew/zed.stl",
    "mini-yida/yida.stl",
    "mini-mew-sitting/mini_mew_sitting.stl",   # a cat, not a crew bot: 72.7 mm tall
]

for rel in FILES:
    src = ROOT / rel
    m = trimesh.load(src)
    m.apply_scale(SCALE)
    m.apply_translation([0, 0, -m.bounds[0][2]])
    out = src.with_name(src.stem + "_print.stl")
    m.export(out)
    x, y, z = m.extents
    ok = "ok" if "mew" in rel or abs(z - BOT_HEIGHT) < 0.1 else "CHECK HEIGHT"
    print(f"{out.relative_to(ROOT)!s:45s} {x:5.1f} x {y:5.1f} x {z:5.1f} mm  {ok}")
