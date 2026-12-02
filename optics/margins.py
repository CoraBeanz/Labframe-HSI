"""The margins the design rests on that the other scripts do not print.

Run it after optics/model.py and optics/light_budget.py:

    python optics/margins.py
    HSI_GRATING=300 python optics/margins.py

Writes optics/results/margins_<pitch>.json and prints the same numbers:

  1. second-order light: where on the sensor it starts, how far that is from
     the red edge, and roughly how strong it is,
  2. the three openings that exist in the CAD but not in the ray-trace model:
     how far the beam stays away from them,
  3. how much bigger the full beam is than the openings that do clip it,
  4. depth of field,
  5. focus travel: what back focus and slit foil depth the two lens threads
     can take up.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import parameters as P  # noqa: E402
import light_budget as LB  # noqa: E402
import model as M  # noqa: E402

RESULTS = Path(__file__).resolve().parent / "results"

# ---- assumptions -------------------------------------------------------------
SECOND_ORDER_VS_FIRST = 0.5   # efficiency of the film in second order at 480 to 495 nm, as a fraction of its
                              # first order at 960 to 990 nm. Not known for this film: a thin phase grating
                              # that gives 20% in first order at 960 nm gives about this much
FOIL_DEPTH_RANGE = (0.0, P.SLIT_DISC_T / 2)   # the foil lies somewhere in the half of the disc nearer its marked face
TRAVEL_MARGIN = 0.3           # mm kept in hand at each end of the collimator's travel
BACK_FOCUS_READING_ERROR = 0.5   # mm, a caliper reading of a lens's back focus


# ---- 1. second-order light ---------------------------------------------------
def filter_transmission(nm, edge_shift_nm=0.0):
    """GG-495, 3 mm, with its two surface reflections. The data-sheet points are
    10 nm apart. Between them the curve is carried the way the makers of filter
    glass plot it, as straight lines in log(-log(transmission)): that reproduces
    the table's own points from their neighbours, which straight lines in the
    logarithm do not (they give 40% at 495 nm from 490 and 500 nm, the table 50%).
    edge_shift_nm moves the whole edge, as from one melt of the glass to the next."""
    pts = sorted(P.FILTER_INTERNAL_T.items())
    xs = [p[0] for p in pts]
    ys = [math.log(-math.log(p[1])) for p in pts]
    return P.FILTER_SURFACES_T * math.exp(-math.exp(float(np.interp(nm - edge_shift_nm, xs, ys))))


def qe(nm):
    """The light budget's sensor curve, carried on in a straight line past its two ends."""
    pts = sorted(LB.QE.items())
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    if nm < xs[0]:
        v = ys[0] + (nm - xs[0]) * (ys[1] - ys[0]) / (xs[1] - xs[0])
    elif nm > xs[-1]:
        v = ys[-1] + (nm - xs[-1]) * (ys[-1] - ys[-2]) / (xs[-1] - xs[-2])
    else:
        v = float(np.interp(nm, xs, ys))
    return max(v, 0.01)


def sensor_position_mm(nm):
    """Where first-order light of this wavelength lands, from the centre of the sensor."""
    theta = math.radians(P.ARM_ANGLE_DEG)
    return P.CAM_F * math.tan(math.asin(nm * 1e-3 / P.GRATING_PERIOD_UM) - theta)


def second_order_share(nm, edge_shift_nm=0.0):
    """Second-order light as a fraction of the first-order signal in the pixel that first-order
    light of this wavelength lands on. Photons per nm from the lamp, the filter, the sensor, the
    grating order, and half the light per pixel because second order spreads each nanometre over
    twice the distance."""
    half = nm / 2.0
    lamp = (LB.blackbody_fraction_per_nm(half, LB.LAMP_TEMP_K) * half) / (LB.blackbody_fraction_per_nm(nm, LB.LAMP_TEMP_K) * nm)
    return (lamp * filter_transmission(half, edge_shift_nm) / filter_transmission(nm, edge_shift_nm)
            * qe(half) / qe(nm) * SECOND_ORDER_VS_FIRST * 0.5)


def _reaches(level, edge_shift_nm):
    """The wavelength at which second-order light reaches this share of the signal."""
    lo, hi = 900.0, 2 * max(P.FILTER_INTERNAL_T)
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if second_order_share(mid, edge_shift_nm) < level else (lo, mid)
    return (lo + hi) / 2


