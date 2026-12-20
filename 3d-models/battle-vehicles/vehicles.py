"""Three two-seat battle vehicles for the PLA crew (print size, mm). Flat bottoms, no supports:
everything sits on the bed or narrows going up; nothing overhangs more than 45 degrees."""
import sys, math
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent.parent / 'shared'))
from gx import *
from manifold3d import Manifold, CrossSection

def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def plate(pts, z0, z1):
    return poly(pts).extrude(z1 - z0).translate([0, 0, z0])
def frustum(pb, z0, pt, z1):
    return hull(plate(pb, z0, z0 + 0.01), plate(pt, z1 - 0.01, z1))
def octa_y(r, y0, y1, cx, z_bottom=0.0):
    """Octagonal bar along y with a flat face resting at z_bottom."""
    c = Manifold.cylinder(y1 - y0, r, r, 8).rotate([0, 0, 22.5]).rotate([-90, 0, 0])
    return c.translate([cx, y0, z_bottom + r * math.cos(math.pi / 8)])
def octa_hole_y(r, y_face, depth, cx, cz):
    """Octagonal hole into a face looking toward +y, with a 45-degree pointed top (no flat ceiling)."""
    c = Manifold.cylinder(depth + 1, r, r, 8).rotate([0, 0, 22.5]).rotate([90, 0, 0]).translate([cx, y_face + 1, cz])
    tip = r * math.cos(math.pi / 8) + r * math.sin(math.pi / 8)
    return hull(c, box(cx - 0.05, cx + 0.05, y_face - depth, y_face + 1, cz + tip - 0.05, cz + tip))
def bed_cut(m):
    return m ^ box(-300, 300, -300, 300, 0, 400)

# ---------------- 1. HORNET: twin-seat battle drone, seats side by side ----------------
def hornet():
    DECK = 22.0
    b = frustum(rect(-60, 60, -40, 34), 0, rect(-56, 56, -34, 30), DECK)                 # main hull
    b += hull(plate(rect(-40, 40, -40.5, -39.5), 0, DECK - 2), plate(rect(-10, 10, -66, -64), 0, 9))   # nose wedge
    b += sph(6, (0, -52, 8))                                                               # sensor eye on the nose
    b += frustum(rect(-54, 54, -31, -25), DECK - 0.01, rect(-50, 50, -28, -25), DECK + 12)  # armoured windscreen
    b += frustum(rect(-2, 2, 22, 34), DECK - 0.01, rect(-1.5, 1.5, 30, 34), DECK + 22)    # tail fin
    for sx in (-1, 1):                                                                    # twin cannons on the bed
        b += octa_y(3.4, -80, -40, sx * 16) + octa_y(4.6, -84, -78, sx * 16)
    DX, DY, R = 82, 46, 21
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = sx * DX, sy * DY
            arm = hull(plate(rect(sx * 50 - 6, sx * 50 + 6, cy * 0.55 - 6, cy * 0.55 + 6), 0, 0.01),
                       plate(rect(cx - 6, cx + 6, cy - 6, cy + 6), 0, 0.01),
                       plate(rect(sx * 50 - 1.5, sx * 50 + 1.5, cy * 0.55 - 1.5, cy * 0.55 + 1.5), 13.9, 14),
                       plate(rect(cx - 1.5, cx + 1.5, cy - 1.5, cy + 1.5), 11.9, 12))
            duct = (cyl(13, R, R - 1.5).translate([cx, cy, 0]) - cyl(20, R - 4, R - 4).translate([cx, cy, -1]))
            fan = cyl(10, 5, 4).translate([cx, cy, 0])
            for a in (0, 60, 120):
                fan += box(-R + 3, R - 3, -1.2, 1.2, 0, 3.5).rotate([0, 0, a + 15]).translate([cx, cy, 0])
            b += arm + duct + fan
    b -= boot_pockets(DECK, -28, 0) + boot_pockets(DECK, 28, 0)
    b -= text_back("HORNET", 7, 0, 33.2, 11, 0.7)
    return bed_cut(b), DECK, [(-28, 0), (28, 0)]

# ---------------- 2. FANG: strike fighter, pilot in front, gunner behind ----------------
def fang():
    DECK = 20.0
    b = frustum(rect(-28, 28, -40, 72), 0, rect(-22, 22, -36, 68), DECK)                 # fuselage
    b += hull(plate(rect(-28, 28, -40.5, -39.5), 0, 0.01), plate(rect(-22, 22, -37, -36), DECK - 0.01, DECK),
              plate(rect(-3, 3, -100, -98), 0, 6))                                         # arrowhead nose
    b += frustum(rect(-20, 20, -37, -31), DECK - 0.01, rect(-17, 17, -34, -31), DECK + 11)  # windscreen
    for sx in (-1, 1):
        b += hull(plate(rect(sx * 24 - 2, sx * 24 + 2, -22, 58), 0, 6),
                  plate(rect(sx * 80 - 2, sx * 80 + 2, 40, 62), 0, 3))                    # swept wing
        pod = octa_y(4.2, 8, 66, sx * 83)
        pod += hull(octa_y(4.2, 8, 8.5, sx * 83), plate(rect(sx * 83 - 1, sx * 83 + 1, -10, -8), 0, 2))
        b += pod                                                                           # wingtip weapon pod
        b += octa_y(3.0, -66, -30, sx * 30) + octa_y(3.6, -66, -60, sx * 30)               # nose cannons
        nac = octa_y(12, 46, 88, sx * 17)                                                  # engine nacelle
        nac -= octa_hole_y(7.5, 88, 6, sx * 17, 12 * math.cos(math.pi / 8))
        b += nac
        lean = math.tan(math.radians(15)) * 26
        b += hull(plate(rect(sx * 17 - 1.6, sx * 17 + 1.6, 58, 86), 21.9, 22),
                  plate(rect(sx * (17 + lean) - 1.2, sx * (17 + lean) + 1.2, 76, 88), 47.9, 48))  # canted tail fin
    b -= boot_pockets(DECK, 0, -12) + boot_pockets(DECK, 0, 30)
    b -= text_top("FANG", 7, -50, 42, 4.6, 0.6) + text_top("F-2", 7, 50, 42, 4.6, 0.6)
    return bed_cut(b), DECK, [(0, -12), (0, 30)]

