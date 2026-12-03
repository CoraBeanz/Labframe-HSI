"""Base: one print that carries everything else.

It prints floor down with no supports. Seen from above:

    left end      scan chamber: mirror motor on top, scan window in the front wall
    partition     wall with a hole for the objective; the core block butts against it
    pad + fence   the core block sits on the pad, pushed against the front wall
    grating wall  slots for the long-pass filter and the grating cartridge
    camera wall   at the end of the camera arm; the camera plate bolts to its outside
"""
import math

import Part
from common import (P, box, cone_x, cut, cyl_x, cyl_z, fuse, hexagon_z, line_hit_y, prism_xy, prism_xz,
                    teardrop_x, to_arm, check, EPS)
from FreeCAD import Vector as V

PIL = P.PILASTER
INS_R = P.INSERT_M3_HOLE / 2
INS_D = P.INSERT_M3_DEPTH
FREE = INS_R + P.PILASTER_WALL      # from the centre of an insert to a free face of its post
ARM_LID_U = 3.5                     # the lid screw on the camera arm sits this far inside the camera wall
EARS_X = (-45.0, 5.0)               # centres of the two table ears


# --------------------------------------------------------------------------
# Outline
# --------------------------------------------------------------------------
def interior_polygon():
    """Inside outline of the base walls, counter-clockwise, as (x, y) pairs."""
    d, p = P.arm_vectors()
    u_e = (P.Y_BACK - P.V_WALL_NEG * p[1]) / d[1]       # arm back wall meets the main back wall
    e = P.arm_point(u_e, P.V_WALL_NEG)
    dd = P.arm_point(P.U_WALL, P.V_WALL_NEG)
    c = P.arm_point(P.U_WALL, line_hit_y(P.U_WALL, P.Y_FENCE))
    return [(P.X_CHAMBER, P.Y_BACK), e, dd, c, (P.X_CHAMBER, P.Y_FENCE)]


def _face(points, z):
    pts = [V(x, y, z) for x, y in points]
    return Part.Face(Part.makePolygon(pts + [pts[0]]))


def interior_face(z, inset=0.0):
    f = _face(interior_polygon(), z)
    return f.makeOffset2D(-inset, 2) if inset else f


def outer_face(z):
    return _face(interior_polygon(), z).makeOffset2D(P.WALL_T, 2)


def camera_flange(z0, z1):
    """The camera wall as a slab, run out sideways far enough to back the
    whole camera plate whatever the arm angle."""
    slab = to_arm(box(P.U_WALL, P.U_PLATE, P.V_WALL_NEG - P.WALL_T, P.V_FLANGE, z0, z1))
    y_front = P.Y_FENCE + P.WALL_T
    if P.arm_point(P.U_PLATE, P.CAM_PLATE[0] / 2)[1] <= y_front:
        # the camera plate ends inside the front face: trim the slab flush with it
        slab = slab.common(box(-500, 500, -500, y_front, z0 - 1, z1 + 1))
    return slab


def envelope(z0=None, z1=None):
    """Everything inside the outer faces of the walls."""
    z0 = P.Z_BED if z0 is None else z0
    z1 = P.WALL_TOP if z1 is None else z1
    return fuse([outer_face(z0).extrude(V(0, 0, z1 - z0)), camera_flange(z0, z1)])


# --------------------------------------------------------------------------
# Feature positions shared with the lid and the motor plate
# --------------------------------------------------------------------------
def plate_screws():
    """(x, y) of the three motor plate screws: back left, back right and front
    left corner of the scan chamber."""
    h = PIL / 2
    return [(P.X_CHAMBER + h, P.Y_BACK + h), (P.X_PARTITION - h, P.Y_BACK + h), (P.X_CHAMBER + h, P.Y_FENCE - h)]


def _lid_post_screws():
    """The two lid screws that sit in square posts. The first post stands in the
    corner behind the partition, beside the core block, and stops BLOCK_SIDE_GAP
    short of it. The second stands against the front wall past the grating wall."""
    return [(P.X_BLOCK_FRONT + PIL / 2, -P.BLOCK_HALF - P.BLOCK_SIDE_GAP - FREE),
            (P.X_GWALL_REAR + 3.0 + PIL / 2, P.Y_FENCE - PIL / 2)]