def second_order(summary):
    lo, hi = summary["band_on_sensor_nm"]
    edge_mm = P.SENSOR_W / 2
    rows = {}
    for nm in sorted({round(hi, 1), 2 * P.FILTER_LEAK_NM, 980.0, 2 * P.FILTER_CUT_ON_NM}):
        half = nm / 2.0
        if half > max(P.FILTER_INTERNAL_T):
            continue                  # far above the filter's edge second order is as strong as it gets: no estimate
        rows[int(round(nm))] = dict(comes_from_nm=round(half, 1),
                                    filter_passes_percent_there=round(100 * filter_transmission(half), 2),
                                    lands_mm_from_sensor_centre=round(sensor_position_mm(nm), 3),
                                    second_order_as_percent_of_signal=round(100 * second_order_share(nm), 2))
    start = 2 * P.FILTER_LEAK_NM
    # an individual filter: its edge may sit FILTER_EDGE_TOL_NM either side of the nominal 495 nm,
    # and second-order light then starts twice that far from the nominal limit
    tol = P.FILTER_EDGE_TOL_NM
    filters = {}
    for label, shift in (("edge_%.0f_nm_low" % tol, -tol), ("nominal", 0.0), ("edge_%.0f_nm_high" % tol, tol)):
        limit = start + 2 * shift
        at_edge = second_order_share(hi, shift) if hi / 2.0 <= max(P.FILTER_INTERNAL_T) else None
        filters[label] = dict(
            same_limit_falls_at_nm=round(limit, 1),
            margin_to_red_edge_of_sensor_nm=round(limit - hi, 1),
            second_order_reaches_1_percent_at_nm=round(_reaches(0.01, shift), 1),
            second_order_at_red_edge_of_sensor_percent=None if at_edge is None else round(100 * at_edge, 2),
            second_order_at_the_nominal_limit_percent=round(100 * second_order_share(start, shift), 2))
    return dict(
        counted_from_nm=start,
        red_edge_of_sensor_nm=round(hi, 1),
        margin_nm=round(start - hi, 1),
        margin_mm=round(sensor_position_mm(start) - edge_mm, 3),
        filter_edge_tolerance_nm=tol,
        limit_for_an_individual_filter_nm=[start - 2 * tol, start + 2 * tol],
        strength=rows,
        for_filters_at_the_ends_of_the_tolerance=filters,
        note="Strength is second-order light as a share of the first-order signal in the same pixel, for a "
             "halogen lamp, a scene that reflects 480 to 495 nm as well as 960 to 990 nm, and a filter whose "
             "edge is at exactly 495 nm. It rests on the light budget's sensor curve and on an assumed grating "
             "efficiency, so it is good to a factor of a few. The limit itself moves by twice the edge error of "
             "the individual filter. A negative margin means the limit lies on the sensor: do not use the "
             "columns beyond it.")


# ---- 2 and 3. openings ---------------------------------------------------------
def _points(sg, i):
    return (np.asarray(sg.x[i], float).ravel(), np.asarray(sg.y[i], float).ravel(), np.asarray(sg.z[i], float).ravel())


def _between(sg, a, b, z):
    """Where each ray crosses height z on its straight run from surface a to surface b."""
    xa, ya, za = _points(sg, a)
    xb, yb, zb = _points(sg, b)
    t = (z - za) / (zb - za)
    return xa + t * (xb - xa), ya + t * (yb - ya)


def openings(summary, n=200):
    """Clearance between the rays that reach the sensor and three openings that are not in the model."""
    lo, hi = summary["band_on_sensor_nm"]
    o, info = M.build()
    sg = o.surface_group
    k = {name: i for i, name in enumerate(info["surfaces"])}
    last_before_slit = max(k["objective"], k["objective pupil"])
    worst = dict(mask_along=0.0, mask_across=0.0, bore=0.0, rear_hole=0.0)
    for hx in np.linspace(-1.0, 1.0, 9):
        for w in np.linspace(lo, hi, 11):
            o.trace(Hx=float(hx), Hy=0.0, wavelength=float(w) * 1e-3, num_rays=n, distribution="uniform")
            _, _, ok = M._sensor_frame(o, info)
            if not ok.any():
                continue
            for z in (P.X_SEPTUM_FRONT, P.X_DATUM):                       # the field mask is a window through the septum
                x, y = _between(sg, last_before_slit, k["slit"], z)
                worst["mask_along"] = max(worst["mask_along"], float(np.abs(x[ok]).max()))
                worst["mask_across"] = max(worst["mask_across"], float(np.abs(y[ok]).max()))
            for z in (P.X_SLOT_REAR, P.X_COLL_THREAD_START):              # the plain bore behind the slit
                x, y = _between(sg, k["slit"], k["collimator"], z)
                worst["bore"] = max(worst["bore"], float(np.hypot(x[ok], y[ok]).max()))
            for z in (P.X_CART_SLOT + P.CART_SLOT_W, P.X_GWALL_REAR):     # the hole behind the cartridge
                x, y = _between(sg, k["grating"], k["camera lens"], z)
                worst["rear_hole"] = max(worst["rear_hole"], float(np.hypot(x[ok], y[ok]).max()))
    return dict(
        field_mask_along_the_slit_mm=round(P.FIELD_MASK[0] / 2 - worst["mask_along"], 2),
        field_mask_across_the_slit_mm=round(P.FIELD_MASK[1] / 2 - worst["mask_across"], 2),
        bore_behind_the_slit_mm=round(P.BAFFLE_BORE_D / 2 - worst["bore"], 2),
        hole_behind_the_cartridge_mm=round(P.BAFFLE_D / 2 + 1.0 - worst["rear_hole"], 2),
        note="Smallest distance from any ray that reaches the sensor to the edge of the opening, over the "
             "whole slit and every wavelength on the sensor.")


