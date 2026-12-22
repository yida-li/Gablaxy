"""Gablaxy Battle Mech MX-1: a big walking battle robot with an open cockpit in its chest that a bot walks
into (Melvin, Yida and the rest of the crew). Boot pockets in the cockpit floor hold the pilot.
Print size in mm (print at 100%), about 21 cm tall. Prints standing up with no supports: the cockpit and the
crotch are pointed 45 deg arches, everything that hangs (fists, shoulder pads, chest, back pack) has a 45 deg
chamfer under it, and the cannon leans 35 deg off vertical."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
from gx import *  # noqa
from manifold3d import Mesh

HERE = Path(__file__).resolve().parent
S2 = np.sqrt(2)

# cockpit: a pointed arch tunnel, open at the front
CW = 28.0                 # half width inside (Melvin is 47.3 mm wide with his arms, Yida 54)
SPRING = 87.0             # straight walls this high above the floor, then 45 deg to a point (apex 92 mm up)
FLOOR = 74.0              # top of the cockpit floor
CY0, CY1 = -31.0, 24.0    # cockpit front (open) and back wall: deep enough for a pilot in a helmet
TX, TY0, TY1 = 32.0, -31.0, 28.0   # torso half width, front, back
TOP = FLOOR + SPRING + CW + 8.0     # top of the torso
RAISE = SPRING - 66.0     # the cockpit was made 21 mm taller for helmets: the arms and back pack move up with the chest
# the window: a separate plate that slides down through a slot in the top of the chest, in front of the pilot
WY0, WY1 = -27.8, -25.4   # the slot (the Pilot Helmet's visor reaches y = -24.9)
WT, WCL = 2.0, 0.2        # window thickness and clearance each side
WGROOVE = 1.5             # how far the slot reaches into the cockpit side walls


def hang(x0, x1, y0, y1, z0, z1, inset):
    """A block that hangs in the air with a 45 deg chamfer all round its bottom."""
    ix = min(inset, (x1 - x0) / 2 - 0.05)   # thin blocks get a steeper (still printable) chamfer
    iy = min(inset, (y1 - y0) / 2 - 0.05)
    return hull(box(x0, x1, y0, y1, z0 + inset, z1), box(x0 + ix, x1 - ix, y0 + iy, y1 - iy, z0, z0 + 0.01))


def dot(x, y, z):
    return cyl(0.01, 0.05, seg=8).translate([x, y, z])


def ball_on_cone(r, c, seg=40):
    return hull(sph(r, c, seg), dot(c[0], c[1], c[2] - r * S2))


def star(r_out, r_in, n=5):
    pts = [((r_out if i % 2 == 0 else r_in) * np.sin(np.pi * i / n), (r_out if i % 2 == 0 else r_in) * np.cos(np.pi * i / n)) for i in range(2 * n)]
    return poly(pts)


CHX = 41.0                          # chest half width at the shoulders: a V-shaped torso
CHZ = TOP - 20                      # the chest reaches full width here


def hw(z):
    """Half width of the front of the torso at height z (it widens from the waist to the chest)."""
    return TX + (CHX - TX) * min(max((z - FLOOR) / (CHZ - FLOOR), 0), 1)


def legs():
    m = Manifold()
    for sx in (-1, 1):
        x0, x1 = sorted((sx * 5.0, sx * 30.0))
        xi, xo = (x1, x0) if sx < 0 else (x0, x1)                         # inner and outer side
        bo = xo + sx * 5.0                                                # boots stick out past the legs
        m = m + box(*sorted((xi - sx * 1, bo)), -29, 21, 0, 12)            # big boots, toes forward
        # shins flare out to wide calves at the bottom, 45 deg or steeper
        m = m + hull(box(x0, x1, -16, 18, 40, 56), box(*sorted((xi, xo + sx * 4.0)), -17, 19, 12, 20))
        # toe armour: a sloped wedge on top of the boot
        m = m + hull(box(*sorted((xi + sx * 2, bo - sx * 2)), -29, -17, 12, 12.01), box(*sorted((xi + sx * 2, xo)), -18, -17, 12, 22))
        # pointed knee armour: a wedge that sticks out at the knee, 45 deg below
        xm = (x0 + x1) / 2
        m = m + hull(box(x0 + 2, x1 - 2, -16.1, -16, 32, 54), box(xm - 4, xm + 4, -24, -23.9, 39, 48))
        # heel thruster on the back of each boot
        m = m + hull(box(x0 + 5, x1 - 5, 21, 25, 0, 8), box(x0 + 7, x1 - 7, 21, 22, 0, 11))
    # hips: one block over both legs, with a pointed arch between the legs that reaches up into it
    m = m + box(-30, 30, -16, 18, 52, 60)
    m = m - door_cut(5.0, 52.5, -1, -40, 40)
    # a narrow waist: the hips slope in, the torso slopes back out at 45 deg
    m = m + hull(box(-30, 30, -16, 18, 59, 60), box(-23, 23, -23, 20, 66, 66.5))
    # hip skirt plates on the front, steep bottoms
    for sx in (-1, 1):
        x0, x1 = sorted((sx * 7.0, sx * 28.0))
        m = m + hang(x0, x1, -19, -16, 46, 60, 3)
    m = m - text_front("MX-1", 4.5, 17.5, -16, 26.5, 0.8)
    return m


def torso():
    # V-shaped torso: narrow at the waist, wide at the chest, on a 45 deg chamfer over the waist
    t = hull(box(-CHX, CHX, TY0, TY1, CHZ, TOP), box(-TX, TX, TY0, TY1, FLOOR, FLOOR + 0.01),
             box(-23, 23, -23, 20, 66, 66.01))
    # the cockpit: pointed arch tunnel from the open front to the back wall
    t = t - door_cut(CW, FLOOR + SPRING, FLOOR, CY0 - 3, CY1)
    t = t - boot_pockets(FLOOR, 0.0, 0.0)
    # the window slot: from the top of the chest down into the cockpit floor, into grooves in the side walls
    t = t - box(-CW - WGROOVE, CW + WGROOVE, WY0, WY1, FLOOR - 1.5, TOP + 1)
    # a raised frame round the cockpit opening
    outer = poly(gothic(CW + 3.5, FLOOR + SPRING, FLOOR)).extrude(2.0).rotate([90, 0, 0]).translate([0, TY0, 0])
    inner = poly(gothic(CW, FLOOR + SPRING, FLOOR - 1)).extrude(4.0).rotate([90, 0, 0]).translate([0, TY0 + 1, 0])
    # the frame's two bottom ends are cut at 45 deg so they grow out of the chest front instead of hanging
    # below it (thin wedges under them printed as ragged slivers)
    foot = hull(box(-50, 50, TY0 - 0.01, TY0, FLOOR - 5, FLOOR), box(-50, 50, TY0 - 5, TY0 - 4.99, FLOOR - 5, FLOOR + 5))
    t = t + ((outer - inner) - foot)
    # angular chest armour beside the cockpit arch, following the V of the torso, with slanted vents
    sz = FLOOR + SPRING
    for sx in (-1, 1):
        z0 = sz - 6
        tri = [(hw(z0) - 0.4, z0), (CHX - 0.4, CHZ), (CHX - 0.4, TOP - 1), (hw(z0) - 0.4 - (TOP - 1 - z0), TOP - 1)]
        plate = poly([(sx * x, z) for x, z in tri]).extrude(2.5).rotate([90, 0, 0]).translate([0, TY0, 0])
        for k in range(3):
            zs = TOP - 9 - k * 5
            xa, xb = sorted((sx * (CHX - 2), sx * (CHX - 11)))
            plate = plate - hull(box(xa, xb, TY0 - 0.5, TY0 + 0.5, zs, zs + 0.4), box(xa, xb, TY0 - 3, TY0 - 2.4, zs, zs + 3.0))
        t = t + plate
    return t


PIN_R, PIN_CL = 3.0, 0.0      # pins that join the arms and the shield to the body: 0.0 mm gap, a press fit
J = CHX + 0.5                # inner face of the arms, where they meet the shoulder joints
PZ = TOP - 32                # the shoulder pads' sloped undersides start here at the joint, rising 45 deg outward
JOINT_Z0 = 133.0             # the shoulder joint blocks on the chest sides reach down to here
ARM_PINS = [(1.0, 147.0), (1.0, 159.0)]   # y, z of the two pins through each shoulder joint
SHIELD_PIN = (1.0, 98 + RAISE)            # y, z of the pin through the left forearm into the shield
PIN_IN = 7.0                 # how deep each pin goes into each part


def hang2(x0, x1, y0, y1, z0, z1, inset, top=None):
    """A block with a 45 deg chamfer under it and, if asked, over it as well."""
    top = inset if top is None else top
    assert z1 - z0 > inset + top, "block too short for its chamfers"
    ix, iy = min(inset, (x1 - x0) / 2 - 0.05), min(inset, (y1 - y0) / 2 - 0.05)
    tx, ty = min(top, (x1 - x0) / 2 - 0.05), min(top, (y1 - y0) / 2 - 0.05)
    return hull(box(x0 + ix, x1 - ix, y0 + iy, y1 - iy, z0, z0 + 0.01), box(x0, x1, y0, y1, z0 + inset, z1 - top),
                box(x0 + tx, x1 - tx, y0 + ty, y1 - ty, z1 - 0.01, z1))


def side_pin_hole(x_face, y, z, depth, out):
    """A horizontal pin hole into a face at x_face, going in direction out (+1 or -1), with a 45 deg pointed top
    (a teardrop), so it prints standing up without a flat ceiling."""
    r = PIN_R + PIN_CL
    x0, x1 = sorted((x_face - out * 1.0, x_face + out * depth))
    c = cyl(x1 - x0, r, r, 48).rotate([0, 90, 0]).translate([x0, y, z])
    return hull(c, box(x0, x1, y - 0.05, y + 0.05, z + r * S2 - 0.05, z + r * S2))


def shoulders():
    """On the body: a joint block on each side of the chest that the arm pins onto, and the shoulder pad over it.
    The pad's underside rises 45 deg out from the joint, so the pad grows out of the body as it prints."""
    m = Manifold()
    for sx in (-1, 1):
        def bx(a, b):
            return tuple(sorted((sx * a, sx * b)))
        jo = J - 0.3                                                                      # 0.3 mm gap to the arm
        m = m + hull(box(*bx(28, 36.5), -17, 19, JOINT_Z0, JOINT_Z0 + 0.01), box(*bx(28, jo), -17, 19, JOINT_Z0 + 5, PZ + 1))
        xo = CHX + 21
        m = m + hull(box(*bx(CHX - 4, jo), -17, 19, PZ, TOP - 2), box(*bx(xo - 0.01, xo), -17, 19, PZ + (xo - jo), TOP - 2))
        ra, rb = bx(CHX + 15, CHX + 19)
        xa, xb = bx(CHX - 2, CHX + 19)
        m = m + hull(box(xa, xb, -15, 17, TOP - 2, TOP - 1.99), box(ra, rb, -12, 14, TOP + 8, TOP + 8.01))
        for y, z in ARM_PINS:
            m = m - side_pin_hole(sx * jo, y, z, PIN_IN + 0.5, -sx)
    return m


