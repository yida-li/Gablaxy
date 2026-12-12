"""
Yida: a crew bot with his arms crossed, small eyes and square glasses.

Built on the shared crew body (../crew/crew.py): same boots, head, ears and antennae as Melvin.
Units are millimetres, full size; print at 85% like the other regular bots.
Everything that sticks out has a 45-degree underside, so it prints upright with no supports.

Run:  python3 yida.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "crew"))
import crew as c  # noqa: E402
from crew import Manifold, box, sphere, slab, rounded_box, cyl_y, text_on_front, union  # noqa: E402

c.OUT = HERE
F = c.HEAD_FRONT          # head front face, y = -18
BF = c.BODY_FRONT         # body front face, y = -13
EYE_X, EYE_Z = c.EYE_X, c.EYE_Z


def under45(part, d):
    """Fill under something that sticks out of a front face: hull it with a copy pushed back and down by d."""
    return Manifold.batch_hull([part, part.translate([0, d, -d])])


# ---------- body: name on the back (the crossed arms cover the chest) ----------

def text_on_back(text, size, cz, depth):
    t = text_on_front(text, size, 0, cz, BF + 0.8, depth)          # made on the front...
    return t.rotate([0, 0, 180])                                    # ...turned round to the back


def body():
    lo = slab(0, 0, c.BODY_Z0, 2 * (c.LEG_X + c.LEG_R), 2 * c.LEG_R, 4.9)
    b = Manifold.batch_hull([lo, slab(0, 0, c.BODY_Z0 + 8, c.BODY_W, c.BODY_D, 5), slab(0, 0, c.BODY_Z1, c.BODY_W, c.BODY_D, 5)])
    return b + text_on_back("YIDA", 6.6, 32.0, 1.3)


# ---------- crossed arms ----------
# Seen from the front each arm is a triangle: the upper arm runs from the shoulder out to a pointed elbow,
# then the forearm comes back in and folds across the chest, one over the other.
# The space inside each triangle is filled, with its underside at 45 degrees down into the body,
# so the elbows don't hang in the air.

FORE_R = 3.6
ARM_X = c.BODY_W / 2 + 3.2      # 20.2, same shoulders as the crew
ELBOW_X, ELBOW_Z = 26.0, 36.0   # elbows stick out past the body sides
FILL = 5.9                      # 45-degree fill under the forearms across the chest


def capsule(a, b, r):
    return Manifold.batch_hull([sphere(r, a), sphere(r, b)])


def crossed_arms():
    parts = []
    y = BF - FORE_R + 2.0        # forearm centre across the chest: sunk 2 mm into it
    for sx, z, out in ((-1, 31.0, 0.0), (1, 33.5, 1.8)):   # left forearm low and behind, right high and in front
        shoulder = [sx * ARM_X, 0, c.BODY_Z1 - 5]
        eb = [sx * ELBOW_X, -2.0, ELBOW_Z]               # elbow, back
        ef = [sx * (ELBOW_X - 1.0), -9.0, z]             # elbow, front, where the forearm starts
        pts = [sphere(5, shoulder), sphere(3.8, eb), sphere(3.8, ef)]
        # copies 14 in, 7 back and 16.5 down: steeper than 45 degrees, and they end inside the body and legs
        pts += [p.translate([-sx * 14.0, 7.0, -16.5]) for p in (sphere(3.8, eb), sphere(3.8, ef))]
        parts.append(Manifold.batch_hull(pts))           # upper arm + filled triangle
        hand_x = -sx * 13.0
        yy = y - out
        parts.append(under45(capsule(ef, [hand_x, yy, z], FORE_R), FILL))
        parts.append(under45(sphere(4.0, [hand_x, yy, z + 0.6]), FILL))        # fist
        for dx in (-1.6, 1.6):                                                  # knuckles on top
            parts.append(sphere(1.5, [hand_x + dx, yy - 1.0, z + 4.0]))
    return parts


# ---------- face: small eyes, square glasses, a little smirk ----------

def small_eyes():
    add = []
    for sx in (-1, 1):
        ex = sx * EYE_X
        add.append(cyl_y(4.2, 2.2, [ex, F + 1.0, EYE_Z]) - cyl_y(3.2, 4, [ex, F - 0.6, EYE_Z]))   # rim
        add.append(cyl_y(3.2, 1.2, [ex, F + 1.0, EYE_Z]))                                          # white
        add.append(cyl_y(1.6, 1.9, [ex, F + 1.0, EYE_Z - 0.6]))                                    # pupil
    return add


GL_W, GL_H, GL_T, GL_D = 17.0, 13.0, 1.8, 2.6   # lens frame: width, height, bar thickness, how far it sticks out


def frame_ring(ex):
    """One square lens frame. The opening's ceiling slopes at 45 degrees and the bottom bar has a 45-degree fill."""
    z0 = EYE_Z
    outer = rounded_box(ex, F - GL_D / 2 + 0.3, z0 - GL_H / 2, GL_W, GL_D + 0.6, GL_H, 1.2)   # r < depth/2, so it stays GL_D deep
    iw, ih = GL_W - 2 * GL_T, GL_H - 2 * GL_T
    back = box(ex - iw / 2, ex + iw / 2, F - 0.01, F + 0.4, z0 - ih / 2, z0 + ih / 2)
    front = box(ex - iw / 2, ex + iw / 2, F - GL_D - 3.0, F - GL_D - 2.4, z0 - ih / 2, z0 + ih / 2 + GL_D + 3.0)
    ring = outer - Manifold.batch_hull([back, front])
    bottom = box(ex - GL_W / 2 + 1.0, ex + GL_W / 2 - 1.0, F - GL_D, F, z0 - GL_H / 2, z0 - GL_H / 2 + 0.5)
    return ring + under45(bottom, GL_D)


