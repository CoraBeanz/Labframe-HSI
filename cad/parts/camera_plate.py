"""Camera plate: carries the Arducam B0332 on the outside of the camera wall.

Two M3 screws in arc slots clamp it. Loosen them and the plate turns a few
degrees about the optical axis (to line the spectrum up with the pixel rows)
and floats half a millimetre sideways, so the camera lens can settle into
the lens rest inside the base without being forced.
"""
import math

from common import P, box, cut, cyl_x, fuse, prism_yz, to_arm, check, EPS


def _arc_slot(u0, u1, sign):
    """Slot for one clamp screw: an arc about the optical axis."""
    r, hw = P.CAM_CLAMP_V, P.CAM_SLOT_W / 2
    a_max = P.CAM_CLOCKING_DEG
    base = 0.0 if sign > 0 else 180.0
    angs = [math.radians(base + a_max * (k / 10.0 - 1.0)) for k in range(21)]
    pts = [((r + hw) * math.cos(a), (r + hw) * math.sin(a)) for a in angs]
    pts += [((r - hw) * math.cos(a), (r - hw) * math.sin(a)) for a in reversed(angs)]
    ends = [cyl_x(u0, u1, hw, r * math.cos(a), r * math.sin(a)) for a in (angs[0], angs[-1])]
    return fuse([prism_yz(pts, u0, u1)] + ends)


def camera_plate_local():
    """The plate in camera-arm coordinates (x = u, y = v, z = w)."""
    u0 = P.U_PLATE
    u1 = u0 + P.CAM_PLATE_T
    hw, hh = P.CAM_PLATE[0] / 2, P.CAM_PLATE[1] / 2
    hp = P.CAM_HOLE_PITCH / 2
    so_top = u1 + P.CAM_STANDOFF_H
    ri = P.CAM_BOARD / 2 + 0.3
    ro = ri + 1.6
    rim_top = so_top + P.CAM_PCB_T
    corners = [(sy * hp, sz * hp) for sy in (-1, 1) for sz in (-1, 1)]

    parts = [box(u0, u1, -hw, hw, -hh, hh)]
    parts += [cyl_x(u1 - 0.5, so_top, 3.25, y, z) for y, z in corners]            # standoffs
    rim = cut(box(u1 - 0.5, rim_top, -ro, ro, -ro, ro), [box(u1 - 1, rim_top + 1, -ri, ri, -ri, ri)])
    parts.append(rim)                                                             # light rim round the board
    body = fuse(parts)

    cuts = [cyl_x(u0 - 1, u1 + 1, P.CAM_PLATE_HOLE_D / 2)]                         # lens holder passes through
    cuts += [cyl_x(so_top - P.INSERT_M2_DEPTH, so_top + EPS, P.INSERT_M2_HOLE / 2, y, z) for y, z in corners]
    for s in (-1, 1):
        cuts.append(_arc_slot(u0 - 1, u1 + 1, s))
        # thin the rim beside each clamp screw so its washer has room when the plate floats
        y0, y1 = (ri + 0.8, ro + 1) if s > 0 else (-ro - 1, -ri - 0.8)
        cuts.append(box(u1 + EPS, rim_top + 1, y0, y1, -6.5, 6.5))
    # a small notch in the top edge marks the middle, to judge the clocking by eye
    cuts.append(box(u0 - 1, u1 + 1, -0.5, 0.5, hh - 1.5, hh + 1))
    return check("camera_plate", cut(body, cuts))


def camera_plate():
    return to_arm(camera_plate_local())