def arm(sx):
    """One arm, a separate piece: upper arm, forearm, elbow guard, fist. It prints standing on its flat-bottomed fist;
    its top follows the slope under the shoulder pad."""
    def bx(a, b):
        return tuple(sorted((sx * a, sx * b)))
    m = box(*bx(J, CHX + 13), -9, 11, 108 + RAISE, TOP)                                 # upper arm (top cut below)
    m = m + hang(*bx(J, CHX + 16), -12, 14, 86 + RAISE, 110 + RAISE, 4)                 # forearm, its chamfer starts on the fist
    ga, gb = bx(CHX + 1, CHX + 15)
    m = m + hull(box(ga, gb, 10, 14, 98 + RAISE, 98.01 + RAISE), box(ga, gb, 11, 18, 102 + RAISE, 116 + RAISE))  # elbow guard
    xa, xb = bx(CHX + 2, CHX + 14)
    m = m + box(xa, xb, -8, 10, 72 + RAISE, 87 + RAISE)                                   # fist, flat bottom
    for z in (76 + RAISE, 80 + RAISE):                                                    # knuckle lines, 45 deg tops
        m = m - hull(box(xa + 1, xb - 1, -9, -7.2, z, z + 0.01), box(xa + 1, xb - 1, -9, -7.99, z + 0.8, z + 0.81))
    m = m + cyl(36, 1.9, 1.9, 24).translate([sx * (CHX + 7), -10.2, 110 + RAISE])        # hydraulic piston
    m = m + hang(*bx(CHX + 4, CHX + 10), -11.6, -9, 112 + RAISE, 116 + RAISE, 1.2)       # piston clamp
    for z in (124 + RAISE, 129 + RAISE, 134 + RAISE):                                     # vents on the outside
        x = sx * (CHX + 13)
        xi = x - sx * 0.7                                                                 # 0.7 deep, 45 deg top
        m = m - hull(box(*sorted((xi, x + sx)), -6, 8, z, z + 0.01), box(*sorted((x - sx * 0.01, x + sx)), -6, 8, z + 0.7, z + 0.71))
    # the top follows the pad's 45 deg underside, 0.3 mm below it
    cut = hull(box(*bx(J - 1, J - 0.99), -30, 30, PZ - 0.3 - 1, 300), box(*bx(CHX + 40, CHX + 40.01), -30, 30, PZ - 0.3 + (CHX + 40 - J), 300))
    m = m - cut
    for y, z in ARM_PINS:
        m = m - side_pin_hole(sx * J, y, z, PIN_IN + 0.5, sx)
    if sx < 0:
        y, z = SHIELD_PIN
        m = m - side_pin_hole(-CHX - 16, y, z, PIN_IN + 0.5, 1)
    return m


