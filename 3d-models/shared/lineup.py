"""Homepage lineup (3d-models/pla-all-models.jpg): every model in the shop (the Print Lab catalog), in rows by size, in the eight PLA colours.

Run: python3 3d-models/shared/lineup.py out.png   (the layout recipe; it renders with a local three.js studio script, shoot.py, that is not in this repo)
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import trimesh
from shoot import shoot
import printlab_pack as P
M = str(HERE.parent) + '/'
COL = ['f2801d', '2f76d8', 'ff4fa3', '17a596', 'f2c51d', 'd0283a', 'f1f1ec', '44464e']
ROWS = [
    ['pod', 'sleeppod', 'moonbase', 'stomper', 'mech', 'mega', 'bay', 'pad'],
    ['gloop', 'shuttle', 'hornet', 'warship', 'fang', 'tank', 'saucer', 'planets'],
    ['melvin', 'marvella', 'mindi', 'murt', 'zed', 'luma', 'pro', 'yida', 'mk2', 'helmet', 'pilot', 'jetpack',
     'mew', 'miao', 'blip', 'pip', 'sprocket', 'chomp', 'hopper', 'turtle', 'waddle', 'oinky', 'slugger'],
]
missing = set(P.ITEMS) - {k for r in ROWS for k in r}
assert not missing, missing
GAP = [26, 16, 9]
Y = [420, 170, -40]
items, ci = [], 0
for r, row in enumerate(ROWS):
    meshes = [(k, trimesh.load(M + P.ITEMS[k][0])) for k in row]
    width = sum(t.extents[0] for _, t in meshes) + GAP[r] * (len(row) - 1)
    x = -width / 2
    for k, t in meshes:
        b = t.bounds
        cx = x + t.extents[0] / 2
        dx, dy, dz = cx - (b[0][0] + b[1][0]) / 2, Y[r] - (b[0][1] + b[1][1]) / 2, -b[0][2]
        col = COL[ci % 8]; ci += 1
        if col == '44464e' and k in ('mech',):
            col = COL[ci % 8]; ci += 1
        items.append([M + P.ITEMS[k][0], col, dx, dy, 0, 1, dz])
        for key, stl, colour, _ in P.PARTS.get(k, []):
            items.append([M + stl, colour.strip('#'), dx, dy, 0, 1, dz])
        x += t.extents[0] + GAP[r]
out = sys.argv[1] if len(sys.argv) > 1 else M + 'pla-all-models.png'   # saved as pla-all-models.jpg in the repo
shoot([(out, dict(items=items, fov=17, target=[0, 165, 72], az=0, el=27, R=1900), 2800, 1050)])
print(len(items), 'meshes')