def lid_screws():
    """(x, y) of the three lid screws. The third is on the camera arm."""
    pts = _lid_post_screws()
    pts.append(P.arm_point(P.U_WALL - ARM_LID_U, P.V_WALL_NEG + 3.25))
    return pts


def _post_rect(c, x0=None, x1=None, y0=None, y1=None):
    """Outline (x0, x1, y0, y1) of the post round an insert at c. A side given as
    a number is a wall face the post stands against. A side left out is free and
    gets PILASTER_WALL of plastic round the hole."""
    return (c[0] - FREE if x0 is None else x0, c[0] + FREE if x1 is None else x1,
            c[1] - FREE if y0 is None else y0, c[1] + FREE if y1 is None else y1)


def plate_pilasters():
    """The three posts the motor plate rests on: (x0, x1, y0, y1)."""
    a, b, c = plate_screws()
    return [_post_rect(a, x0=P.X_CHAMBER, y0=P.Y_BACK), _post_rect(b, x1=P.X_PARTITION, y0=P.Y_BACK),
            _post_rect(c, x0=P.X_CHAMBER, y1=P.Y_FENCE)]


def lid_pilasters():
    """The two square lid posts: (x0, x1, y0, y1)."""
    a, b = _lid_post_screws()
    return [_post_rect(a, x0=P.X_BLOCK_FRONT, y0=P.Y_BACK), _post_rect(b, y1=P.Y_FENCE)]


def _post(r, z1):
    """A post, run 1 mm into whichever wall it stands against so it fuses."""
    x0, x1, y0, y1 = r
    x0 -= 1.0 if abs(x0 - P.X_CHAMBER) < 1e-6 or abs(x0 - P.X_BLOCK_FRONT) < 1e-6 else 0.0
    x1 += 1.0 if abs(x1 - P.X_PARTITION) < 1e-6 else 0.0
    y0 -= 1.0 if abs(y0 - P.Y_BACK) < 1e-6 else 0.0
    y1 += 1.0 if abs(y1 - P.Y_FENCE) < 1e-6 else 0.0
    return box(x0, x1, y0, y1, P.Z_FLOOR - 1, z1)


def arm_pilaster_neg():
    """Post in the back corner of the camera wall (arm coordinates: u0, u1, v0, v1).
    It carries one camera clamp insert and one lid insert."""
    return (P.U_WALL - ARM_LID_U - FREE, P.U_WALL, P.V_WALL_NEG, -P.CAM_CLAMP_V + 4.25)


def arm_pilaster_pos():
    return (P.U_WALL - 7.0, P.U_WALL, P.CAM_CLAMP_V - 4.25, P.CAM_CLAMP_V + 4.25)


HALL_DROP_CLEAR = 0.65   # room to spare along the slide when the board is lowered between the shelf and the corner post.
#                          cad/render.py draws the lowered piece by the same rule: keep the two in step
HALL_RIB_CLEAR = 0.6     # room each side of the board between the two ribs
HALL_RIB_T = 1.6         # thickness of each rib
HALL_POCKET_MIN = 1.2    # the shortest pocket floor that still holds the sensor body, which is 3.0 mm long
HALL_BOARD_MIN = 6.0     # no board is smaller than this either way: the mouth of the pocket alone is 6.0 mm wide.
#                          It catches a slipped decimal point, such as 1.4 for 14.0
HALL_UNDER_MIN = 2.0     # the least length of board that has to lie under the shelf, where it is pushed up and glued


class HallBoardError(ValueError):
    """HALL_BOARD or HALL_BOARD_LEAD has a value that the shelf cannot be made for.
    cad/build.py ends with the message alone for this error, and with a traceback for any other."""


def _down(x):
    """x rounded down to 0.01 mm, for a limit quoted in a message."""
    return math.floor(x * 100.0 + 1e-6) / 100.0


def hall_board_max_len():
    """The longest breakout board the shelf can be made to take."""
    post = plate_pilasters()[1][0]
    return post - HALL_DROP_CLEAR - (P.HALL_X - P.HALL[1] / 2 + HALL_POCKET_MIN)


def hall_board_max_width():
    """The widest breakout board for which both ribs still stand free of the back wall."""
    return 2.0 * (P.HALL_Y - P.Y_BACK - HALL_RIB_T - HALL_RIB_CLEAR)


