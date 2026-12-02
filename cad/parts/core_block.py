"""Core block and slit clamp.

The core block is the one part where accuracy matters. The objective, the
slit and the collimator all sit in it, on one bore that the printer draws as
a stack of circles, so they are in line with each other however the rest of
the instrument turns out. It prints with the bore upright: front face on the
bed.

  objective thread  ->  septum (field mask)  ->  slit slot  ->  baffle bore  ->  collimator thread

The slit disc drops into the slot from the top with its engraved face toward
the objective. That face seats on the datum: the rear of the solid objective
wall, which prints as a clean top surface. Two 45 degree ramps at the bottom
of the slot and the 45 degree nose of the clamp at the top push the disc
forward onto the datum and centre it at the same time.
"""
import math

from common import (P, box, cone_x, cut, cyl_x, cyl_z, fuse, m12_major_r, m12_thread,
                    prism_xz, prism_yz, check, EPS)
from FreeCAD import Vector as V


def _slot_profile(top):
    """Slit slot seen along X: straight sides, a V at the bottom that clears
    the disc rim by SEAT_CLEAR, and a flat floor."""
    r = (P.SLIT_DISC_D / 2 + P.SEAT_CLEAR) * math.sqrt(2)
    hw = P.SLOT_HALF_W
    zc = -r + hw                      # where the V meets the straight sides
    yb = r + P.SLOT_FLOOR             # half-width of the flat floor
    return [(-hw, top), (-hw, zc), (-yb, P.SLOT_FLOOR), (yb, P.SLOT_FLOOR), (hw, zc), (hw, top)]


def _ramp(sign):
    """45 degree seat ramp on one V flat. Its face passes through the rear
    edge of the disc rim, so pushing the disc down slides it forward."""
    r_flat = P.SLIT_DISC_D / 2 + P.SEAT_CLEAR
    leg = P.NOSE_GAP + P.SEAT_CLEAR
    xs = P.X_SLOT_REAR
    # drawn at "6 o'clock" (radius = -Z), then turned 45 degrees to its flat
    pts = [(xs - leg, -r_flat), (xs, -(r_flat - leg)), (xs + 0.3, -(r_flat - leg)),
           (xs + 0.3, -(r_flat + 0.3)), (xs - leg, -(r_flat + 0.3))]
    w = prism_xz(pts, -3.0, 3.0)
    w.rotate(V(0, 0, 0), V(1, 0, 0), 45.0 * sign)
    return w


def core_block():
    xf, xr = P.X_BLOCK_FRONT, P.X_BLOCK_REAR
    h, zb, zt = P.BLOCK_HALF, P.BLOCK_BOTTOM, P.BLOCK_TOP
    r_thread = m12_major_r()
    # 45 degree lead-in at the mouth of each thread. It runs from outside the major
    # diameter down through the thread crests to just inside the minor diameter, so
    # its surface crosses the thread flanks instead of lying on the major cylinder
    # (a cone that ends exactly on that cylinder leaves open seams in the STL).
    r_in = r_thread - 1.0825 * P.M12_PITCH / 2 - 0.1
    r_out = r_thread + 0.7
    lead = r_out - r_in

    body = box(xf, xr, -h, h, zb, zt)
    body = body.makeChamfer(P.BLOCK_CHAMFER, body.Edges)

    # slit slot, then the two seat ramps back in
    slot = prism_yz(_slot_profile(zt + 1), P.X_DATUM, P.X_SLOT_REAR)
    body = cut(body, [slot])
    body = fuse([body, _ramp(+1), _ramp(-1)])

    mz, my = P.FIELD_MASK[0] / 2, P.FIELD_MASK[1] / 2
    bz = P.BAFFLE_BORE_D / 2
    cuts = [
        # objective thread with a lead-in, up to the septum
        m12_thread(xf, P.X_SEPTUM_FRONT, "start"),
        cone_x(xf - EPS, xf + lead, r_out + EPS, r_in),
        # field mask window through the septum
        box(P.X_SEPTUM_FRONT - EPS, P.X_DATUM + EPS, -my, my, -mz, mz),
        # the septum prints as a bridge over the objective bore: leave its first
        # layer open across the bore at the window's height, so the next layer
        # can bridge the short way and the window comes out square
        box(P.X_SEPTUM_FRONT - EPS, P.X_SEPTUM_FRONT + 0.2, -8, 8, -mz, mz).common(
            cyl_x(P.X_SEPTUM_FRONT - 1, P.X_SEPTUM_FRONT + 1, r_thread)),
        # baffle bore between the slot and the collimator thread, with the same
        # two-step bridge over the slot
        cyl_x(P.X_SLOT_REAR - EPS, P.X_COLL_THREAD_START + EPS, bz),
        box(P.X_SLOT_REAR - EPS, P.X_SLOT_REAR + 0.2, -P.SLOT_HALF_W, P.SLOT_HALF_W, -bz, bz),
        box(P.X_SLOT_REAR - EPS, P.X_SLOT_REAR + 0.4, -bz, bz, -bz, bz),
        # collimator thread with a lead-in at the rear face
        m12_thread(P.X_COLL_THREAD_START, xr, "end"),
        cone_x(xr - lead, xr + EPS, r_in, r_out + EPS),
        # finger recess in front of the disc
        box(P.X_DATUM - P.SADDLE[0], P.X_DATUM + EPS, -P.SADDLE[1], P.SADDLE[1], P.SADDLE[2], zt + 1),
        # slit clamp screw: M3 heat-set insert in the top
        cyl_z(zt - (P.INSERT_M3_DEPTH - 0.5), zt + 1, P.INSERT_M3_HOLE / 2, P.X_CLAMP_SCREW, 0.0),
    ]
    for x, y in P.BLOCK_SCREWS:      # hold-down screws, heads deep in counterbores
        cuts.append(cyl_z(zb - 1, zt + 1, P.BLOCK_SCREW_CLEAR / 2, x, y))
        cuts.append(cyl_z(zb + P.BLOCK_SCREW_LEDGE, zt + 1, P.M3_HEAD_D / 2, x, y))
    return check("core_block", cut(body, cuts))


def clamp_contact():
    """Point on the disc's rear top edge where the clamp nose bears."""
    return P.X_DATUM + P.SLIT_DISC_T, P.SLIT_DISC_D / 2


def slit_clamp():
    """Toe clamp for the slit disc. One M3 screw. The 45 degree nose presses on
    the top rear edge of the disc: down onto the ramps and forward onto the datum."""
    zt = P.BLOCK_TOP
    xc, zc = clamp_contact()
    z0 = zt + P.CLAMP_HEEL                 # underside of the clamp body
    z1 = z0 + P.CLAMP_T
    x_rear = P.X_BLOCK_REAR - P.BLOCK_CHAMFER
    x_tip_rear = P.X_SLOT_REAR - 0.6       # well clear of the slot's rear wall: its top is the underside of a bridge
    z_tip = zc - 0.9
    x_tip_front = xc + (zc - z_tip)        # the 45 degree face meets the tip here
    x_front = xc - 1.5
    z_front = zc + 1.5
    profile = [(x_front, z1), (x_rear, z1), (x_rear, zt), (x_rear - 1.2, zt), (x_rear - 1.2, z0),
               (x_tip_rear, z0), (x_tip_rear, z_tip), (x_tip_front, z_tip), (x_front, z_front)]
    body = prism_xz(profile, -P.CLAMP_W / 2, P.CLAMP_W / 2)
    hole = cyl_z(zt - 1, z1 + 1, P.M3_CLEAR / 2, P.X_CLAMP_SCREW, 0.0)
    return check("slit_clamp", cut(body, [hole]))
