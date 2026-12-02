"""Scan head: the motor plate, plus stand-ins for the parts kept from the
previous build (NEMA 8 stepper, mirror clamp, mirror, homing magnet).

The motor plate drops into the scan chamber from the top and rests on three
posts. It is the same thickness as the old lid's motor pad and has the same
hole pattern, so the motor, its four M2 screws and the mirror clamp are used
as they are. The clamp comes off the shaft to get the motor through the plate
and goes back on with its top about 0.5 mm under the plate, which puts the
middle of the mirror on the optical axis.
"""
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
    # notch in the back edge for the hall sensor cable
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
    """The old A3144 as it sits once its board is up against the underside of
    the shelf: its face is then 0.1 mm below the top of the shelf."""
    lx, ly, t = P.HALL[1], P.HALL[0], P.HALL[2]
    return box(P.HALL_X - lx / 2, P.HALL_X + lx / 2, P.HALL_Y - ly / 2, P.HALL_Y + ly / 2,
               P.HALL_FACE_Z - t, P.HALL_FACE_Z)


def hall_board():
    """The old breakout board with the sensor's three leads, as it sits once it
    is on: against the underside of the shelf, the sensor's leads coming down
    through it just past the edge of the shelf. Sizes from the old build's CAD,
    the gap between sensor and board included. Its cable, its capacitor and its
    holes are left out."""
    lx, ly, t = P.HALL_BOARD
    x0 = P.HALL_X - P.HALL_BOARD_LEAD
    z1 = P.HALL_FACE_Z - P.HALL[2] - P.HALL_BOARD_GAP      # top of the board = underside of the shelf
    parts = [box(x0, x0 + lx, P.HALL_Y - ly / 2, P.HALL_Y + ly / 2, z1 - t, z1)]
    xl = P.HALL_X + P.HALL[1] / 2                   # the end of the sensor body the leads leave from
    zl = P.HALL_FACE_Z - P.HALL[2] / 2
    for dy in (-1.27, 0.0, 1.27):                   # out of the body, then down through the board, 1 mm proud
        parts.append(box(xl, xl + 0.9, P.HALL_Y + dy - 0.2, P.HALL_Y + dy + 0.2, zl - 0.2, zl + 0.2))
        parts.append(box(xl + 0.5, xl + 0.9, P.HALL_Y + dy - 0.2, P.HALL_Y + dy + 0.2, z1 - t - 1.0, zl + 0.2))
    return fuse(parts)


def hall_piece_travel():
    """How far back (+X) the sensor and board have to start so that the whole
    piece is clear of the shelf, counted from where they end up."""
    return B.hall_table()[1] - (P.HALL_X - P.HALL_BOARD_LEAD)