def hall_board_size():
    """Length and width of the hall sensor's board from P.HALL_BOARD, checked."""
    board = P.HALL_BOARD
    good = (isinstance(board, (tuple, list)) and len(board) == 3
            and all(isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0 for v in board))
    if not good:
        raise HallBoardError("HALL_BOARD has to be three numbers above zero: the board's length, width and thickness "
                             "in mm, as in (12.4, 14.0, 0.8). It is %r" % (board,))
    length, width = float(board[0]), float(board[1])
    if min(length, width) < HALL_BOARD_MIN - 1e-9:
        raise HallBoardError("HALL_BOARD is %.2f mm long and %.2f mm wide. No board is smaller than %.1f mm either "
                             "way: check the two numbers, they are in mm" % (length, width, HALL_BOARD_MIN))
    if length > hall_board_max_len() + 1e-9:
        raise HallBoardError("HALL_BOARD is %.2f mm long (its first number). The shelf can be made to take %.2f mm "
                             "at most: shorten the board at the end the cable leaves from" %
                             (length, _down(hall_board_max_len())))
    if width > hall_board_max_width() + 1e-9:
        raise HallBoardError("HALL_BOARD is %.2f mm wide (its second number). The shelf can be made to take %.2f mm "
                             "at most, or one of its ribs would stand in the back wall: file back the two edges at "
                             "the ends of the row of three leads, where they carry no copper" %
                             (width, _down(hall_board_max_width())))
    return length, width


def hall_table():
    """x0, x1 of the hall sensor shelf, and the inner faces of its two ribs.
    The shelf stops short of the lead end of the sensor body: the breakout
    board (P.HALL_BOARD, 12.4 mm long in the old build) has to drop in flat
    between the edge of the shelf and the corner post before it slides on
    (cad/build.py checks that). A longer board makes the shelf end earlier,
    a wider one moves the ribs apart, and with them the bridge under the
    shelf grows. A board too long or too wide raises a HallBoardError."""
    length, width = hall_board_size()
    post = plate_pilasters()[1][0]                  # the face of the corner post at the partition and the back wall
    x1 = min(P.HALL_X + P.HALL[1] / 2 - P.HALL_SHELF_SHORT, post - length - HALL_DROP_CLEAR)
    half = width / 2 + HALL_RIB_CLEAR
    return P.HALL_X - 5.0, x1, P.HALL_Y - half, P.HALL_Y + half


def hall_board_check():
    """Raises a HallBoardError with a plain message if the shelf cannot be made for
    P.HALL_BOARD and P.HALL_BOARD_LEAD. cad/build.py calls it before any part is made.
    The board's edge beside the sensor's tip lies at HALL_X - HALL_BOARD_LEAD, and the row of
    lead holes 2.2 mm beyond the middle of the sensor (cad/parts/scan_head.py, hall_board())."""
    x1 = hall_table()[1]                            # checks HALL_BOARD as well
    lead = P.HALL_BOARD_LEAD
    if not (isinstance(lead, (int, float)) and not isinstance(lead, bool) and math.isfinite(lead)):
        raise HallBoardError("HALL_BOARD_LEAD has to be one number in mm, as in 2.4. It is %r" % (lead,))
    under = x1 - (P.HALL_X - lead)                  # the length of board under the shelf once the piece is on
    if under < HALL_UNDER_MIN - 1e-9:
        least = math.ceil((HALL_UNDER_MIN - (x1 - P.HALL_X) + 2.2) * 100.0 - 1e-6) / 100.0
        raise HallBoardError("HALL_BOARD_LEAD is %.2f: only %.2f mm of the board would lie under the shelf, and "
                             "%.1f mm is needed to hold it. For a board of this length the row of lead holes has "
                             "to be at least %.2f mm from the board's edge beside the sensor's tip" %
                             (lead, max(0.0, _down(under)), HALL_UNDER_MIN, least))


