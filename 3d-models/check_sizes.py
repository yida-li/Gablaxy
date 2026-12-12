"""
Check that every STL in 3d-models/ is at print size, so every file loads at 100% in PrusaSlicer.

Every regular crew bot must be 77.7 mm tall: the helmets, the saucer, the shuttle, the sleep pod
and the repair bay are all sized for that. A file at 91.4 mm is a full-size design file that
slipped in unscaled (the bots are drawn full size and written at 85%).

Run:  python3 3d-models/check_sizes.py
"""
from pathlib import Path

import trimesh

ROOT = Path(__file__).resolve().parent
BOT_HEIGHT = 77.7
BOTS = ["mini-melvin/mini_melvin.stl", "mini-marvella/mini_marvella_v3.stl", "mini-yida/yida.stl"] + \
       [f"crew/{n}.stl" for n in ("pro", "luma", "mindi", "murt", "zed")]
OLD = {"mini-marvella/mini_marvella.stl": 78.5}   # Marvella v2, a little taller than the rest
BED = (250, 210, 220)     # Prusa MK4S build volume

bad = 0
for rel in BOTS:
    z = trimesh.load(ROOT / rel).extents[2]
    ok = abs(z - BOT_HEIGHT) < 0.1
    bad += not ok
    print(f"{'ok ' if ok else 'BAD'} {rel:40s} {z:5.1f} mm tall" + ("" if ok else f"  (should be {BOT_HEIGHT})"))
for rel, h in OLD.items():
    z = trimesh.load(ROOT / rel).extents[2]
    ok = abs(z - h) < 0.1
    bad += not ok
    print(f"{'ok ' if ok else 'BAD'} {rel:40s} {z:5.1f} mm tall (older version)")
for f in sorted(ROOT.glob("*/*.stl")):
    e = sorted(trimesh.load(f).extents)
    if not all(a <= b for a, b in zip(e, sorted(BED))):
        bad += 1
        print(f"BAD {f.relative_to(ROOT)} doesn't fit the MK4S bed: {e}")
    if min(abs(trimesh.load(f).extents[2] - h) for h in (91.4, 92.4)) < 0.1:
        bad += 1
        print(f"BAD {f.relative_to(ROOT)} is 91.4 mm tall: a full-size design file, not print size")
print("all print size" if not bad else f"{bad} problem(s)")
