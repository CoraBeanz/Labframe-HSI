"""Scan head: the motor plate and the hall arm, plus stand-ins for the parts
kept from the previous build (NEMA 8 stepper, mirror clamp, mirror, homing
magnet) and for the hall sensor with its wires.

The motor plate drops into the scan chamber from the top and rests on three
posts. It is the same thickness as the old lid's motor pad and has the same
hole pattern, so the motor, its four M2 screws and the mirror clamp are used
as they are. The clamp comes off the shaft to get the motor through the plate
and goes back on with its top about 0.5 mm under the plate, which puts the
middle of the mirror on the optical axis.

The hall arm carries the hall sensor. It hooks into the notch in the plate's
back edge and one M3 screw from above holds it, so the sensor is glued, wired
and tried on the bench, and the scan head goes into the base as one piece.
"""
import Part
from common import P, EPS, box, cut, cyl_x, cyl_z, fuse, check, hexagon_z, prism_xy, prism_xz, prism_yz
from FreeCAD import Vector as V
from parts import base as B


def notch():
    """The notch in the back edge of the motor plate: x from, x to, and the y of its inner edge.
    The web of the hall arm sits in it, pushed against that inner edge."""
    return (P.HALL_X + P.NOTCH[0], P.HALL_X + P.NOTCH[1],
            P.Y_BACK + P.MOTOR_PLATE_FIT + P.NOTCH[2])


def arm_screw():
    """x, y of the M3 screw that holds the hall arm on the motor plate."""
    return P.HALL_ARM_X + P.HALL_ARM_SCREW[0], P.Y_BACK + P.HALL_ARM_BACK_GAP + P.HALL_ARM_SCREW[1]


def motor_plate():
    c = P.MOTOR_PLATE_FIT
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
    # notch in the back edge: the web of the hall arm sits in it, and it marks the edge that goes to
    # the back wall. Its edges at the top face are chamfered: that face lies on the print bed, and the
    # first layer would otherwise spread into the arm's way
    nx0, nx1, ny = notch()
    cuts.append(box(nx0, nx1, y0 - 1, ny, z0 - 1, z1 + 1))
    ch, e = P.NOTCH_CHAMFER, EPS
    cuts.append(prism_yz([(ny - e, z1 - ch - e), (ny + ch + e, z1 + e), (ny - e, z1 + e)], nx0 - ch, nx1 + ch))
    cuts.append(prism_xz([(nx0 + e, z1 - ch - e), (nx0 - ch - e, z1 + e), (nx0 + e, z1 + e)], y0 - 1, ny + ch))
    cuts.append(prism_xz([(nx1 - e, z1 - ch - e), (nx1 + ch + e, z1 + e), (nx1 - e, z1 + e)], y0 - 1, ny + ch))
    # the hall arm's M3 screw comes down through the plate into a nut. The nut's pocket is in the
    # underside, which faces up on the print bed
    ax, ay = arm_screw()
    cuts.append(cyl_z(z0 - 1, z1 + 1, P.M3_CLEAR / 2, ax, ay))
    cuts.append(hexagon_z(z0 - 1, z0 + P.NUT_POCKET[1], P.NUT_POCKET[0], ax, ay))
    return check("motor_plate", cut(plate, cuts))


