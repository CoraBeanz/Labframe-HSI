"""Small extras: the thread fit-test coupon and a printed test slit."""
from common import P, box, cone_x, cut, cyl_x, m12_major_r, m12_thread, check, EPS
from FreeCAD import Vector as V

COUPON_CLEARANCES = (0.2, 0.3, 0.4)


def fit_coupon():
    """Print this first. Three M12 x 0.5 threads with 0.2, 0.3 and 0.4 mm of
    clearance, marked with one, two and three notches, plus an M3 and an M2
    heat-set insert hole and an M3 clearance hole. Screw the lenses into each
    thread and print the core block that matches the one that turns smoothly
    without wobble: core_block_tight, core_block or core_block_loose."""
    t = 8.0
    body = box(0, t, 0, 54, 0, 28)
    cuts = []
    for k, c in enumerate(COUPON_CLEARANCES):
        y = 9.5 + 17.5 * k
        th = m12_thread(0.0, t, "end", clearance=c)
        # the same 45 degree lead-in at both mouths as the core block has, so a lens
        # meets the coupon's thread exactly as it will meet the block's
        r_thread = m12_major_r(c)
        r_in = r_thread - 1.0825 * P.M12_PITCH / 2 - 0.1
        r_out = r_thread + 0.7
        lead = r_out - r_in
        for cutter in (th, cone_x(-EPS, lead, r_out + EPS, r_in), cone_x(t - lead, t + EPS, r_in, r_out + EPS)):
            cutter.translate(V(0, y, 18.0))
            cuts.append(cutter)
        for n in range(k + 1):                                   # one notch per step
            cuts.append(box(-1, t + 1, y - 2.5 + 2.0 * n, y - 1.5 + 2.0 * n, 27.0, 29.0))
    cuts.append(cyl_x(t - P.INSERT_M3_DEPTH, t + EPS, P.INSERT_M3_HOLE / 2, 9.5, 5.0))
    cuts.append(cyl_x(t - P.INSERT_M2_DEPTH, t + EPS, P.INSERT_M2_HOLE / 2, 27.0, 5.0))
    cuts.append(cyl_x(-1, t + 1, P.M3_CLEAR / 2, 44.5, 5.0))
    return check("fit_coupon", cut(body, cuts))


BLADE_T = 0.38          # snap-off blade thickness (from the previous build)


def blade_slit_disc():
    """A stand-in for the Thorlabs slit, the same size, for a first look before
    the real one arrives: two pieces of snap-off blade glued into the recess with
    their edges a feeler gauge (0.05 mm) apart. The blade edges end up in the
    same plane as the real slit's foil, so the focus carries over."""
    x0 = P.X_DATUM
    x1 = x0 + P.SLIT_DISC_T
    depth = P.SLIT_FOIL_DEPTH + BLADE_T / 2            # blade edges sit at mid-thickness
    disc = cyl_x(x0, x1, P.SLIT_DISC_D / 2 - 0.05)
    cuts = [box(x0 - EPS, x0 + depth, -9.3, 9.3, -5.3, 5.3),        # two 9 mm wide, 10 mm long blade pieces
            box(x0 - 1, x1 + 1, -1.5, 1.5, -3.5, 3.5),              # light path
            box(x0 - 1, x1 + 1, -0.75, 0.75, P.SLIT_DISC_D / 2 - 1.5, P.SLIT_DISC_D / 2 + 1)]   # "up" notch
    return check("blade_slit_disc", cut(disc, cuts))
