"""Lid over the spectrograph (everything behind the partition).

Three M3 screws. Underneath it has a lip that drops inside the walls, a
curtain that overlaps the top of the grating wall so no light gets over it,
a tongue that keeps the filter down in its slot and a pad over the cartridge.
"""
from common import P, box, cut, cyl_z, fuse, to_arm, check
from FreeCAD import Vector as V
from parts import base as B


def lid():
    zt = P.WALL_TOP
    z1 = zt + P.LID_T
    t, depth, clr = P.LID_LIP
    behind = box(P.X_PARTITION, 500, -500, 500, zt - 50, z1 + 1)
    slab = B.envelope(zt, z1).common(behind)

    # lip: a band just inside the walls
    outer = B.interior_face(zt - depth, clr).extrude(V(0, 0, depth + 0.5))
    inner = B.interior_face(zt - depth - 1, clr + t).extrude(V(0, 0, depth + 3))
    xs = P.X_BLOCK_FRONT + clr
    lip = outer.cut(inner).common(box(xs, 500, -500, 500, zt - depth, z1))
    lip_front = box(xs, xs + t, P.Y_BACK + clr, P.Y_FENCE - clr, zt - depth, zt + 0.5)
    keep_out = []
    g = 0.4
    for x0, x1, y0, y1 in B.lid_pilasters():
        keep_out.append(box(x0 - g, x1 + g, y0 - g, y1 + g, zt - depth - 1, zt))
    u0, u1, v0, v1 = B.arm_pilaster_neg()
    keep_out.append(to_arm(box(u0 - g, u1 + 1, v0 - 1, v1 + g, zt - depth - 1, zt)))
    lip = cut(fuse([lip, lip_front]), keep_out)

    inside = B.interior_face(zt - 30, 0.5).extrude(V(0, 0, 31))
    # curtain: hangs just in front of the grating wall and overlaps its top
    curtain = box(P.X_GWALL_FRONT - 2.0, P.X_GWALL_FRONT - 0.8, -500, 500, P.GWALL_TOP - 2.0, zt + 0.5).common(inside)
    # tongue down the filter slot, pad over the cartridge
    xf = P.X_FILTER_SLOT + P.FILTER_SLOT_W / 2
    tongue = box(xf - 1.2, xf + 1.2, -5.0, 5.0, P.FILTER_D / 2 + 0.35, zt + 0.5)
    xk = P.X_CART_SLOT + P.CART_SLOT_W / 2
    pad = box(xk - 1.5, xk + 1.5, -10.0, 10.0, P.CART_BOTTOM + P.CART_H + 0.3, zt + 0.5)

    body = fuse([slab, lip, curtain, tongue, pad])
    holes = [cyl_z(zt - 1, z1 + 1, P.M3_CLEAR / 2, x, y) for x, y in B.lid_screws()]
    return check("lid", cut(body, holes))