def arm_shield():
    """The shield for the left forearm, a separate piece: a pointed plate with a star, pinned to the forearm."""
    sh = hull(box(-CHX - 21, -CHX - 16, -22, 22, 96 + RAISE, 124 + RAISE), box(-CHX - 21, -CHX - 16, -0.5, 0.5, 74 + RAISE, 74.01 + RAISE))
    sh = sh - star(8, 3.4).extrude(2).rotate([0, -90, 0]).translate([-CHX - 20.2, 0, 108 + RAISE])
    y, z = SHIELD_PIN
    r = PIN_R + PIN_CL
    hole = cyl(1.8 + 1, r, r, 48) + cyl(r, r, 0.01, 48).translate([0, 0, 1.8 + 1])
    return sh - hole.rotate([0, -90, 0]).translate([-CHX - 16 + 1, y, z])


def pin(length):
    """A loose pin with a 0.6 mm chamfer at each end, printed standing up."""
    c = 0.6
    return hull(cyl(0.01, PIN_R - c, PIN_R - c, 48), cyl(length - 2 * c, PIN_R, PIN_R, 48).translate([0, 0, c]),
                cyl(0.01, PIN_R - c, PIN_R - c, 48).translate([0, 0, length - 0.01]))


def arms():
    """Everything on the body's shoulders that is not a pad: the cannon on the right shoulder."""
    m = Manifold()
    # right shoulder: a cannon that leans forward 35 deg off vertical
    tilt = np.radians(35)
    d = np.array([0, -np.sin(tilt), np.cos(tilt)])
    base = np.array([CHX + 6, 6.0, TOP + 3])
    tip = base + 38 * d
    barrel = hull(sph(4.2, base, 40), sph(3.6, tip, 40))
    bore = hull(sph(1.8, tip + 6 * d, 24), sph(1.8, tip - 10 * d, 24))
    m = m + hull(box(CHX, CHX + 12, -2, 14, TOP + 2, TOP + 10), box(CHX + 2, CHX + 10, 0, 12, TOP, TOP + 0.01)) + barrel - bore
    return m


