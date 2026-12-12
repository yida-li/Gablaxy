"""
Yida: a crew bot with his hands on his hips, small eyes and square glasses.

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


# ---------- body: the same chest panel and name as the rest of the crew ----------

def body():
    return c.body("YIDA")


# ---------- arms: hands on hips ----------
# Each arm is an open triangle at the side: the upper arm runs from the shoulder out and down to a pointed
# elbow, and the forearm comes back in and down to the fist on the hip, leaving a gap next to the body.
# Both slope at about 45 degrees, so they print without supports.

SHOULDER = (c.BODY_W / 2 + 3.2, 0.0, c.BODY_Z1 - 5)   # (20.2, 0, 37), same shoulders as the crew
ELBOW = (29.0, 0.0, 27.5)
HIP = (18.0, -0.5, 17.5)


def arms_on_hips():
    parts = []
    for sx in (-1, 1):
        sh = [sx * SHOULDER[0], SHOULDER[1], SHOULDER[2]]
        el = [sx * ELBOW[0], ELBOW[1], ELBOW[2]]
        hp = [sx * HIP[0], HIP[1], HIP[2]]
        parts.append(sphere(5, sh))                                              # shoulder
        parts.append(Manifold.batch_hull([sphere(3.8, sh), sphere(2.8, el)]))    # upper arm, narrowing to the elbow
        parts.append(Manifold.batch_hull([sphere(2.8, el), sphere(3.6, hp)]))    # forearm
        fist = sphere(4.2, hp)
        parts.append(Manifold.batch_hull([fist, fist.translate([-sx * 3.5, 0, -3.5])]))   # fist, 45-degree fill under it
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
    parts += arms_on_hips()
    parts.append(Manifold.cylinder(4, 8, 8).translate([0, 0, c.BODY_Z1 - 1]))  # neck collar
    head = c.head_shell()
    for cut in smirk():
        head = head - cut
    parts.append(head)
    parts += small_eyes() + glasses()
    parts += c.ears("disc") + c.antennae("pair")
    return union([p for p in union(parts).decompose() if p.volume() > 1.0])


if __name__ == "__main__":
    m = build()
    c.report("yida", m)                                  # full size, like the other crew files (print at 85%)
    c.report("yida_print", m.scale([0.85, 0.85, 0.85]))  # already at print size: load and print at 100%
