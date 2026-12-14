"""Gablaxy Jetpack J-1: twin thrusters a crew bot wears on his back. A clip wraps the back half of the
body, exact size (0.0 mm gap, the same press fit as the boot pockets), and stops just behind the arms.
Built in the bots' print-size coordinates (bot standing at z = 0), then dropped to the bed.
Prints upright on the nozzles, no supports: the clip's underside rises at 45 deg toward the front,
the pack is a hull over the thrusters, and the nose cones point up."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa

HERE = Path(__file__).resolve().parent
K = 0.85                                   # bots are drawn full size and printed at 85%
BODY_W, BODY_D, BODY_R = 34 * K, 26 * K, 5 * K     # the body block (28.9 x 22.1, 4.25 corners)
BACK = BODY_D / 2                          # body back face, y = 11.05
WALL = 2.2
CLIP_Z0, CLIP_Z1 = 21.5, 34.5              # the body's straight sides run from z 20.4 to 35.7
FINGER_Y = 4.6                             # the clip stops here, just behind the arms and shoulders
NOZ_X, NOZ_Y, NOZ_R = 7.5, 22.5, 5.5


def clip():
    ring = rounded_rect(BODY_W + 2 * WALL, BODY_D + 2 * WALL, BODY_R + WALL) - rounded_rect(BODY_W, BODY_D, BODY_R)
    c = ring.extrude(CLIP_Z1 - CLIP_Z0).translate([0, 0, CLIP_Z0]) ^ box(-40, 40, FINGER_Y, 40, 0, 99)
    # 45 deg underside: the clip's bottom rises toward the front
    cutter = Manifold.cube([80, 40, 40]).translate([-40, -20, -40]).rotate([-45, 0, 0]).translate([0, BACK + WALL, CLIP_Z0])
    return c - cutter


def thruster(x):
    t = cyl(40, NOZ_R).translate([x, NOZ_Y, 4])
    t = t + cyl(7, NOZ_R, 1.0).translate([x, NOZ_Y, 44])                     # nose cone
    t = t + cyl(4, NOZ_R + 1.3, NOZ_R).translate([x, NOZ_Y, 0])               # nozzle bell, narrowing up
    for z in (16, 32):                                                       # bands, 45 deg underneath
        t = t + cyl(1.0, NOZ_R, NOZ_R + 1.0).translate([x, NOZ_Y, z]) + cyl(1.6, NOZ_R + 1.0).translate([x, NOZ_Y, z + 1])
    return t


def build():
    plate = box(-12, 12, BACK + WALL - 0.01, NOZ_Y - 2, 14, 36)
    core = hull(plate, cyl(32, NOZ_R).translate([-NOZ_X, NOZ_Y, 4]), cyl(32, NOZ_R).translate([NOZ_X, NOZ_Y, 4]))
    base = hull(cyl(4, NOZ_R + 1.3, NOZ_R).translate([-NOZ_X, NOZ_Y, 0]), cyl(4, NOZ_R + 1.3, NOZ_R).translate([NOZ_X, NOZ_Y, 0]))
    m = core + base + thruster(-NOZ_X) + thruster(NOZ_X) + clip()
    # a little star badge on the back, between the thrusters
    star = poly([[(4.5 if i % 2 == 0 else 1.9) * -np.sin(i * np.pi / 5), (4.5 if i % 2 == 0 else 1.9) * np.cos(i * np.pi / 5)] for i in range(10)])
    m = m - star.extrude(1.6).rotate([-90, 0, 0]).translate([0, NOZ_Y + 4.0, 24])
    return m, 0.0


if __name__ == "__main__":
    m, _ = build()
    report(m.translate([0, 0, 0]), HERE / "jetpack.stl")
    for k in BOTS:
        bot = load_bot(k)
        bb = bot.bounding_box(); bot = bot.translate([0, 0, -bb[2]])
        ov = (bot ^ m).volume()
        touch = (bot ^ m.translate([0, -0.15, 0])).volume()
        print(f"  {k:9s} worn: overlap {ov:.2f} mm3, pushed 0.15 mm forward {touch:.2f} mm3 (touching if > 0)")