def back():
    m = hull(box(-20, 20, TY1, TY1 + 12, 124 + RAISE, TOP - 4), box(-20, 20, TY1, TY1 + 0.01, 112 + RAISE, 113 + RAISE))
    for sx in (-1, 1):
        c = (sx * 10.0, TY1 + 7.0)
        m = m + cyl(5.5, 1.0, 6.0, 48).translate([c[0], c[1], 108 + RAISE])       # nozzle tapering down (42 deg)
        m = m + hull(box(c[0] - 1, c[0] + 1, TY1 - 1, TY1, 100 + RAISE, 101 + RAISE),
                     box(c[0] - 1, c[0] + 1, TY1 + 6, TY1 + 8, 108 + RAISE, 109 + RAISE))   # web holding the nozzle tip
        m = m + cyl(4, 6.0, 6.0, 48).translate([c[0], c[1], 113.5 + RAISE])       # nozzle ring
        m = m + cyl(12, 4.2, 4.2, 48).translate([c[0], c[1], 117 + RAISE])        # thruster body up into the pack
        # wing fins sweeping up and out behind the shoulders (bottom edge 60 deg)
        xa, xb = sorted((sx * 18.0, sx * 19.0))
        fa, fb = sorted((sx * 46.0, sx * 48.0))
        m = m + hull(box(xa, xb, TY1 + 6, TY1 + 9, 134 + RAISE, 160 + RAISE), box(fa, fb, TY1 + 6.5, TY1 + 8.5, TOP + 18, TOP + 22))
    # vents on the back pack
    for z in (136 + RAISE, 142 + RAISE, 148 + RAISE, 154 + RAISE):
        m = m - hull(box(-14, 14, TY1 + 11.2, TY1 + 13, z, z + 0.4), box(-14, 14, TY1 + 12.9, TY1 + 13, z, z + 2.3))
    return m


