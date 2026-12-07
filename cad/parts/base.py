"""Base: one print that carries everything else.

It prints floor down with no supports. Seen from above:

    left end      scan chamber: mirror motor on top, scan window in the front wall
    partition     wall with a slot for the objective, open to the top; the core block butts against it
    pad + fence   the core block sits on the pad, pushed against the front wall
    grating wall  slots for the long-pass filter and the grating cartridge
    camera wall   at the end of the camera arm; the camera plate bolts to its outside
"""
import Part
from common import (P, box, cone_x, cut, cyl_x, cyl_y, cyl_z, fuse, hexagon_z, line_hit_y, prism_xz, prism_yz,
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


def hall_post():
    """x0, x1, y0, y1 of the post the hall sensor sat on up to the ninth revision.
    Since the tenth the sensor sits on the hall arm (parts/scan_head.py), and the
    post is kept, unused, so that a base printed before stays good. It was made
    for a bare A3144 with three wires soldered to its legs: the body in a pocket
    in the top of the post, against the pocket's closed end, and its leg end
    HALL_OVERHANG out over the post's edge toward the partition, so that the legs
    could be bent down in front of the post."""
    back, side = P.HALL_POST
    half = P.HALL[0] / 2 + P.HALL_POCKET_SIDE + side
    return (P.HALL_X - P.HALL[1] / 2 - back, P.HALL_X + P.HALL[1] / 2 - P.HALL_OVERHANG,
            P.HALL_Y - half, P.HALL_Y + half)


def hall_cable_hole():
    """x, z of the middle of the old hole in the back wall for the hall sensor's wires, and its diameter.
    Unused since the tenth revision, like the post: the wires now leave over the back wall."""
    dx, dz, d = P.HALL_CABLE_HOLE
    return P.HALL_X + dx, P.Z_FLOOR + dz, d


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
    # the old post for the hall sensor: unused since the tenth revision, kept so that a base printed before stays good
    hx0, hx1, hy0, hy1 = hall_post()
    add.append(box(hx0, hx1, hy0, hy1, zf - 1, P.HALL_Z))
    # ears for table screws (6.6 mm slots, 50 mm apart: fits 25 mm and 1 inch grids).
    # 3 mm of plastic past each end of a slot, and room for a 16 mm washer beside the wall
    y_out = P.Y_BACK - P.WALL_T
    for xc in EARS_X:
        add.append(box(xc - 10, xc + 10, y_out - 15.5, y_out + 1, zb, zb + 5.0))

    body = fuse([shell] + add)

    cuts = []
    # the objective passes through the partition in a slot that is open to the top, so that the core
    # block can be lowered in with the objective already screwed into it. The bottom of the slot is
    # round, and its top has a 45 degree lead-in. The lid's key closes it above the lens (parts/lid.py)
    sr, lead = P.PARTITION_SLOT_W / 2, P.PARTITION_SLOT_LEAD
    cuts.append(cyl_x(P.X_PARTITION - 1, P.X_BLOCK_FRONT + 1, sr))
    cuts.append(prism_yz([(-sr, 0.0), (sr, 0.0), (sr, zt - lead), (sr + lead, zt), (sr + lead, zt + 1),
                          (-sr - lead, zt + 1), (-sr - lead, zt), (-sr, zt - lead)],
                         P.X_PARTITION - 1, P.X_BLOCK_FRONT + 1))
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
    # the old hall sensor pocket in the top of that post, open toward +X, where the sensor's three
    # legs left. Its closed end was the stop that set where the sensor sat along the magnet's path
    px0, pw = P.HALL_X - P.HALL[1] / 2, P.HALL[0] / 2 + P.HALL_POCKET_SIDE
    cuts.append(box(px0, hx1 + EPS, P.HALL_Y - pw, P.HALL_Y + pw, P.HALL_Z - P.HALL_POCKET_DEPTH, P.HALL_Z + EPS))
    # the old hole in the back wall for the sensor's three wires
    cx, cz, cd = hall_cable_hole()
    cuts.append(cyl_y(P.Y_BACK - P.WALL_T - 1, P.Y_BACK + EPS, cd / 2, cx, cz))
    # table screw slots
    for xc in EARS_X:
        yc = y_out - 8.5
        cuts.append(fuse([box(xc - 3.7, xc + 3.7, yc - 3.3, yc + 3.3, zb - 1, zb + 6),
                          cyl_z(zb - 1, zb + 6, 3.3, xc - 3.7, yc), cyl_z(zb - 1, zb + 6, 3.3, xc + 3.7, yc)]))

    return check("base", cut(body, cuts))