def hall_arm():
    """The arm that carries the hall sensor. Flange on top of the motor plate, web down through the
    notch and along the back wall, tray forward under the foot of the mirror clamp.

    What fixes where the sensor is: the flange lies flat on the top of the plate, and the web is
    pushed into one corner of the notch, against its inner edge and against its side toward the
    partition. The screw only clamps. Prints lying on its back face, the one toward the back wall."""
    xc = P.HALL_ARM_X
    yb = P.Y_BACK + P.HALL_ARM_BACK_GAP                   # back face
    nx0, nx1, yf = notch()                                # yf: front face of the web
    zp = P.PLATE_SEAT_Z + P.MOTOR_PLATE_T                 # top of the plate = underside of the flange
    ft, fd, fx0, fx1 = P.HALL_ARM_FLANGE
    xn0, xn1 = nx0 + P.HALL_ARM_FIT, nx1                  # the web where it passes the notch: against the side toward the partition
    hw = P.HALL_ARM_WEB_W / 2
    zs = P.PLATE_SEAT_Z - P.HALL_ARM_WEB_STEP             # the web gets wider below this
    zt = P.TRAY_TOP_Z
    tip_t, root_t, end_wall = P.HALL_ARM_TRAY
    y_end = P.SENSOR_Y + P.HALL[1] / 2                    # closed end of the pocket: the sensor's stop
    y_open = P.SENSOR_Y - P.HALL[1] / 2                   # the end of the body the legs leave from
    y_tip = y_end + end_wall
    tie_up, tie_h, tie_groove = P.HALL_ARM_TIE
    cap_t, cap_out = P.HALL_ARM_CAP
    z_tie = P.WALL_TOP + tie_up                           # the cable tie sits from here ...
    z_cap = z_tie + tie_h                                 # ... to here, above the rim of the base
    body = fuse([
        box(xc + fx0, xc + fx1, yb, yb + fd, zp, zp + ft),                                    # flange
        box(xn0, xn1, yb, yf, zs, z_cap),                                                     # web in the notch, and the tower above
        box(xn0 - cap_out, xn1 + cap_out, yb, yf + cap_out, z_cap, z_cap + cap_t),            # cap over the cable tie
        box(xc - hw, xc + hw, yb, yf, zt - root_t, zs),                                       # web below the plate
        prism_yz([(yb, zt), (y_tip, zt), (y_tip, zt - tip_t), (yf, zt - root_t), (yb, zt - root_t)],
                 xc - hw, xc + hw)])                                                          # tray, deeper at its root
    gw, gd = P.HALL_ARM_GROOVE
    tw, td = P.HALL_ARM_TROUGH
    pw = P.HALL[0] / 2 + P.HALL_POCKET_SIDE
    zfl = zt - td                                         # floor of the trough
    # the trough is wider and deeper than the pocket. It narrows and rises to the pocket's size over
    # its last stretch, at 45 degrees or less, because on the print bed that end of it is a roof
    y_ramp = y_open - (td - P.HALL_POCKET_DEPTH)

    def _mouth(y, half, z_floor):
        pts = [V(xc - half, y, z_floor), V(xc + half, y, z_floor), V(xc + half, y, zt + 1), V(xc - half, y, zt + 1)]
        return Part.makePolygon(pts + [pts[0]])

    ramp = Part.makeLoft([_mouth(y_ramp - EPS, tw / 2, zfl), _mouth(y_open, pw, zt - P.HALL_POCKET_DEPTH)], True)
    ax, ay = arm_screw()
    ch, e = P.NOTCH_CHAMFER, EPS
    z_shallow = z_tie - 0.3                               # the groove is shallow from here up
    z_ramp = z_shallow - (gd - tie_groove)                # and rises to that at 45 degrees
    cuts = [
        box(xc - gw / 2, xc + gw / 2, yb - 1, yb + gd, zfl, z_ramp + e),                      # groove up the back, for the wires
        prism_yz([(yb - 1, z_ramp), (yb + gd, z_ramp), (yb + tie_groove, z_shallow), (yb - 1, z_shallow)],
                 xc - gw / 2, xc + gw / 2),
        box(xc - gw / 2, xc + gw / 2, yb - 1, yb + tie_groove, z_shallow - e, z_cap + cap_t + 1),   # shallow under the tie
        box(xc - tw / 2, xc + tw / 2, yb - 1, yf + e, zfl, zfl + P.HALL_ARM_WINDOW),          # opening at the foot of the web
        box(xc - tw / 2, xc + tw / 2, yf - e, y_ramp, zfl, zt + 1),                           # trough for the sleeved joints
        ramp,                                                                                 # its end, sloping up to the pocket
        box(xc - pw, xc + pw, y_open - e, y_end, zt - P.HALL_POCKET_DEPTH, zt + 1),           # pocket for the sensor
        cyl_z(zp - 1, zp + ft + 1, P.HALL_ARM_HOLE / 2, ax, ay),                              # screw
        # the edges that lie on the print bed and later meet the plate: chamfered, so that the spread
        # of the first layer does not lift the flange off the plate or jam the web in the notch
        prism_yz([(yb - e, zp - e), (yb + ch, zp - e), (yb - e, zp + ch)], xc + fx0 - 1, xn0),
        prism_yz([(yb - e, zp - e), (yb + ch, zp - e), (yb - e, zp + ch)], xn1, xc + fx1 + 1),
        prism_xy([(xn0 - e, yb - e), (xn0 + ch, yb - e), (xn0 - e, yb + ch)], zs, zp),
        prism_xy([(xn1 + e, yb - e), (xn1 - ch, yb - e), (xn1 + e, yb + ch)], zs, zp),
        # and the edge that points into the corner of the notch, which a printer leaves rounded
        prism_xy([(xn1 + e, yf + e), (xn1 - P.HALL_ARM_RELIEF, yf + e), (xn1 + e, yf - P.HALL_ARM_RELIEF)], zs, zp),
    ]
    return check("hall_arm", cut(body, cuts))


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
    """The A3144 as it lies in the pocket of the hall arm: down on the pocket's floor and against
    its closed end, printed face up, legs toward the web."""
    wx, ly, t = P.HALL
    return box(P.SENSOR_X - wx / 2, P.SENSOR_X + wx / 2, P.SENSOR_Y - ly / 2, P.SENSOR_Y + ly / 2,
               P.SENSOR_FACE_Z - t, P.SENSOR_FACE_Z)