def overfill(summary, n=200):
    """How much bigger the beam would be on each opening if none of the openings between
    the slit and the camera lens clipped it."""
    lo, hi = summary["band_on_sensor_nm"]
    o, info = M.build()
    sg = o.surface_group
    radius = {"collimator": P.COLL_F / P.COLL_FNUM / 2, "wall opening": P.GWALL_FRONT_D / 2,
              "filter": P.FILTER_D / 2 - 0.4, "baffle": P.BAFFLE_D / 2, "grating": P.CART_APERTURE_D / 2}
    k = {name: i for i, name in enumerate(info["surfaces"])}
    for name in radius:
        sg.surfaces[k[name]].aperture = None
    worst = {name: 0.0 for name in radius}
    for hx in np.linspace(-1.0, 1.0, 9):
        for w in np.linspace(lo, hi, 11):
            o.trace(Hx=float(hx), Hy=0.0, wavelength=float(w) * 1e-3, num_rays=n, distribution="uniform")
            _, _, ok = M._sensor_frame(o, info)
            for name in radius:
                x, y, _ = _points(sg, k[name])
                worst[name] = max(worst[name], float(np.hypot(x[ok], y[ok]).max()))
    return {name.replace(" ", "_") + "_mm": round(worst[name] - radius[name], 2) for name in radius}


# ---- 4. depth of field -----------------------------------------------------------
def depth_of_field(summary):
    n_slit = summary["f_number_at_slit"]                 # the cone of light the rest of the instrument accepts
    blur_ok = P.SLIT_W / 2                               # blur of half a slit width counts as sharp
    f = P.OBJ_F
    image = 1.0 / (1.0 / f - 1.0 / P.SCENE_DIST)
    shift = blur_ok * n_slit                             # how far the image may move from the slit

    def scene_for(image_dist):
        return float("inf") if image_dist <= f else 1.0 / (1.0 / f - 1.0 / image_dist)

    def blur_at(scene_mm):
        there = f if math.isinf(scene_mm) else 1.0 / (1.0 / f - 1.0 / scene_mm)
        return abs(there - image) / n_slit

    return dict(focused_at_mm=P.SCENE_DIST, blur_allowed_um=round(blur_ok * 1e3, 1),
                image_may_move_um=round(shift * 1e3, 1),
                sharp_from_mm=round(scene_for(image + shift), 1), sharp_to_mm=round(scene_for(image - shift), 1),
                blur_at_500_mm_um=round(blur_at(500.0) * 1e3, 1), blur_at_infinity_um=round(blur_at(float("inf")) * 1e3, 1))


# ---- 5. focus travel ---------------------------------------------------------------
def focus_travel():
    # The collimator sits (back focus) behind the foil. Its nominal place assumes COLL_BFL and
    # SLIT_FOIL_DEPTH, so it has to move by (back focus - COLL_BFL) + (foil depth - SLIT_FOIL_DEPTH).
    # inward the thread runs out, and the lens's shoulder meets the rear of the block: the same place
    # for a lens with COLL_THREAD_LEN of thread. Outward the front of the lens meets the grating wall
    inward, outward = -min(P.COLL_TRAVEL_IN, P.COLL_SHOULDER_GAP), P.GWALL_GAP
    lo, hi = inward + TRAVEL_MARGIN, outward - TRAVEL_MARGIN
    d0, d1 = FOIL_DEPTH_RANGE
    bfl_min = P.COLL_BFL + lo - (d0 - P.SLIT_FOIL_DEPTH)
    bfl_max = P.COLL_BFL + hi - (d1 - P.SLIT_FOIL_DEPTH)
    image_1m = 1.0 / (1.0 / P.OBJ_F - 1.0 / P.SCENE_DIST) - P.OBJ_F    # the objective stands this far out for 1 m
    return dict(
        collimator=dict(
            travel_limits_mm=[inward, outward],
            stopped_by=["end of the thread in the block, and the lens's shoulder on the rear of the block",
                        "front of the lens meets the grating wall"],
            inward_limit_assumes_a_thread_on_the_lens_of_mm=P.COLL_THREAD_LEN,
            if_that_thread_is_shorter="each 0.1 mm less takes 0.1 mm off the inward travel and adds 0.1 mm to the "
                                      "smallest back focus that works",
            thread_still_engaged_at_outer_limit_mm=round(P.X_BLOCK_REAR - (P.COLL_BFL + outward), 2),
            travel_used_with_margin_mm=[round(lo, 2), round(hi, 2)],
            foil_depth_range_mm=[d0, d1],
            back_focus_range_mm=[round(bfl_min, 2), round(bfl_max, 2)],
            # a caliper reading is good to about half a millimetre, and is quoted to the half millimetre
            print_as_is_for_a_reading_of_mm=[math.ceil(2 * (bfl_min + BACK_FOCUS_READING_ERROR)) / 2,
                                             math.floor(2 * (bfl_max - BACK_FOCUS_READING_ERROR)) / 2]),
        objective=dict(
            inward_travel_at_infinity_focus_mm=P.OBJ_SHOULDER_GAP,
            inward_travel_at_1_m_focus_mm=round(P.OBJ_SHOULDER_GAP + image_1m, 3),
            inward_travel_left_with_the_deepest_foil_mm=round(P.OBJ_SHOULDER_GAP - (d1 - P.SLIT_FOIL_DEPTH), 2),
            front_stands_out_of_the_partition_at_infinity_mm=round(P.X_PARTITION - P.X_OBJ_FRONT, 2),
            front_stands_out_of_the_partition_at_1_m_mm=round(P.X_PARTITION - P.X_OBJ_FRONT + image_1m, 2)))