def glasses():
    parts = [frame_ring(sx * EYE_X) for sx in (-1, 1)]
    # bridge over the nose, a little higher than the lens centres
    br = box(-3.2, 3.2, F - 1.8, F, EYE_Z + 2.0, EYE_Z + 3.6)
    parts.append(under45(br, 1.8))
    # temples: a short arm from each outer frame corner back to the head side, then along the flat side
    for sx in (-1, 1):
        xo = sx * (EYE_X + GL_W / 2 - 1.0)            # outer frame edge
        xs = sx * (c.HEAD_W / 2 - 0.6)                # head side (sunk 0.6)
        zt = EYE_Z + 2.4
        corner = Manifold.batch_hull([box(xo - 1, xo + 1, F - 1.4, F + 0.5, zt, zt + 1.6),
                                      box(xs - 1, xs + 1, F + 8.5, F + 9.5, zt, zt + 1.6)])
        side = box(min(xs, xs + sx * 1.6), max(xs, xs + sx * 1.6), F + 8.5, -6.0, zt, zt + 1.6)
        parts.append(under45(corner, 1.6) + Manifold.batch_hull([side, side.translate([-sx * 1.6, 0, -1.6])]))
    return parts


def smirk():
    """An engraved half-smile: a short line that curls up at one end."""
    z = c.HEAD_Z0 + 9
    line = box(-6.5, 3.0, F - 3, F + 1.4, z - 0.8, z + 0.8)
    curl = box(0, 4.2, F - 3, F + 1.4, -0.8, 0.8).rotate([0, -30, 0]).translate([3.0, 0, z])
    return [line + curl]


def build():
    c.BIG, c.TINY = False, False
    parts = c.feet_and_legs()
    parts.append(body())
    parts += crossed_arms()
    parts.append(Manifold.cylinder(4, 8, 8).translate([0, 0, c.BODY_Z1 - 1]))  # neck collar
    head = c.head_shell()
    for cut in smirk():
        head = head - cut
    parts.append(head)
    parts += small_eyes() + glasses()
    parts += c.ears("disc") + c.antennae("pair")
    return union([p for p in union(parts).decompose() if p.volume() > 1.0])


if __name__ == "__main__":
    c.report("yida", build())