def head():
    m = box(-10, 10, -6, 12, TOP, TOP + 4)                                # neck
    m = m + hull(box(-15, 15, -13, 15, TOP + 10, TOP + 22), box(-12, 12, -10, 12, TOP + 25, TOP + 25.01),
                 box(-10, 10, -6, 12, TOP + 4, TOP + 4.01))                # head, 45 deg chin down to the neck
    m = m - hull(box(-12, 12, -14, -11.5, TOP + 12, TOP + 14.5), box(-12, 12, -14, -13.9, TOP + 12, TOP + 16.9))  # visor slit
    for sx in (-1, 1):                                                    # two lights in the visor
        m = m + cyl(2.2, 1.7, 1.7, 24).rotate([90, 0, 0]).translate([sx * 5.5, -11.5, TOP + 14])
    for sx in (-1, 1):                                                    # cheek guards
        ca, cb = sorted((sx * 15, sx * 17.5))
        m = m + hull(box(ca, cb, -12, 6, TOP + 12.5, TOP + 22), box(*sorted((sx * 14.5, sx * 14.55)), -12, 6, TOP + 9.5, TOP + 22))   # starts inside the chin
    # a crest along the middle of the head, rising toward the back
    m = m + hull(box(-1.2, 1.2, -9, -7, TOP + 25, TOP + 25.5), box(-1.2, 1.2, 4, 10, TOP + 25, TOP + 33))
    for sx in (-1, 1):                                                    # antennae, like Melvin's
        x = sx * 8.0
        m = m + cyl(8, 1.2, 1.2, 24).translate([x, 4, TOP + 24])
        m = m + ball_on_cone(2.4, (x, 4, TOP + 33.5))
    return m


def window():
    """The slide-in window: a flat plate (print it lying down, in clear PETG or PLA) with a lip that rests on top of the chest."""
    w = CW + WGROOVE - 0.3
    y0, y1 = WY0 + WCL, WY0 + WCL + WT
    m = box(-w, w, y0, y1, FLOOR - 1.3, TOP)
    m = m + box(-12, 12, TY0 + 1, y1, TOP, TOP + 2.5)                     # lip, to lift it out
    m = m - box(-6, 6, TY0 + 0.5, TY0 + 2.2, TOP + 1.2, TOP + 1.8)        # finger groove on the lip
    return m


PILOT_Z = FLOOR - POCKET                 # the pilot's soles
VISOR = (PILOT_Z + 41.0, PILOT_Z + 66.0)  # the slit shows the face: eyes and mouth


