"""Gablaxy Launch Pad L-1: a round two-step pad with hazard stripes and a launch tower. A crew bot stands
in the middle on two exact-size boot pockets, ready for liftoff; the tower's access arm reaches over
behind his head. Print size in mm (print at 100%). Prints flat, no supports: both steps are
chamfered at 45 deg, the tower is vertical with diamond-shaped lattice holes (no flat tops) and the
access arm rises at 45 deg."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa

HERE = Path(__file__).resolve().parent
R1, R2 = 52.0, 40.0          # lower and upper step radius
STEP1, FLOOR = 4.0, 7.0      # step heights; the bot stands on the upper step
TX, TY = -40.0, 22.0         # tower centre (back left)
TW, TOP = 12.0, 96.0


def build():
    pad = hull(cyl(0.01, R1 + 2), cyl(0.01, R1).translate([0, 0, 2]), cyl(STEP1 - 2, R1).translate([0, 0, 2]))
    pad = pad + hull(cyl(0.01, R2 + (FLOOR - STEP1)).translate([0, 0, STEP1 - 0.01]), cyl(0.01, R2).translate([0, 0, FLOOR]))
    # hazard stripes round the lower step, and a target ring on the upper step
    for a in range(0, 360, 15):
        s = box(-1.3, 1.3, R2 + 4.5, R1 + 3, STEP1 - 0.7, STEP1 + 1).rotate([0, 0, 35]).translate([0, 0, 0])
        pad = pad - s.rotate([0, 0, a])
    pad = pad - (cyl(1, 30) - cyl(1, 28)).translate([0, 0, FLOOR - 0.7])
    pad = pad - text_top("L-1", 7, 0, -33.5, FLOOR, 0.7)
    # the tower: a square column with diamond lattice holes on all four faces
    tower = box(TX - TW / 2, TX + TW / 2, TY - TW / 2, TY + TW / 2, STEP1 - 0.01, TOP)
    diamond = Manifold.hull_points([(-3.2, 0, 0), (3.2, 0, 0), (0, 0, 4.2), (0, 0, -4.2), (-3.2, 30, 0), (3.2, 30, 0), (0, 30, 4.2), (0, 30, -4.2)])
    for z in np.arange(14, TOP - 8, 9.5):
        tower = tower - diamond.translate([TX, TY - 15, z]) - diamond.rotate([0, 0, 90]).translate([TX + 15, TY, z])
    tower = tower + hull(box(TX - TW / 2 - 1, TX + TW / 2 + 1, TY - TW / 2 - 1, TY + TW / 2 + 1, TOP - 0.01, TOP + 2),
                         box(TX - TW / 2 + 2, TX + TW / 2 - 2, TY - TW / 2 + 2, TY + TW / 2 - 2, TOP - 3, TOP - 2.99))   # cap, 45 deg under
    tower = tower + cyl(3, 2.6).translate([TX, TY, TOP + 2]) + sph(2.8, (TX, TY, TOP + 6.5))                         # beacon
    # access arm: rises at 45 deg from the tower toward the pad centre, behind the bot's head
    a0 = box(TX + TW / 2 - 1, TX + TW / 2 + 3, TY - 2.5, TY + 2.5, 58, 62)
    a1 = a0.translate([18, 0, 18])
    arm = hull(a0, a1)
    arm = arm + hull(a1, a1.translate([3, 0, 3])).translate([0, 0, 0])
    return pad + tower + arm - boot_pockets(FLOOR)


if __name__ == "__main__":
    m = build()
    report(m, HERE / "launch_pad.stl")
    print("fit (overlap above the floor, mm3):", fit_check(m, FLOOR))
