"""Gablaxy Escape Pod E-1: a one-bot capsule. A crew bot stands inside on two exact-size boot pockets,
looking out through a tall pointed door. Print size in mm (print at 100%).
Prints upright with no supports: the base flares out at 45 deg, the walls are vertical, the inside roof
is a 45 deg cone and the door has a pointed top, so nothing has to bridge."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa

HERE = Path(__file__).resolve().parent
FLOOR = 5.0                  # floor top; boots sit 3.5 mm down in their pockets
R_IN, R_OUT = 33.5, 36.0     # inside and outside radius of the capsule wall
WALL_TOP_IN = 66.0           # inside: vertical to here, then a 45 deg cone (apex 99.5)
WALL_TOP_OUT = 72.0          # outside: vertical to here, then a 45 deg cone, cut flat at TOP
TOP = 101.0
DOOR_HW, DOOR_SPRING = 31.0, 68.0     # door half-width and where its pointed top starts


def build():
    out = cyl(WALL_TOP_OUT, R_OUT) + cyl(TOP - WALL_TOP_OUT, R_OUT, R_OUT - (TOP - WALL_TOP_OUT)).translate([0, 0, WALL_TOP_OUT])
    skirt = cyl(6.4, R_OUT + 6.4, R_OUT)                       # base flares out at 45 deg
    pod = out + skirt
    # three landing fins (vertical plates), back and front corners, clear of the door
    fin = poly([(R_OUT - 1, 0), (R_OUT + 13, 0), (R_OUT + 13, 9), (R_OUT - 1, 40)]).extrude(3).rotate([90, 0, 0]).translate([0, 1.5, 0])
    for a in (90, 210, 330):
        pod = pod + fin.rotate([0, 0, a])
    # a raised band round the middle, 45 deg underneath
    band = cyl(1.4, R_OUT, R_OUT + 1.4).translate([0, 0, 40]) + cyl(2.2, R_OUT + 1.4).translate([0, 0, 41.4])
    pod = pod + band
    # beacon on top
    pod = pod + cyl(3, 4.5, 3.2).translate([0, 0, TOP - 0.01]) + sph(3.4, (0, 0, TOP + 3.6))
    # the inside: a cylinder, then a 45 deg cone roof
    inner = cyl(WALL_TOP_IN - FLOOR + 0.01, R_IN).translate([0, 0, FLOOR]) + cyl(R_IN, R_IN, 0.01).translate([0, 0, WALL_TOP_IN])
    pod = pod - inner
    # the door, with a raised frame round it
    frame = door_cut(DOOR_HW + 2.6, DOOR_SPRING, FLOOR, -R_OUT - 1.6, 0) ^ (cyl(TOP, R_OUT + 1.4) - cyl(TOP, R_OUT - 0.5))
    frame = frame ^ hull(cyl(0.01, R_OUT + 1.4), cyl(0.01, R_OUT + 1.4).translate([0, 0, WALL_TOP_OUT]),
                         cyl(0.01, R_OUT + 1.4 - (TOP - WALL_TOP_OUT)).translate([0, 0, TOP]))
    pod = pod + frame
    pod = pod - door_cut(DOOR_HW, DOOR_SPRING, FLOOR, -R_OUT - 3, 0)
    # porthole rings on both sides and the name on the back
    for sx in (-1, 1):
        ring = (cyl(2.0, 8.5) - cyl(2.0, 6.0).translate([0, 0, -0.5])).rotate([0, 90 * sx, 0]).translate([sx * (R_OUT - 0.6), 6, 54])
        pod = pod + ring
    # a flat name badge on the back (45 deg underneath), "E-1" engraved in it
    badge = box(-12, 12, R_IN + 0.1, R_OUT + 1.6, 22, 34)
    pod = pod + (hull(badge, badge.translate([0, -4.6, -4.6])) ^ box(-20, 20, R_IN + 0.1, 60, 0, 99))
    # seen from behind, +x is on the left, so "E" goes at +x
    pod = pod - text_back("E", 8, 6.5, R_OUT + 1.6, 28, 0.8) - text_back("1", 8, -6.5, R_OUT + 1.6, 28, 0.8)
    pod = pod - box(-2.4, 2.4, R_OUT + 0.8, R_OUT + 3, 27.3, 28.7)          # the dash
    pod = pod - boot_pockets(FLOOR)
    return pod ^ box(-200, 200, -200, 200, 0, 300)


if __name__ == "__main__":
    m = build()
    report(m, HERE / "escape_pod.stl")
    print("fit (overlap above the floor, mm3):", fit_check(m, FLOOR))
    # walk each bot in through the door: overlap at each step, lifted clear of the floor
    for k in BOTS:
        bot = load_bot(k); bb = bot.bounding_box()
        worst = max(((bot.translate([0, y, FLOOR + 0.2 - bb[2]])) ^ m).volume() for y in range(-90, 1, 5))
        print(f"  {k:9s} through the door: worst overlap {worst:.2f} mm3")