def shield():
    """The armour shield: the same slide-in plate (print it in black), solid except a visor slit at the pilot's face.
    Engraved, not raised, so it still slides through the slot."""
    m = window()
    y0 = WY0 + WCL
    z0, z1 = VISOR
    m = m - hull(box(-21, 21, y0 - 1, y0 + WT + 1, z0 + 2, z1 - 2), box(-23, 23, y0 - 1, y0 + WT + 1, z0 + 4, z1 - 4))
    e = 0.6                                                               # engraving depth
    def cut(x0, x1, za, zb):
        return box(x0, x1, y0 - 1, y0 + e, za, zb)
    # a frame line round the visor
    for zz in (z0 - 2.5, z1 + 1.7):
        m = m - cut(-24, 24, zz, zz + 0.8)
    for sx in (-1, 1):
        m = m - cut(*sorted((sx * 24, sx * 24.8)), z0 - 2.5, z1 + 2.5)
    # lower armour: three horizontal plates with a centre seam
    for zz in (FLOOR + 14, FLOOR + 28, FLOOR + 40):
        m = m - cut(-24, 24, zz, zz + 0.8)
    m = m - cut(-0.4, 0.4, FLOOR + 1, z0 - 2.5)
    # upper armour: a chevron above the visor
    for sx in (-1, 1):
        m = m - hull(cut(*sorted((sx * 0.1, sx * 0.9)), z1 + 10, z1 + 11), cut(*sorted((sx * 15, sx * 15.8)), z1 + 4, z1 + 5))
    # rivets in the corners of the lower armour
    for sx in (-1, 1):
        for zz in (FLOOR + 6, FLOOR + 21, FLOOR + 34):
            m = m - cyl(e + 1, 1.0, 1.0, 24).rotate([90, 0, 0]).translate([sx * 20, y0 + e, zz])
    return m


# --- three pieces: legs, body, head -------------------------------------------------------------------
LIFT = 12.0               # longer legs: the cockpit sits 12 mm higher than in the one-piece mech
KNEE_CUT = 50.0           # the legs are stretched here (between the knee armour and the hips)
SPLIT = 60.0 + LIFT       # legs | body: the top of the hips
PEG_R, PEG_H, PEG_CL = 4.0, 8.0, 0.0           # pegs and their holes: 0.0 mm gap, a press fit (0.25 was loose on the MK4S)
LEG_PEGS = [(-16.0, 1.0), (16.0, 1.0)]          # one peg on top of each leg
HEAD_PEG = (0.0, 3.0)


def legs_long():
    """legs() with LIFT mm more leg: every point above KNEE_CUT moves up, so the walls there just get taller."""
    def lift(v):
        v = np.array(v, dtype=np.float64)
        v[:, 2] = np.where(v[:, 2] > KNEE_CUT, v[:, 2] + LIFT, v[:, 2])
        return v
    return legs().warp_batch(lift)


def peg(x, y, z):
    """A peg standing on z, with a 1 mm chamfer on top."""
    return cyl(PEG_H - 1, PEG_R, PEG_R, 48).translate([x, y, z]) + cyl(1, PEG_R, PEG_R - 1, 48).translate([x, y, z + PEG_H - 1])


def peg_hole(x, y, z, up=True):
    """The hole for a peg whose base is at z. Its end is a 45 deg cone, so it prints without a flat ceiling."""
    r, h = PEG_R + PEG_CL, PEG_H + 0.6
    if up:
        return cyl(h + 0.01, r, r, 48).translate([x, y, z - 0.01]) + cyl(r, r, 0.01, 48).translate([x, y, z + h])
    return cyl(h + 0.01, r, r, 48).translate([x, y, z - h])