# --------------------------------------------------------------------------
# The part
# --------------------------------------------------------------------------
def base():
    zf, zb, zt = P.Z_FLOOR, P.Z_BED, P.WALL_TOP
    env = envelope()
    shell = cut(env, [interior_face(zf).extrude(V(0, 0, zt - zf + 1))])

    add = []
    # partition between the scan chamber and the spectrograph
    add.append(box(P.X_PARTITION, P.X_BLOCK_FRONT, P.Y_BACK - 1, P.Y_FENCE + 1, zf - 1, zt))
    # pad under the core block
    add.append(box(P.X_BLOCK_FRONT - 1, P.X_BLOCK_REAR, -P.BLOCK_HALF, P.Y_FENCE + 1, zf - 1, P.BLOCK_BOTTOM))
    # grating wall
    add.append(box(P.X_GWALL_FRONT, P.X_GWALL_REAR, -90, P.Y_FENCE + 1, zf - 1, P.GWALL_TOP).common(env))
    # posts for the motor plate and the lid
    for r in plate_pilasters():
        add.append(_post(r, P.PLATE_SEAT_Z))
    for r in lid_pilasters():
        add.append(_post(r, zt))
    # camera wall posts
    u0, u1, v0, v1 = arm_pilaster_neg()
    add.append(to_arm(box(u0, u1 + 1, v0 - 1, v1, zf - 1, zt)))
    u0, u1, v0, v1 = arm_pilaster_pos()
    post = to_arm(box(u0, u1 + 1, v0, v1, zb, 6.0))
    probe = to_arm(cyl_x(P.U_PLATE - INS_D, P.U_PLATE, INS_R + P.PILASTER_WALL, P.CAM_CLAMP_V, 0.0))
    if probe.common(env).Volume > 0.9999 * probe.Volume:
        post = post.common(env)                 # the insert fits inside the walls: trim the post flush
    add.append(post)
    # lens rest: a ring on a post, with two gussets toward the camera wall
    ru0, ru1 = P.REST_U
    rr = P.REST_OD / 2
    add.append(to_arm(fuse([box(ru0, ru1, -rr, rr, zf - 1, 0.0), cyl_x(ru0, ru1, rr)])))
    for s in (-1, 1):
        g = prism_xz([(ru1 - 0.5, zf - 1), (ru1 - 0.5, -9.0), (ru1 + 6.5, zf - 1)], -1.0, 1.0)
        g.translate(V(0, s * (rr - 1.1), 0))
        add.append(to_arm(g))
    # hall sensor shelf on two ribs
    hx0, hx1, hy0, hy1 = hall_table()
    add.append(box(hx0, hx1, hy0 - HALL_RIB_T, hy0, zf - 1, P.HALL_Z))
    add.append(box(hx0, hx1, hy1, hy1 + HALL_RIB_T, zf - 1, P.HALL_Z))
    add.append(box(hx0, hx1, hy0 - HALL_RIB_T, hy1 + HALL_RIB_T, P.HALL_Z - P.HALL_SHELF_T, P.HALL_Z))
    # ears for table screws (6.6 mm slots, 50 mm apart: fits 25 mm and 1 inch grids).
    # 3 mm of plastic past each end of a slot, and room for a 16 mm washer beside the wall
    y_out = P.Y_BACK - P.WALL_T
    for xc in EARS_X:
        add.append(box(xc - 10, xc + 10, y_out - 15.5, y_out + 1, zb, zb + 5.0))

    body = fuse([shell] + add)

    cuts = []
    # objective passes through the partition
    cuts.append(cyl_x(P.X_PARTITION - 1, P.X_BLOCK_FRONT + 1, P.PARTITION_HOLE_D / 2))
    # scan window in the front wall, straight-ahead port in the left wall
    cuts.append(box(P.X_MIRROR - P.WINDOW[0] / 2, P.X_MIRROR + P.WINDOW[0] / 2,
                    P.Y_FENCE - EPS, P.Y_FENCE + P.WALL_T + 1, -P.WINDOW[1] / 2, P.WINDOW[1] / 2))
    cuts.append(cyl_x(P.X_CHAMBER - P.WALL_T - 1, P.X_CHAMBER + EPS, P.PORT_D / 2))
    # grating wall: filter slot (round bottom on the axis), baffle, cartridge slot
    fr = P.FILTER_D / 2 + 0.2
    fx0, fx1 = P.X_FILTER_SLOT, P.X_FILTER_SLOT + P.FILTER_SLOT_W
    cuts.append(box(fx0, fx1, -fr, fr, 0.0, P.GWALL_TOP + 1))
    cuts.append(cyl_x(fx0, fx1, fr))
    cx0, cx1 = P.X_CART_SLOT, P.X_CART_SLOT + P.CART_SLOT_W
    cuts.append(box(cx0, cx1, -P.CART_W / 2 - 0.2, P.CART_W / 2 + 0.2, P.CART_BOTTOM, P.GWALL_TOP + 1))
    cuts.append(cyl_x(P.X_GWALL_FRONT - EPS, fx0 + EPS, P.GWALL_FRONT_D / 2))
    cuts.append(cyl_x(fx1 - EPS, cx0 + EPS, P.BAFFLE_D / 2))
    cuts.append(cyl_x(cx1 - EPS, P.X_GWALL_REAR + EPS, P.BAFFLE_D / 2 + 1.0))
    # camera wall opening, and the bore of the lens rest (lifted so the lens
    # head resting on its floor is centred), with a lead-in from the camera side
    cuts.append(to_arm(teardrop_x(P.U_WALL - EPS, P.U_PLATE + EPS, P.CAM_WALL_OPENING_D / 2)))
    rb = P.REST_BORE_D / 2
    lift = rb - P.CAM_HEAD_D / 2
    # (the teardrop's peak is cut off below the top of the ring, so the ring stays closed.
    # The cut leaves a 1.6 mm roof whose underside is on a 0.2 mm layer: 35.4 mm above the bed)
    cuts.append(to_arm(teardrop_x(ru0 - EPS, ru1 + EPS, rb, 0.0, lift).common(
        box(ru0 - 1, ru1 + 1, -rr, rr, -rr, rr - 1.6))))
    cuts.append(to_arm(cone_x(ru1 - 0.8, ru1 + EPS, rb, rb + 0.8, 0.0, lift)))
    # heat-set insert holes: block hold-downs, motor plate, lid, camera plate
    for x, y in P.BLOCK_SCREWS:
        cuts.append(cyl_z(zb + 1.0, P.BLOCK_BOTTOM + EPS, INS_R, x, y))
    for x, y in plate_screws():
        cuts.append(cyl_z(P.PLATE_SEAT_Z - INS_D, P.PLATE_SEAT_Z + EPS, INS_R, x, y))
    for x, y in lid_screws():
        cuts.append(cyl_z(zt - INS_D, zt + EPS, INS_R, x, y))
    for s in (-1, 1):
        cuts.append(to_arm(cyl_x(P.U_PLATE - INS_D, P.U_PLATE + EPS, INS_R, s * P.CAM_CLAMP_V, 0.0)))
    # tripod nut under the core block: 1/4"-20 hex nut dropped in from the top
    cuts.append(hexagon_z(zb + 1.5, P.BLOCK_BOTTOM + EPS, 11.5))
    cuts.append(cyl_z(zb - 1, zb + 2, 3.4))
    # hall sensor pocket, open toward +X so sensor and breakout slide on together. Its floor is
    # thinner than the gap between the old sensor and its board, which leaves room for bridge sag.
    # The closed end is the stop that sets where the sensor sits along the magnet's path, so it has
    # no allowance. The mouth is widened at 45 degrees so that the sensor finds its way in
    px0, pw = P.HALL_X - P.HALL[1] / 2, P.HALL[0] / 2 + P.HALL_POCKET_SIDE
    pz0, pz1 = P.HALL_Z - P.HALL_SHELF_T + P.HALL_POCKET_FLOOR, P.HALL_Z + EPS
    cuts.append(box(px0, hx1 + EPS, P.HALL_Y - pw, P.HALL_Y + pw, pz0, pz1))
    li = P.HALL_POCKET_LEAD_IN
    for s in (-1, 1):
        ys = P.HALL_Y + s * pw
        wedge = [(hx1 - li, ys - s * EPS), (hx1 + EPS, ys - s * EPS), (hx1 + EPS, ys + s * (li + EPS))]
        cuts.append(prism_xy(wedge if s > 0 else wedge[::-1], pz0, pz1))       # counter-clockwise both times
    # table screw slots
    for xc in EARS_X:
        yc = y_out - 8.5
        cuts.append(fuse([box(xc - 3.7, xc + 3.7, yc - 3.3, yc + 3.3, zb - 1, zb + 6),
                          cyl_z(zb - 1, zb + 6, 3.3, xc - 3.7, yc), cyl_z(zb - 1, zb + 6, 3.3, xc + 3.7, yc)]))

    return check("base", cut(body, cuts))
