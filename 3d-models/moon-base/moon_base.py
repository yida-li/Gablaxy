"""Gablaxy Moon Base M-1: a round dome hut on a cratered moon floor. A crew bot walks in through a tall
pointed door and stands inside on two exact-size boot pockets. A flag flies from the top.
Print size in mm (print at 100%). Prints upright, no supports: the floor plate is chamfered at 45 deg,
the wall is vertical, the outside is a dome but the inside roof is a 45 deg cone (no flat ceiling),
the door has a pointed top and the flag's lower edge rises at 45 deg."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa

HERE = Path(__file__).resolve().parent
PLATE_R, FLOOR = 60.0, 5.0       # moon floor: radius and top
R_IN, R_OUT = 47.6, 50.0         # hut wall
WALL_TOP = 48.0                  # the wall is vertical to here (above the floor), then the dome
DOOR_HW, DOOR_SPRING = 31.0, 66.0


def build():
    # moon floor, chamfered edge, with craters round the outside
    plate = hull(cyl(0.01, PLATE_R + FLOOR), cyl(0.01, PLATE_R).translate([0, 0, FLOOR]))
    for a, r, cr in ((20, 55, 3.2), (60, 54, 2.2), (115, 55, 3.6), (160, 54.5, 2.4), (200, 55, 3.0), (245, 55.5, 2.0), (330, 55, 2.8), (295, 54, 2.2)):
        x, y = r * np.cos(np.radians(a)), r * np.sin(np.radians(a))
        plate = plate - sph(cr, (x, y, FLOOR + cr * 0.35))
    z0 = FLOOR
    outer = cyl(WALL_TOP + 0.02, R_OUT).translate([0, 0, z0 - 0.01]) + (sph(R_OUT, (0, 0, z0 + WALL_TOP), 128) ^ box(-99, 99, -99, 99, z0 + WALL_TOP, 300))
    inner = cyl(WALL_TOP, R_IN).translate([0, 0, z0]) + cyl(R_IN, R_IN, 0.01).translate([0, 0, z0 + WALL_TOP - 0.01])
    hut = outer - inner
    # a raised ring where the wall meets the dome, 45 deg underneath
    band = cyl(1.6, R_OUT, R_OUT + 1.6) + cyl(2.0, R_OUT + 1.6).translate([0, 0, 1.6])
    hut = hut + (band - cyl(3.6, R_OUT - 0.6)).translate([0, 0, z0 + WALL_TOP - 3.6])
    # windows: diamonds round the wall (no flat tops)
    win = Manifold.hull_points([(0, -5, 0), (0, 5, 0), (0, 0, 7), (0, 0, -7), (6, -5, 0), (6, 5, 0), (6, 0, 7), (6, 0, -7)])
    for a in (20, 70, 110, 160):
        hut = hut - win.translate([R_OUT - 4, 0, z0 + 30]).rotate([0, 0, a])
    # door with a raised frame
    frame = door_cut(DOOR_HW + 2.6, DOOR_SPRING, z0, -R_OUT - 3, 0) ^ (outer.offset(1.4) if hasattr(outer, "offset") else (cyl(WALL_TOP, R_OUT + 1.4).translate([0, 0, z0]) + (sph(R_OUT + 1.4, (0, 0, z0 + WALL_TOP), 128) ^ box(-99, 99, -99, 99, z0 + WALL_TOP, 300))))
    frame = frame - inner
    hut = hut + frame - door_cut(DOOR_HW, DOOR_SPRING, z0, -R_OUT - 4, 0)
    m = plate + hut
    # flag on top: a pole and a pennant whose lower edge rises at 45 deg
    top = z0 + WALL_TOP + R_OUT
    m = m + cyl(18, 1.6).translate([0, 0, top - 1]) + sph(2.0, (0, 0, top + 17.5))
    pennant = poly([(0, 0), (13, 13), (0, 16)]).extrude(1.6).rotate([90, 0, 0]).translate([1.0, 0.8, top + 1.5])
    m = m + pennant
    # name on the floor in front of the door
    m = m - text_top("MOON BASE M-1", 5.0, 0, -55.0, FLOOR, 0.7)
    m = m - boot_pockets(FLOOR)
    return m


if __name__ == "__main__":
    m = build()
    report(m, HERE / "moon_base.stl")
    print("fit (overlap above the floor, mm3):", fit_check(m, FLOOR))
    for k in BOTS:
        bot = load_bot(k); bb = bot.bounding_box()
        worst = max(((bot.translate([0, y, FLOOR + 0.2 - bb[2]])) ^ m).volume() for y in range(-110, 1, 5))
        print(f"  {k:9s} through the door: worst overlap {worst:.2f} mm3")