def pieces():
    up = [0, 0, LIFT]
    lg = legs_long()
    legs_p = (lg ^ box(-200, 200, -200, 200, -1, SPLIT))
    for x, y in LEG_PEGS:
        legs_p = legs_p + peg(x, y, SPLIT)
    above = sum((c for c in (lg ^ box(-200, 200, -200, 200, SPLIT, 400)).decompose() if c.volume() > 1), Manifold())  # no slivers
    body = above + (torso() + shoulders() + arms() + back()).translate(up)
    for x, y in LEG_PEGS:
        body = body - peg_hole(x, y, SPLIT)
    t = TOP + LIFT
    body = body + peg(HEAD_PEG[0], HEAD_PEG[1], t)
    hd = head().translate(up) - peg_hole(HEAD_PEG[0], HEAD_PEG[1], t)
    arms_p = [arm(-1).translate(up), arm(1).translate(up)]
    return legs_p, body, hd, arms_p, arm_shield().translate(up)


def build():
    return legs() + torso() + shoulders() + arms() + arm(-1) + arm(1) + arm_shield() + back() + head()


def flat(m):
    """Move a piece to the middle of the bed, standing on z = 0."""
    b = m.bounding_box()
    return m.translate([-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, -b[2]])


if __name__ == "__main__":
    legs_p, body, hd, arms_p, ash = pieces()
    m = legs_p + body + hd + arms_p[0] + arms_p[1] + ash
    report(m, HERE / "mech.stl")            # assembled, for the renders and the Print Lab (print the pieces)
    report(flat(legs_p), HERE / "mech_legs.stl")
    report(flat(body), HERE / "mech_body.stl")
    report(flat(hd), HERE / "mech_head.stl")
    # the arms print standing on their fists; the arm shield lies on its inner face
    report(flat(arms_p[0]), HERE / "mech_arm_left.stl")
    report(flat(arms_p[1]), HERE / "mech_arm_right.stl")
    report(flat(ash.rotate([0, 90, 0])), HERE / "mech_arm_shield.stl")
    pins = Manifold()
    for i, length in enumerate([2 * PIN_IN + 0.3] * 4 + [PIN_IN + 1.8]):
        pins = pins + pin(length - 0.6).translate([i * 10.0, 0, 0])
    report(flat(pins), HERE / "mech_pins.stl")
    parts = {"legs": legs_p, "body": body, "head": hd, "left arm": arms_p[0], "right arm": arms_p[1], "arm shield": ash}
    ks = list(parts)
    for i in range(len(ks)):
        for j in range(i + 1, len(ks)):
            v = (parts[ks[i]] ^ parts[ks[j]]).volume()
            if abs(v) > 0.01:
                print(f"  overlap {ks[i]} / {ks[j]}: {v:.2f} mm3")
    print("piece overlaps checked")
    w = shield().translate([0, 0, LIFT])
    win = window().translate([0, 0, LIFT])
    print("shield in its slot, overlap with the mech (mm3):", round((m ^ w).volume(), 3))
    # the shield and window are saved lying flat, back face down, ready to print
    report(flat(shield().rotate([-90, 0, 0])), HERE / "shield.stl")
    # where the shield sits in mech.stl, for the Print Lab (print shield.stl). Not report(): that drops it to z = 0
    ws = w.to_mesh()
    trimesh.Trimesh(ws.vert_properties[:, :3], ws.tri_verts).export(HERE / "shield_in_place.stl")
    report(flat(window().rotate([-90, 0, 0])), HERE / "window.stl")
    print("pilot fit with the shield in (mm3 overlap, 0 = fits):", fit_check(m + w, FLOOR + LIFT))
    print("pilot fit with the window in:", fit_check(m + win, FLOOR + LIFT, keys=["melvin", "yida"]))
    # a pilot in a helmet: each helmet worn by the pilot (40.29 mm up, as in the Print Lab) must not touch the mech or the shield
    for hk, f in [("mecha helmet", "mini-helmet-mecha/mecha_helmet_C.stl"), ("pilot helmet", "mini-helmet-pilot/pilot_helmet.stl")]:
        t = trimesh.load(HERE.parent / f)
        h = Manifold(Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))
        h = h.translate([0, 0, FLOOR + LIFT - POCKET + 40.29])
        print(f"{hk} on the pilot, overlap with mech + shield (mm3):", round((h ^ (m + w)).volume(), 2), "  with the window:", round((h ^ (m + win)).volume(), 2))