# ---------------- 3. STOMPER: two-legged battle walker, seats side by side ----------------
def stomper():
    HIP, DECK = 46.0, 78.0
    b = Manifold()
    for sx in (-1, 1):
        x0, x1 = sorted((sx * 12, sx * 48))
        foot = frustum(rect(x0, x1, -34, 26), 0, rect(x0 + 3, x1 - 3, -26, 22), 11)
        foot += hull(plate(rect(x0 + 4, x1 - 4, -42, -34), 0, 0.01), plate(rect(x0 + 4, x1 - 4, -34.5, -34), 0, 8))  # toe
        lx0, lx1 = sorted((sx * 17, sx * 43))
        shin = frustum(rect(lx0, lx1, -17, 17), 10.9, rect(lx0 + 1, lx1 - 1, -19, 19), HIP + 0.1)
        knee = hull(plate(rect(lx0 + 4, lx1 - 4, -17.5, -17), 18, 18.01), plate(rect(lx0 + 6, lx1 - 6, -24, -17), 28, 32),
                    plate(rect(lx0 + 8, lx1 - 8, -17.5, -17), 38, 38.01))                 # pointed knee armour
        jx = sx * 44.5
        joint = Manifold.cylinder(5, 9, 9, 8).rotate([0, 0, 22.5]).rotate([0, 90, 0]).translate([jx - 2.5, 0, 34])
        joint = hull(joint, box(jx - 2.5, jx + 2.5, -0.05, 0.05, 34 - 9 * 1.307, 34 - 9 * 1.307 + 0.05))   # pointed underside
        b += foot + shin + knee + joint
    # between the legs: a pointed 45-degree arch up to the hips
    groin = box(-18.2, 18.2, -19, 19, 28, HIP + 0.1)
    notch = hull(plate(rect(-0.01, 0.01, -30, 30), 46.0, 46.01), plate(rect(-17.6, 17.6, -30, 30), 28.39, 28.4), plate(rect(-17.6, 17.6, -30, 30), 0, 0.01))
    b += groin - notch
    # cabin: the underside widens at no more than 45 degrees from the legs
    b += frustum(rect(-42, 42, -19, 19), HIP, rect(-58, 58, -45, 28), HIP + 26)
    b += frustum(rect(-58, 58, -45, 28), HIP + 25.99, rect(-57, 57, -44, 27), DECK)
    b += frustum(rect(-50, 50, -40, -35), DECK - 0.01, rect(-47, 47, -38, -35), DECK + 13)   # windscreen
    for sx in (-1, 1):
        b += octa_y(3.2, -44, -16, sx * 52.5, DECK) + octa_y(4.4, -44, -38, sx * 52.5, DECK)   # deck cannons
        pod = frustum(rect(sx * 51 - 6, sx * 51 + 6, 13, 26), DECK - 0.01, rect(sx * 51 - 5, sx * 51 + 5, 14, 25), DECK + 12)
        for dx in (-2.6, 2.6):
            for dy in (16.8, 22.2):
                pod -= Manifold.cylinder(4, 1.7, 1.7, 8).translate([sx * 51 + dx, dy, DECK + 9])
        b += pod                                                                            # missile pods
    b += cyl(16, 1.4, 1.0, 16).translate([0, 22, DECK]) + sph(2.4, (0, 22, DECK + 17))     # antenna
    b -= boot_pockets(DECK, -28, -10) + boot_pockets(DECK, 28, -10)
    b -= text_back("W-2", 5, 0, 27.6, 74.5, 0.6)
    return bed_cut(b), DECK, [(-28, -10), (28, -10)]

if __name__ == "__main__":
    import json
    out = {}
    keys = ["melvin", "marvella", "mindi", "murt", "zed", "pro", "yida", "luma"]
    for name, fn in [("hornet", hornet), ("fang", fang), ("stomper", stomper)]:
        m, deck, seats = fn()
        tm = report(m, str(__import__("pathlib").Path(__file__).parent / f"{name}.stl"))
        fits = {}
        for (cx, cy) in seats:
            r = fit_check(m, deck, cx, cy, keys)
            for k, v in r.items(): fits[k] = max(fits.get(k, 0), v)
        print("   bot overlap with vehicle (mm3, 0 = fits):", fits)
        out[name] = dict(deck=deck, seats=seats)
    json.dump(out, open(__import__("pathlib").Path(__file__).parent / "seats.json", "w"))
