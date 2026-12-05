"""Scan head: the motor plate, plus stand-ins for the parts kept from the
previous build (NEMA 8 stepper, mirror clamp, mirror, homing magnet).

The motor plate drops into the scan chamber from the top and rests on three
posts. It is the same thickness as the old lid's motor pad and has the same
hole pattern, so the motor, its four M2 screws and the mirror clamp are used
as they are. The clamp comes off the shaft to get the motor through the plate
and goes back on with its top about 0.5 mm under the plate, which puts the
middle of the mirror on the optical axis.
"""
import Part
from common import P, box, cut, cyl_x, cyl_z, fuse, check
from FreeCAD import Vector as V
from parts import base as B


def motor_plate():
    c = 0.3
    z0 = P.PLATE_SEAT_Z
    z1 = z0 + P.MOTOR_PLATE_T
    x0, x1 = P.X_CHAMBER + c, P.X_PARTITION - c
    y0, y1 = P.Y_BACK + c, P.Y_FENCE - c
    plate = box(x0, x1, y0, y1, z0, z1)
    vert = [e for e in plate.Edges if abs(e.Vertexes[0].X - e.Vertexes[1].X) < 1e-6
            and abs(e.Vertexes[0].Y - e.Vertexes[1].Y) < 1e-6]
    plate = plate.makeChamfer(1.0, vert)
    sx, sy = P.SHAFT_X, P.SHAFT_Y
    hp = P.MOTOR_HOLE_PITCH / 2
    cuts = [cyl_z(z0 - 1, z1 + 1, P.MOTOR_BOSS[0] / 2 + 0.4, sx, sy)]          # pilot boss
    for dx in (-hp, hp):
        for dy in (-hp, hp):                                                    # M2 screws, heads sunk from below
            cuts.append(cyl_z(z0 - 1, z1 + 1, P.M2_CLEAR / 2, sx + dx, sy + dy))
            cuts.append(cyl_z(z0 - 1, z0 + P.M2_HEAD[1], P.M2_HEAD[0] / 2, sx + dx, sy + dy))
    for x, y in B.plate_screws():
        cuts.append(cyl_z(z0 - 1, z1 + 1, P.M3_CLEAR / 2, x, y))
    # notch in the back edge: it marks the edge that goes to the back wall. (The hall sensor's cable
    # came up through it before the sensor's wires got their own hole low in the back wall)
    cuts.append(box(P.HALL_X + 3.0, P.HALL_X + 11.0, y0 - 1, y0 + 4.5, z0 - 1, z1 + 1))
    return check("motor_plate", cut(plate, cuts))


def port_plug():
    """Closes the straight-ahead port once the scan mirror is in. A light push
    fit: the port is a round hole printed on its side, so its top sags a
    little, and the plug is 0.6 mm smaller than the hole to allow for that."""
    xo = P.X_CHAMBER - P.WALL_T
    plug = fuse([cyl_x(xo - 1.6, xo, P.PORT_D / 2 + 2.5),
                 cyl_x(xo - 0.1, P.X_CHAMBER, P.PORT_D / 2 - 0.3)])
    return check("port_plug", cut(plug, [cyl_x(xo - 0.4, P.X_CHAMBER + 1, P.PORT_D / 2 - 1.5)]))


# --------------------------------------------------------------------------
# Stand-ins for the kept parts (for clearance checks and pictures)
# --------------------------------------------------------------------------
def _place_rotor(shape, mirror_deg):
    """Rotor-local frame: Z along the shaft, +Y from the shaft toward the
    mirror face. `mirror_deg` is the mirror angle away from its 45 degree rest."""
    s = shape.copy()
    s.rotate(V(0, 0, 0), V(0, 0, 1), mirror_deg - 45.0)
    s.translate(V(P.SHAFT_X, P.SHAFT_Y, 0))
    return s


