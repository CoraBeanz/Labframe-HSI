"""Grating cartridge: a flat tile that drops into its slot in the grating wall.

Three versions share the same outside:
  film     the 500 lines/mm film on hand, taped into a shallow recess
  glass13  a 12.7 mm square, 3 mm thick glass grating (Thorlabs GT13-03)
  glass25  a 25 mm square, 3 mm thick glass grating (Thorlabs GTI25-03)
The grating sits on the rear face, the side toward the camera.
"""
from common import P, box, cut, cyl_x, check, EPS


def cartridge(kind="film"):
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
    if kind == "film":
        cuts.append(box(x1 - 0.3, x1 + EPS, -8.0, 8.0, -8.0, 8.0))            # film recess
        for za, zb in ((9.5, 13.0), (-13.0, -9.5)):                           # the grooves run this way
            cuts.append(box(x1 - 0.4, x1 + EPS, -0.4, 0.4, za, zb))
    else:
        side = {"glass13": 12.7, "glass25": 25.0}[kind] + 0.3
        cuts.append(box(x1 - (P.GLASS_GRATING_T + 0.1), x1 + EPS, -side / 2, side / 2, -side / 2, side / 2))
    return check("cartridge_" + kind, cut(body, cuts))