HALL_SLEEVE = (2.0, 6.0)        # heat-shrink on each soldered leg, as drawn: across, and its length
HALL_SLEEVE_FROM = 1.5          # the sleeves start this far behind the sensor's body, as drawn
HALL_WIRE_D = 1.4               # one wire with its insulation, as drawn


def hall_tail():
    """The sensor's three legs, straight, and the heat-shrink over the three soldered joints, lying
    side by side in the trough of the hall arm. A stand-in: the real ones are made by hand."""
    y0 = P.SENSOR_Y - P.HALL[1] / 2                 # the end of the body the legs leave from
    zl = P.SENSOR_FACE_Z - P.HALL[2] / 2            # the legs leave the body at half its thickness
    across, length = HALL_SLEEVE
    y1 = y0 - HALL_SLEEVE_FROM
    parts = []
    for k in (-1, 0, 1):
        x = P.SENSOR_X + k * P.HALL_LEG_PITCH
        parts.append(box(x - 0.2, x + 0.2, y1 - 0.5, y0, zl - 0.2, zl + 0.2))
    # the three sleeves side by side: the two outer legs are spread a little to make room
    parts.append(box(P.SENSOR_X - 1.5 * across, P.SENSOR_X + 1.5 * across, y1 - length, y1,
                     zl - across / 2, zl + across / 2))
    return fuse(parts)


def hall_wires():
    """The legs and sleeves of hall_tail(), and the three wires as a flat band: along the trough,
    through the opening at the foot of the web, and up the groove in its back to above the flange.
    For the clearance checks and the pictures."""
    xc = P.HALL_ARM_X
    yb = P.Y_BACK + P.HALL_ARM_BACK_GAP
    d = HALL_WIRE_D
    half = 1.5 * d
    zfl = P.TRAY_TOP_Z - P.HALL_ARM_TROUGH[1]
    y_sleeves = P.SENSOR_Y - P.HALL[1] / 2 - HALL_SLEEVE_FROM - HALL_SLEEVE[1]
    y_in = yb + (P.HALL_ARM_GROOVE[1] - d) / 2      # the band lies in the middle of the groove's depth
    tie_up, tie_h, tie_groove = P.HALL_ARM_TIE
    z_ramp = P.WALL_TOP + tie_up - 0.3 - (P.HALL_ARM_GROOVE[1] - tie_groove)   # where the groove starts to get shallow
    y_out = yb + tie_groove - d                     # under the cable tie the wires stand proud of the groove
    rise = y_in - y_out
    top = P.WALL_TOP + tie_up + tie_h + P.HALL_ARM_CAP[0] + 4.0
    return fuse([hall_tail(),
                 box(xc - half, xc + half, y_in, y_sleeves + 0.5, zfl + 0.2, zfl + 0.2 + d),
                 box(xc - half, xc + half, y_in, y_in + d, zfl + 0.2, z_ramp),
                 prism_yz([(y_in, z_ramp), (y_in + d, z_ramp), (y_out + d, z_ramp + rise), (y_out, z_ramp + rise)],
                          xc - half, xc + half),
                 box(xc - half, xc + half, y_out, y_out + d, z_ramp + rise, top)])