def rotor_parts(mirror_deg=0.0):
    """Mirror clamp, mirror and magnet of the previous build, as drawn in its CAD."""
    hz0, hz1, hback, hhalf = P.ROTOR_HUB
    pad_t, pad_half = P.ROTOR_PAD
    tab_h, tab_back, tab_half = P.ROTOR_TAB
    back = P.MIRROR_FACE_OFFSET - P.MIRROR[2]             # mirror's back face = pad face
    zb = P.ROTOR_BOTTOM
    clamp = fuse([box(-hhalf, hhalf, -hback, back, hz0, hz1),
                  box(-pad_half, pad_half, back - pad_t, back, zb, hz1),
                  box(-tab_half, tab_half, -tab_back, back - pad_t, zb, zb + tab_h)])
    clamp = cut(clamp, [cyl_z(hz0 - 1, hz1 + 1, P.MOTOR_SHAFT_D / 2 + 0.05),
                        box(-0.6, 0.6, -hback - 1, 0, hz0 - 1, hz1 + 1),
                        cyl_z(zb - 0.1, zb + P.MAGNET[1] + 0.2, P.MAGNET[0] / 2 + 0.1, 0.0, -P.MAGNET_R)])
    mw, mh, mt = P.MIRROR
    mirror = box(-mw / 2, mw / 2, back, back + mt, -mh / 2, mh / 2)
    magnet = cyl_z(zb, zb + P.MAGNET[1], P.MAGNET[0] / 2, 0.0, -P.MAGNET_R)
    return {"mirror_clamp": _place_rotor(clamp, mirror_deg),
            "mirror": _place_rotor(mirror, mirror_deg),
            "magnet": _place_rotor(magnet, mirror_deg)}


def motor():
    w, _, h = P.MOTOR_BODY
    zf = P.MIRROR_TO_MOTOR_FACE
    sx, sy = P.SHAFT_X, P.SHAFT_Y
    return fuse([box(sx - w / 2, sx + w / 2, sy - w / 2, sy + w / 2, zf, zf + h),
                 cyl_z(zf - P.MOTOR_BOSS[1], zf, P.MOTOR_BOSS[0] / 2, sx, sy),
                 cyl_z(zf - P.MOTOR_SHAFT_LEN, zf, P.MOTOR_SHAFT_D / 2, sx, sy)])


def hall_sensor():
    """The A3144 as it lies in its pocket: down on the pocket's floor and against
    its closed end, printed face up."""
    lx, ly, t = P.HALL[1], P.HALL[0], P.HALL[2]
    return box(P.HALL_X - lx / 2, P.HALL_X + lx / 2, P.HALL_Y - ly / 2, P.HALL_Y + ly / 2,
               P.HALL_FACE_Z - t, P.HALL_FACE_Z)


HALL_SLEEVE = (2.0, 6.0)        # heat-shrink on each soldered leg, as drawn: across, and its length
HALL_WIRE_D = 1.4               # one wire with its insulation, as drawn


def hall_tail_x():
    """X of the three legs where they hang down in front of the post."""
    return P.HALL_X + P.HALL[1] / 2 + P.HALL_LEG_BEND


def hall_wire_path():
    """Middle line of the three wires from the lower end of the legs to the outside of the back wall,
    through the hole in it: a list of (x, y, z)."""
    cx, cz, _ = B.hall_cable_hole()
    xl = hall_tail_x()
    z_end = P.HALL_FACE_Z - P.HALL[2] / 2 - 0.5 - HALL_SLEEVE[1]          # the lower end of the sleeves
    return [(xl, P.HALL_Y, z_end + 1.0), (xl + 1.0, P.HALL_Y - 2.5, cz), (cx, P.Y_BACK + 3.0, cz),
            (cx, P.Y_BACK - P.WALL_T - 4.0, cz)]


def hall_tail():
    """The sensor's three legs, bent down in front of the post, and the heat-shrink over the
    three soldered joints. A stand-in: the real ones are made by hand."""
    xb = P.HALL_X + P.HALL[1] / 2                   # the end of the body the legs leave from
    xl = hall_tail_x()
    zl = P.HALL_FACE_Z - P.HALL[2] / 2              # the legs leave the body at half its thickness
    across, length = HALL_SLEEVE
    parts = []
    for k in (-1, 0, 1):
        y = P.HALL_Y + k * P.HALL_LEG_PITCH
        parts.append(box(xb, xl + 0.2, y - 0.2, y + 0.2, zl - 0.2, zl + 0.2))
        parts.append(box(xl - 0.2, xl + 0.2, y - 0.2, y + 0.2, zl - P.HALL_LEG_DROP, zl + 0.2))
    # the three sleeves side by side: the two outer legs are spread a little to make room
    parts.append(box(xl - across / 2, xl + across / 2, P.HALL_Y - 1.5 * across, P.HALL_Y + 1.5 * across,
                     zl - 0.5 - length, zl - 0.5))
    return fuse(parts)


def hall_wires():
    """The legs and sleeves of hall_tail(), and the three wires on their way out through the
    hole in the back wall. For the clearance checks and the pictures."""
    parts = [hall_tail()]
    pts = [V(*p) for p in hall_wire_path()]
    r = 1.1 * HALL_WIRE_D                           # three wires together
    for a, b in zip(pts[:-1], pts[1:]):
        parts.append(Part.makeCylinder(r, (b - a).Length, a, b - a))
        parts.append(Part.makeSphere(r, b))
    return fuse(parts)
