"""Grating cartridge: a flat tile that drops into its slot in the grating wall.

Three versions share the same outside:
  film     the 500 lines/mm film on hand, taped into a shallow recess
  glass25  a 25 mm square, 3 mm thick glass grating (Thorlabs GT25-03 or GTI25-03)
  glass13  a 12.7 mm square, 3 mm thick glass grating (Thorlabs GT13-03)
The grating sits on the rear face, the side toward the camera.

The glass25 cartridge is drawn for every grating Thorlabs may send: 24.5 to 25.5 mm on a side and
2.5 to 3.5 mm thick. The glass is touched on its ground edges and on its flat face only. The flat
face lies on a thin floor, the grooved face ends below the rim of the pocket, so that it cannot
reach the wall of the slot, and a printed spring presses on the top edge, so that the glass stays
in the pocket while the cartridge is carried. glass13 is the first drawing, for a grating of
exactly 12.7 x 12.7 x 3.0 mm, and has none of this.
"""
from common import P, box, cut, cyl_x, check, fuse, EPS


def glass25_numbers():
    """Sizes of the glass25 cartridge, worked out once for the part and for the checks in build.py.
    Heights are along Z in the assembly, measured from the optical axis."""
    tol = P.GLASS_GRATING_TOL
    s_max, s_min = P.GLASS25_SIDE + tol, P.GLASS25_SIDE - tol
    t_max, t_min = P.GLASS_GRATING_T + tol, P.GLASS_GRATING_T - tol
    half = s_max / 2 + P.CART_GLASS_ROOM                 # the pocket is square and centred on the axis
    top_max, top_min = -half + s_max, -half + s_min      # top edge of the largest and of the smallest glass
    tip = top_min - P.CART_SPRING_PRELOAD                # lowest point of the tooth with no glass in
    beam0 = half + P.CART_SPRING_GAP
    beam1 = beam0 + P.CART_SPRING_T
    length = P.CART_SPRING_TOOTH_Y - P.CART_SPRING_ROOT_Y            # from the root to the middle of the tooth
    push_max = top_max - tip                             # how far the largest glass lifts the tooth
    # beyond the tooth the beam goes on straight, at the slope it has there: 3/2 of push over length
    end_rise = push_max * (1 + 1.5 * (P.CART_SPRING_TOOTH_W / 2) / length)
    return {
        "glass_side_mm": [s_min, s_max], "glass_thickness_mm": [t_min, t_max],
        "pocket_half": half, "pocket_depth": P.CART_T - P.CART_GLASS_FLOOR,
        "top_max": top_max, "top_min": top_min, "tip": tip, "beam0": beam0, "beam1": beam1,
        "length": length, "push_max": push_max, "window_top": beam1 + end_rise + P.CART_SPRING_FREE,
        # largest strain in the beam, at its root: 3/2 * thickness * push / length^2
        "strain_max": 1.5 * P.CART_SPRING_T * push_max / length ** 2,
    }


def _glass25_cuts_and_spring(x0, x1):
    n = glass25_numbers()
    half, hw = n["pocket_half"], P.CART_W / 2
    xf = x0 + P.CART_GLASS_FLOOR
    xs = x1 - P.CART_SPRING_LOW
    ty, tw = P.CART_SPRING_TOOTH_Y, P.CART_SPRING_TOOTH_W
    right = ty + tw / 2 + 0.8                                        # where the spring's window ends
    cuts = [
        box(xf, x1 + EPS, -half, half, -half, half),                 # pocket: the glass lies on the floor
        box(x0 - EPS, x1 + EPS, P.CART_SPRING_ROOT_Y, right, half - EPS, n["window_top"]),   # window the spring bends in
        box(x0 - EPS, xf + EPS, ty - tw / 2 - 0.8, right, n["tip"] - 0.6, half),             # no floor under the tooth
    ]
    for side in (1, -1):                                             # room for a finger on each side edge of the glass
        ya, yb = sorted((side * (half - EPS), side * (hw + EPS)))
        cuts.append(box(x0 + P.CART_GRIP_H, x1 + EPS, ya, yb, -P.CART_GRIP_Z, P.CART_GRIP_Z))
    dy, dz, dd, depth = P.CART_DOT
    cuts.append(cyl_x(x1 - depth, x1 + EPS, dd / 2, y=dy, z=dz))     # dimple: the bright spectrum goes to this side
    spring = [
        box(x0, xs, P.CART_SPRING_ROOT_Y - 1.0, ty + tw / 2, n["beam0"], n["beam1"]),
        box(x0, xs, ty - tw / 2, ty + tw / 2, n["tip"] + tw / 2, n["beam0"] + EPS),
        # round end: a line across the edge of the glass. Trimmed at the top of the beam, so that
        # nothing stands above the beam where it has to rise
        cyl_x(x0, xs, tw / 2, y=ty, z=n["tip"] + tw / 2).common(
            box(x0, xs, ty - tw / 2, ty + tw / 2, n["tip"], n["beam1"])),
    ]
    return cuts, spring


def cartridge(kind="film", with_spring=True):
    """`with_spring=False` leaves the spring off the glass25 cartridge: build.py tries the largest
    glass in that frame, because the free spring stands where the glass goes."""
    x0 = P.X_CART_SLOT + 0.2
    x1 = x0 + P.CART_T
    hw = P.CART_W / 2
    z0 = P.CART_BOTTOM
    z1 = z0 + P.CART_H
    body = box(x0, x1, -hw, hw, z0, z1)
    low = [e for e in body.Edges if all(abs(v.Z - z0) < 1e-6 for v in e.Vertexes)]
    body = body.makeChamfer(0.8, low)                      # lead-in at the bottom
    bed = [e for e in body.Edges if all(abs(v.X - x0) < 1e-6 and abs(abs(v.Y) - hw) < 1e-6 for v in e.Vertexes)]
    body = body.makeChamfer(0.4, bed)                      # the two long edges on the bed: no first-layer ridge to bind in the slot
    cuts = [cyl_x(x0 - 1, x1 + 1, P.CART_APERTURE_D / 2)]
    spring = []
    if kind == "film":
        cuts.append(box(x1 - 0.3, x1 + EPS, -8.0, 8.0, -8.0, 8.0))            # film recess
        for za, zb in ((9.5, 13.0), (-13.0, -9.5)):                           # the grooves run this way
            cuts.append(box(x1 - 0.4, x1 + EPS, -0.4, 0.4, za, zb))
    elif kind == "glass25":
        more, spring = _glass25_cuts_and_spring(x0, x1)
        cuts += more
    else:
        side = {"glass13": 12.7}[kind] + 0.3
        cuts.append(box(x1 - (P.GLASS_GRATING_T + 0.1), x1 + EPS, -side / 2, side / 2, -side / 2, side / 2))
    shape = cut(body, cuts)
    if spring and with_spring:
        shape = fuse([shape] + spring)
    return check("cartridge_" + kind, shape)


def glass25_grating(side, thickness, lifted=0.0):
    """A stand-in for the glass, for the checks: lying on the floor of the glass25 cartridge and
    standing on the bottom wall of its pocket, or `lifted` above that wall."""
    x0 = P.X_CART_SLOT + 0.2 + P.CART_GLASS_FLOOR
    half = glass25_numbers()["pocket_half"]
    return box(x0, x0 + thickness, -side / 2, side / 2, -half + lifted, -half + lifted + side)