def main():
    f = RESULTS / f"summary_{P.GRATING_LPMM}.json"
    if not f.exists():
        sys.exit(f"{f} is missing: run optics/model.py first")
    summary = json.loads(f.read_text())
    out = dict(grating_lpmm=P.GRATING_LPMM,
               second_order_light=second_order(summary),
               clearance_at_openings_not_in_the_model_mm=openings(summary),
               full_beam_larger_than_opening_by_mm=overfill(summary),
               depth_of_field=depth_of_field(summary),
               focus_travel=focus_travel())
    (RESULTS / f"margins_{P.GRATING_LPMM}.json").write_text(json.dumps(out, indent=2))

    s = out["second_order_light"]
    print(f"second-order light is counted from {s['counted_from_nm']:.0f} nm; the red edge of the sensor is at "
          f"{s['red_edge_of_sensor_nm']} nm: margin {s['margin_nm']} nm = {s['margin_mm']} mm")
    for nm, r in s["strength"].items():
        print(f"   at {nm} nm: from {r['comes_from_nm']} nm, where the filter passes "
              f"{r['filter_passes_percent_there']}%: about {r['second_order_as_percent_of_signal']}% of the signal")
    print(f"an individual filter (edge within {s['filter_edge_tolerance_nm']:.0f} nm of 495 nm) moves that limit to "
          f"between {s['limit_for_an_individual_filter_nm'][0]:.0f} and {s['limit_for_an_individual_filter_nm'][1]:.0f} nm:")
    for label, r in s["for_filters_at_the_ends_of_the_tolerance"].items():
        at_edge = r["second_order_at_red_edge_of_sensor_percent"]
        print(f"   {label}: limit at {r['same_limit_falls_at_nm']} nm (margin {r['margin_to_red_edge_of_sensor_nm']} nm), "
              f"1% reached at {r['second_order_reaches_1_percent_at_nm']} nm, "
              + ("" if at_edge is None else f"{at_edge}% at the red edge of the sensor, ")
              + f"{r['second_order_at_the_nominal_limit_percent']}% at {s['counted_from_nm']:.0f} nm")
    print("clearance at the openings left out of the model (mm):",
          {k: v for k, v in out["clearance_at_openings_not_in_the_model_mm"].items() if k != "note"})
    print("full beam larger than each opening by (mm):", out["full_beam_larger_than_opening_by_mm"])
    d = out["depth_of_field"]
    print(f"focused at {d['focused_at_mm']:.0f} mm: sharp from {d['sharp_from_mm']} to {d['sharp_to_mm']} mm "
          f"(blur {d['blur_at_500_mm_um']} um at 0.5 m, {d['blur_at_infinity_um']} um at infinity, "
          f"{d['blur_allowed_um']} um allowed)")
    c, ob = out["focus_travel"]["collimator"], out["focus_travel"]["objective"]
    print(f"collimator travel {c['travel_limits_mm']} mm, used {c['travel_used_with_margin_mm']}: back focus "
          f"{c['back_focus_range_mm']} mm for a foil {c['foil_depth_range_mm']} mm deep; "
          f"print as is for a reading of {c['print_as_is_for_a_reading_of_mm']} mm")
    print("objective:", ob)


if __name__ == "__main__":
    main()
