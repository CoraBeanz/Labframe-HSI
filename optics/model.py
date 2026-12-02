"""Ray-trace model of the Labframe-HSI spectrograph, built with Optiland.

Run it from the repo root:

    python optics/model.py              # 500 lines/mm film (default)
    HSI_GRATING=300 python optics/model.py

It writes optics/results/summary_<pitch>.json, three figures, and the light
path as polylines (rays_<pitch>.json) for the CAD pictures.

What the model is, and is not
-----------------------------
The three lenses are commercial M12 lenses with no published prescriptions,
so each one is a perfect thin lens with the right focal length and with its
pupil in the right place. That answers the questions this design depends on:

  * which wavelengths land where on the sensor,
  * how much the spectral lines curve (smile) and how much the image scale
    changes with wavelength (keystone),
  * how much light gets through for each slit position and wavelength, and
    whether leaving out the field lens costs anything,
  * how big the beam is on every part, which sizes the apertures in the CAD.

It does not predict lens blur. The 50 um slit sets the spectral resolution,
and its image is ten pixels wide, so lens blur of a pixel or two changes little.

Model axes: z runs along the main optical axis, x runs along the slit and
y is the direction the grating spreads the light. z = 0 is the slit.
"""
from __future__ import annotations

import json
import math
import sys
import warnings
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import parameters as P  # noqa: E402

warnings.filterwarnings("ignore")
from optiland.optic import Optic  # noqa: E402
from optiland.physical_apertures import RadialAperture  # noqa: E402

RESULTS = Path(__file__).resolve().parent / "results"
STOP_OVERFILL_R = 7.0     # formal stop radius; real apertures do the clipping


# --------------------------------------------------------------------------
# Building the model
# --------------------------------------------------------------------------
def objective_pupil(f, fnum, exit_pupil_dist, s_img):
    """Where to put a thin-lens objective's aperture so that its exit pupil
    sits `exit_pupil_dist` in front of the image, and how big it is.

    Returns (z relative to the lens, radius, 'front' or 'rear').
    """
    if exit_pupil_dist > s_img:          # exit pupil is virtual: stop sits in front of the lens
        d = 1.0 / (1.0 / f + 1.0 / (exit_pupil_dist - s_img))
        return -d, f / fnum / 2.0, "front"
    # exit pupil lies between lens and image: a real aperture there
    return s_img - exit_pupil_dist, exit_pupil_dist / fnum / 2.0, "rear"


def build(objective="CIL122", lpmm=None, order=1, slit_half=None, coll_aperture_x=None):
    """Return (optic, info). `objective` picks the lens in front of the slit:
    'CIL122' is the design (low chief ray angle); 'CIL161' is the alternative
    that the design avoids, kept here to show why. `coll_aperture_x` moves the
    collimator's 12.5 mm aperture along the parallel beam, to see how much it
    matters that its real position inside the lens is not known.
    """
    lpmm = P.GRATING_LPMM if lpmm is None else lpmm
    if objective == "CIL122":
        f_obj, n_obj, exp = P.OBJ_F, P.OBJ_FNUM, P.OBJ_EXIT_PUPIL_DIST
    else:  # CIL161 as objective, chief ray angle 17 deg at a 3.6 mm image height
        f_obj, n_obj, exp = P.CAM_F, P.CAM_FNUM, 3.6 / math.tan(math.radians(P.CAM_CRA_DEG))
    period = 1000.0 / lpmm
    theta = math.asin(P.CENTER_WAVELENGTH_NM * 1e-3 / period)   # arm angle for first order
    s_img = 1.0 / (1.0 / f_obj - 1.0 / P.SCENE_DIST)
    zp, rp, side = objective_pupil(f_obj, n_obj, exp, s_img)

    z_obj = -s_img
    z_coll = P.COLL_F
    z_front = P.X_GWALL_FRONT + P.GWALL_SKIN / 2
    z_filter = P.X_FILTER_SLOT + P.FILTER_SLOT_W / 2
    z_baffle = P.X_CART_SLOT - P.GWALL_SEPTUM / 2
    z_g = P.X_GRATING
    arm_lens = P.CAM_LENS_STANDOFF + P.CAM_EP_DEPTH     # grating to the camera lens pupil
    arm_sensor = arm_lens + P.CAM_F

    o = Optic()
    surfaces = []

    def add(**kw):
        o.add_surface(index=len(surfaces), **kw)
        surfaces.append(kw.get("comment", ""))

    add(thickness=P.SCENE_DIST + s_img, comment="scene")     # SCENE_DIST is measured from the objective
    if side == "front":
        add(z=z_obj + zp, aperture=RadialAperture(rp), comment="objective pupil")
        add(surface_type="paraxial", f=f_obj, z=z_obj, comment="objective")
    else:
        add(surface_type="paraxial", f=f_obj, z=z_obj, comment="objective")
        add(z=z_obj + zp, aperture=RadialAperture(rp), comment="objective pupil")
    add(z=0.0, comment="slit")
    if coll_aperture_x is None:
        add(surface_type="paraxial", f=P.COLL_F, z=z_coll,
            aperture=RadialAperture(P.COLL_F / P.COLL_FNUM / 2), comment="collimator")
    else:
        add(surface_type="paraxial", f=P.COLL_F, z=z_coll, comment="collimator")
        add(z=coll_aperture_x, aperture=RadialAperture(P.COLL_F / P.COLL_FNUM / 2), comment="collimator aperture")
    add(z=z_front, aperture=RadialAperture(P.GWALL_FRONT_D / 2), comment="wall opening")
    add(z=z_filter, aperture=RadialAperture(P.FILTER_D / 2 - 0.4), comment="filter")
    add(z=z_baffle, aperture=RadialAperture(P.BAFFLE_D / 2), comment="baffle")
    add(z=z_g - 0.01, is_stop=True, aperture=RadialAperture(STOP_OVERFILL_R), comment="formal stop")
    add(surface_type="grating", grating_order=order, grating_period=period, z=z_g,
        aperture=RadialAperture(P.CART_APERTURE_D / 2), comment="grating")
    add(surface_type="paraxial", f=P.CAM_F, rx=-theta,
        y=arm_lens * math.sin(theta), z=z_g + arm_lens * math.cos(theta),
        aperture=RadialAperture(P.CAM_F / P.CAM_FNUM / 2), comment="camera lens")
    add(rx=-theta, y=arm_sensor * math.sin(theta), z=z_g + arm_sensor * math.cos(theta),
        comment="sensor")

    o.set_aperture("float_by_stop_size", 2 * STOP_OVERFILL_R)
    o.set_field_type("object_height")
    slit_half = P.SENSOR_H / 2 * P.COLL_F / P.CAM_F if slit_half is None else slit_half
    scene_half = slit_half * P.SCENE_DIST / s_img
    o.add_field(y=0.0, x=0.0)
    o.add_field(y=0.0, x=scene_half)
    o.add_wavelength(P.CENTER_WAVELENGTH_NM * 1e-3, is_primary=True)

    info = dict(theta=theta, s_img=s_img, slit_half=slit_half, scene_half=scene_half,
                period=period, surfaces=surfaces, arm_lens=arm_lens, arm_sensor=arm_sensor,
                f_obj=f_obj, lpmm=lpmm, objective=objective)
    return o, info


# --------------------------------------------------------------------------
# Tracing helpers
# --------------------------------------------------------------------------
def _sensor_frame(o, info):
    sg = o.surface_group
    cs = sg.surfaces[-1].geometry.cs
    th = info["theta"]
    x = np.asarray(sg.x[-1], dtype=float).ravel()
    y = np.asarray(sg.y[-1], dtype=float).ravel()
    z = np.asarray(sg.z[-1], dtype=float).ravel()
    inten = np.asarray(sg.intensity[-1], dtype=float).ravel()
    v = (y - float(cs.y)) * math.cos(th) - (z - float(cs.z)) * math.sin(th)
    ok = np.isfinite(x) & np.isfinite(v) & (inten > 0)
    return x, v, ok


def chief(o, info, hx, wl_um, hy=0.0):
    """Sensor position (along slit, along dispersion) of the ray through the
    centre of the camera-lens pupil, found as the centroid of the rays that
    survive every aperture."""
    x, v, ok = bundle(o, info, hx, wl_um, hy=hy, n=24)
    if not ok.any():
        return float("nan"), float("nan")
    return float(x[ok].mean()), float(v[ok].mean())


def bundle(o, info, hx, wl_um, hy=0.0, n=40):
    """Trace an n x n grid of rays that over-fills the formal stop."""
    o.trace(Hx=hx, Hy=hy, wavelength=wl_um, num_rays=n, distribution="uniform")
    return _sensor_frame(o, info)


def throughput(o, info, hx, wl_um, n=64):
    """Fraction of the over-filled bundle that reaches the sensor."""
    x, v, ok = bundle(o, info, hx, wl_um, n=n)
    return float(ok.sum()) / float(ok.size)


def footprints(o, info, hx_list, wl_list, n=40):
    """Largest radius reached on each surface by rays that make it to the sensor."""
    sg = o.surface_group
    worst = {}
    for hx in hx_list:
        for wl in wl_list:
            o.trace(Hx=hx, Hy=0.0, wavelength=wl, num_rays=n, distribution="uniform")
            _, _, ok = _sensor_frame(o, info)
            for k, name in enumerate(info["surfaces"]):
                s = sg.surfaces[k]
                cs = s.geometry.cs
                dx = np.asarray(sg.x[k], dtype=float).ravel() - float(cs.x)
                dy = np.asarray(sg.y[k], dtype=float).ravel() - float(cs.y)
                dz = np.asarray(sg.z[k], dtype=float).ravel() - float(cs.z)
                r = np.sqrt(dx**2 + dy**2 + dz**2)[ok]
                if r.size:
                    worst[name] = max(worst.get(name, 0.0), float(r.max()))
    return worst


# --------------------------------------------------------------------------
# Analyses
# --------------------------------------------------------------------------
def spectral_map(o, info, wls_nm):
    return np.array([chief(o, info, 0.0, w * 1e-3)[1] for w in wls_nm])


def analyse(lpmm=None):
    lpmm = P.GRATING_LPMM if lpmm is None else lpmm
    o, info = build(lpmm=lpmm)
    th = info["theta"]
    half_w = P.SENSOR_W / 2

    # --- wavelength to position -------------------------------------------
    wls = np.arange(300.0, 1150.0, 5.0)
    wls = wls[wls * 1e-3 / info["period"] < math.sin(th + math.radians(30))]
    v = spectral_map(o, info, wls)
    good = np.isfinite(v)
    wls, v = wls[good], v[good]
    on = np.abs(v) <= half_w
    lam_lo = float(np.interp(-half_w, v, wls))
    lam_hi = float(np.interp(half_w, v, wls))
    disp_um_per_nm = float(np.gradient(v, wls)[np.argmin(np.abs(v))] * 1e3)
    nm_per_px = P.PIXEL * 1e3 / disp_um_per_nm
    # the part of that band that can be used: above the filter's half-power point and below
    # where second-order light starts to overlap. The filter's edge is soft, so that light
    # comes from FILTER_LEAK_NM upward, not only from the half-power point
    use_lo = max(lam_lo, float(P.FILTER_CUT_ON_NM))
    use_hi = min(lam_hi, 2.0 * P.FILTER_LEAK_NM)
    coeff = np.polyfit(v[on] / P.PIXEL, wls[on], 3)       # nm as a cubic in pixels from centre
    fit_err = float(np.max(np.abs(np.polyval(coeff, v[on] / P.PIXEL) - wls[on])))

    # --- slit image width and spectral resolution --------------------------
    # the two edges of the slit, as normalised field heights across the slit
    hy_edge = 0.5 * P.SLIT_W / info["slit_half"]
    res = {}
    for w in (use_lo + 15, P.CENTER_WAVELENGTH_NM, use_hi - 15):
        va = chief(o, info, 0.0, w * 1e-3, hy=+hy_edge)[1]
        vb = chief(o, info, 0.0, w * 1e-3, hy=-hy_edge)[1]
        width = abs(va - vb)
        local = float(np.interp(w, wls, np.gradient(v, wls)))      # mm per nm
        res[round(float(w))] = dict(slit_image_um=width * 1e3, slit_image_px=width / P.PIXEL,
                                    fwhm_nm=width / abs(local))

    # --- smile and keystone ------------------------------------------------
    probe = [w for w in (use_lo + 10, 600.0, P.CENTER_WAVELENGTH_NM, 850.0, use_hi - 10)
             if use_lo < w < use_hi]
    smile, keystone = {}, {}
    for w in probe:
        x0, v0 = chief(o, info, 0.0, w * 1e-3)
        x1, v1 = chief(o, info, 1.0, w * 1e-3)
        smile[round(float(w))] = (v1 - v0) / P.PIXEL
        keystone[round(float(w))] = x1 / P.PIXEL
    ks = np.array(list(keystone.values()))
    # the same two at the very ends of the usable range (the probes above stop 10 nm short of them)
    smile_ends, ks_all = {}, list(ks)
    for w in (use_lo, use_hi):
        x0, v0 = chief(o, info, 0.0, w * 1e-3)
        x1, v1 = chief(o, info, 1.0, w * 1e-3)
        smile_ends[round(float(w), 1)] = (v1 - v0) / P.PIXEL
        ks_all.append(x1 / P.PIXEL)

    # --- throughput: with and without the low-CRA objective ----------------
    hxs = np.linspace(0.0, 1.0, 6)
    tp = {}
    for name in ("CIL122", "CIL161"):
        oo, ii = build(objective=name, lpmm=lpmm)
        ref = throughput(oo, ii, 0.0, P.CENTER_WAVELENGTH_NM * 1e-3)
        grid = {}
        for w in (use_lo + 10, P.CENTER_WAVELENGTH_NM, use_hi - 10):
            grid[round(float(w))] = [throughput(oo, ii, float(h), w * 1e-3) / ref for h in hxs]
        tp[name] = dict(relative=grid)

    # --- beam size on every part -------------------------------------------
    fp = footprints(o, info, [0.0, 1.0, -1.0], [w * 1e-3 for w in (use_lo + 5, P.CENTER_WAVELENGTH_NM, use_hi - 5)])

    # --- other orders --------------------------------------------------------
    orders = {}
    for m in (0, 1, 2):
        row = {}
        for w in (lam_lo, P.CENTER_WAVELENGTH_NM, lam_hi):
            s = m * w * 1e-3 / info["period"]
            row[round(float(w))] = None if abs(s) >= 1 else math.degrees(math.asin(s)) - math.degrees(th)
        orders[m] = row
    second_order_from_nm = 2 * P.FILTER_LEAK_NM

    # --- scene side ----------------------------------------------------------
    fov_deg = 2 * math.degrees(math.atan(info["slit_half"] / P.OBJ_F))
    ifov_across = P.SLIT_W / P.OBJ_F
    ifov_along = P.PIXEL * (P.COLL_F / P.CAM_F) / P.OBJ_F
    mirror_step = P.MOTOR_STEP_DEG / P.MICROSTEPS
    scene = dict(
        fov_along_slit_deg=fov_deg,
        line_length_at_1m_mm=2 * 1000 * math.tan(math.radians(fov_deg / 2)),
        line_thickness_at_1m_mm=ifov_across * 1000,
        ifov_across_mrad=ifov_across * 1e3,
        ifov_along_per_px_mrad=ifov_along * 1e3,
        slit_length_used_mm=2 * info["slit_half"],
        view_step_per_microstep_deg=2 * mirror_step,
        microsteps_per_line=P.SCAN_LINE_STEP,
        view_step_per_line_deg=2 * mirror_step * P.SCAN_LINE_STEP,
        view_step_per_line_mrad=math.radians(2 * mirror_step * P.SCAN_LINE_STEP) * 1e3,
        lines_for_full_scan=P.SCAN_LINES,
    )

    # --- sensitivities (how far the spectrum moves if a part is off) --------
    um_per_nm = disp_um_per_nm
    sens = dict(
        arm_angle_0p5deg_nm=P.CAM_F * math.tan(math.radians(0.5)) * 1e3 / um_per_nm,
        # sliding the whole camera sideways does nothing (the beam is collimated);
        # what matters is the sensor sitting off the camera lens axis
        sensor_off_lens_axis_0p2mm_nm=0.2e3 / um_per_nm,
        # a beam that meets the grating at a small angle leaves it turned by that angle / cos(theta)
        collimator_sideways_0p1mm_nm=(0.1 / P.COLL_F) / math.cos(th) * P.CAM_F * 1e3 / um_per_nm,
        # turning the grating in its own plane moves every wavelength along the slit in
        # proportion to wavelength: the band tilts, and its middle moves as well
        grating_clocking_1deg_px_across_spectrum=math.tan(math.radians(1.0)) * P.CAM_F
        * (lam_hi - lam_lo) * 1e-3 / info["period"] / math.cos(math.atan(half_w / P.CAM_F)) / P.PIXEL,
        grating_clocking_1deg_px_shift_of_band=math.tan(math.radians(1.0)) * P.CAM_F * math.sin(th) / P.PIXEL,
        slit_clocking_1deg_px_along_slit=math.tan(math.radians(1.0)) * P.SENSOR_PX_SLIT / math.cos(th),
        objective_focus_tolerance_um=0.5 * P.SLIT_W * (P.COLL_F / (P.CAM_F / P.CAM_FNUM)) * 1e3,
        camera_focus_tolerance_um=0.010 * P.CAM_FNUM * 1e3,
    )

    out = dict(
        grating_lpmm=lpmm,
        arm_angle_deg=math.degrees(th),
        center_wavelength_nm=P.CENTER_WAVELENGTH_NM,
        band_on_sensor_nm=[lam_lo, lam_hi],
        usable_band_nm=[use_lo, use_hi],
        dispersion_um_per_nm=disp_um_per_nm,
        nm_per_pixel=nm_per_px,
        pixel_to_nm_cubic=[float(c) for c in coeff],
        pixel_to_nm_fit_error_nm=fit_err,
        resolution=res,
        smile_px_at_slit_end=smile,
        keystone_px_at_slit_end=keystone,
        keystone_spread_px=float(ks.max() - ks.min()),
        smile_px_at_the_ends_of_the_usable_range=smile_ends,
        keystone_spread_px_over_the_whole_usable_range=float(max(ks_all) - min(ks_all)),
        throughput=tp,
        beam_radius_on_parts_mm=fp,
        other_orders_deg_from_camera_axis=orders,
        camera_half_field_deg=math.degrees(math.atan(half_w / P.CAM_F)),
        second_order_clean_below_nm=second_order_from_nm,
        second_order_at_half_strength_nm=2 * P.FILTER_CUT_ON_NM,
        scene=scene,
        sensitivities=sens,
        magnification_slit_to_sensor=P.CAM_F / P.COLL_F,
        f_number_at_slit=P.COLL_F / (P.CAM_F / P.CAM_FNUM),
        f_number_at_sensor=P.CAM_FNUM,
    )
    return out, (wls, v, info)


# --------------------------------------------------------------------------
# Figures
# --------------------------------------------------------------------------
def wavelength_to_rgb(nm):
    """Rough display colour for a wavelength; near infrared is drawn dark red."""
    if nm < 440: r, g, b = (440 - nm) / 60, 0, 1
    elif nm < 490: r, g, b = 0, (nm - 440) / 50, 1
    elif nm < 510: r, g, b = 0, 1, (510 - nm) / 20
    elif nm < 580: r, g, b = (nm - 510) / 70, 1, 0
    elif nm < 645: r, g, b = 1, (645 - nm) / 65, 0
    else: r, g, b = 1, 0, 0
    k = 1.0 if nm < 700 else max(0.35, 1 - (nm - 700) / 450)
    return (max(0, min(1, r)) * k, max(0, min(1, g)) * k, max(0, min(1, b)) * k)


def figures(out, extra, tag):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    wls, v, info = extra
    lam_lo, lam_hi = out["band_on_sensor_nm"]
    use_lo, use_hi = out["usable_band_nm"]

    # 1. layout: top view, rays for three wavelengths ------------------------
    o, info = build(lpmm=out["grating_lpmm"])
    fig, ax = plt.subplots(figsize=(11, 4.6), dpi=150)
    sg = o.surface_group
    for w in (use_lo + 10, out["center_wavelength_nm"], use_hi - 10):
        o.trace(Hx=0.0, Hy=0.0, wavelength=w * 1e-3, num_rays=9, distribution="line_y")
        _, _, ok = _sensor_frame(o, info)
        zz = np.array([np.asarray(sg.z[k], dtype=float).ravel() for k in range(1, len(info["surfaces"]))])
        yy = np.array([np.asarray(sg.y[k], dtype=float).ravel() for k in range(1, len(info["surfaces"]))])
        for j in np.where(ok)[0]:
            ax.plot(zz[:, j], -yy[:, j], color=wavelength_to_rgb(w), lw=0.7, alpha=0.9)
    th = info["theta"]
    def bar(z, y, half, ang=0.0, **kw):
        dz, dy = -half * math.sin(ang), half * math.cos(ang)
        ax.plot([z - dz, z + dz], [-(y - dy), -(y + dy)], **kw)
    z_obj = -info["s_img"]
    bar(z_obj, 0, 4.2, color="k", lw=2)
    bar(0, 0, 6, color="k", lw=1.2)
    bar(P.COLL_F, 0, 6.25, color="k", lw=2)
    bar(P.X_FILTER_SLOT + P.FILTER_SLOT_W / 2, 0, 6.25, color="#c58a00", lw=4)
    bar(P.X_GRATING, 0, 6.5, color="#1565c0", lw=2.5)
    zl, yl = P.X_GRATING + info["arm_lens"] * math.cos(th), info["arm_lens"] * math.sin(th)
    zs, ys = P.X_GRATING + info["arm_sensor"] * math.cos(th), info["arm_sensor"] * math.sin(th)
    bar(zl, yl, 3.9, th, color="k", lw=2)
    bar(zs, ys, P.SENSOR_W / 2, th, color="#2e7d32", lw=3)
    for z, y, t, dy in ((z_obj, 0, f"objective\n{P.OBJ_F:g} mm", 9), (0, 0, "slit\n50 µm", 9),
                        (P.COLL_F, 0, f"collimator\n{P.COLL_F:g} mm", 9),
                        (P.X_FILTER_SLOT, 0, "long-pass\nfilter", -11),
                        (P.X_GRATING + 2, 0, f"grating\n{out['grating_lpmm']} lines/mm", 9),
                        (zl - 6, yl, f"camera lens\n{P.CAM_F:g} mm", -7), (zs + 1, ys, "sensor", -6)):
        ax.text(z, -y + dy, t, ha="center", va="center", fontsize=8)
    ax.annotate("zero order\n(misses the sensor)", xy=(P.X_GRATING + 26, 0), xytext=(P.X_GRATING + 26, 7.5),
                ha="center", fontsize=8, arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.plot([P.X_GRATING, P.X_GRATING + 30], [0, 0], color="0.6", lw=0.8, ls="--")
    ax.set_aspect("equal"); ax.set_xlim(z_obj - 12, P.X_GRATING + 36); ax.set_ylim(-22, 13)
    ax.set_xlabel("distance from the slit along the main axis (mm)"); ax.set_ylabel("sideways (mm)")
    ax.set_title(f"Top view of the light path, {out['grating_lpmm']} lines/mm: "
                 f"{lam_lo:.0f} to {lam_hi:.0f} nm lands on the sensor", fontsize=10)
    fig.tight_layout(); fig.savefig(RESULTS / f"layout_{tag}.png"); plt.close(fig)

    # 2. wavelength map and smile ------------------------------------------
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.8), dpi=150)
    px = v / P.PIXEL + P.SENSOR_PX_DISP / 2
    on = (px >= 0) & (px <= P.SENSOR_PX_DISP)
    axs[0].plot(px[on], wls[on], color="k")
    axs[0].axhline(P.FILTER_CUT_ON_NM, color="#c58a00", ls=":", lw=1)
    axs[0].text(20, P.FILTER_CUT_ON_NM + 8, "filter cut-on", color="#c58a00", fontsize=8)
    if lam_hi > out["second_order_clean_below_nm"]:
        axs[0].axhline(out["second_order_clean_below_nm"], color="#b71c1c", ls=":", lw=1)
        axs[0].text(20, out["second_order_clean_below_nm"] + 8, "second-order light above here",
                    color="#b71c1c", fontsize=8)
    axs[0].set_xlabel("pixel column"); axs[0].set_ylabel("wavelength (nm)")
    axs[0].set_title(f"{out['nm_per_pixel']:.2f} nm per pixel at the centre", fontsize=10)
    axs[0].grid(alpha=0.3)
    hx = np.linspace(-1, 1, 21)
    for w in out["smile_px_at_slit_end"]:
        o, info = build(lpmm=out["grating_lpmm"])
        v0 = chief(o, info, 0.0, w * 1e-3)[1]
        s = [(chief(o, info, float(h), w * 1e-3)[1] - v0) / P.PIXEL for h in hx]
        rows = hx * P.SENSOR_PX_SLIT / 2 + P.SENSOR_PX_SLIT / 2
        axs[1].plot(s, rows, color=wavelength_to_rgb(w), label=f"{w} nm")
    axs[1].set_xlabel("shift of the spectral line (pixels)"); axs[1].set_ylabel("pixel row (along the slit)")
    axs[1].set_title("Smile: how much a spectral line curves", fontsize=10)
    axs[1].legend(fontsize=8); axs[1].grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(RESULTS / f"spectrum_map_{tag}.png"); plt.close(fig)

    # 3. throughput along the slit ------------------------------------------
    from matplotlib.lines import Line2D
    fig, ax = plt.subplots(figsize=(6.4, 3.8), dpi=150)
    hxs = np.linspace(0.0, 1.0, 6) * out["scene"]["slit_length_used_mm"] / 2
    colours = ("#1565c0", "#2e7d32", "#b71c1c")
    for name, style in (("CIL122", "-"), ("CIL161", "--")):
        for w, col in zip(out["throughput"][name]["relative"], colours):
            ax.plot(hxs, out["throughput"][name]["relative"][w], style, color=col)
    handles = [Line2D([], [], color="k", ls="-", label="12 mm objective (the design, 6° chief ray)"),
               Line2D([], [], color="k", ls="--", label="16 mm objective (17° chief ray)")]
    handles += [Line2D([], [], color=c, ls="-", label=f"{w} nm")
                for w, c in zip(out["throughput"]["CIL122"]["relative"], colours)]
    ax.set_ylim(0, 1.15); ax.set_xlabel("position along the slit from its centre (mm)")
    ax.set_ylabel("light reaching the sensor\n(centre of slit, centre wavelength = 1)")
    ax.set_title("No field lens: light along the slit", fontsize=10)
    ax.grid(alpha=0.3); ax.legend(handles=handles, fontsize=8, loc="lower left")
    fig.tight_layout(); fig.savefig(RESULTS / f"throughput_{tag}.png"); plt.close(fig)


def export_rays(out, tag):
    """Light path as polylines in the CAD's frame (X along the axis from the
    slit, Y toward the front, Z up), for cad/render.py to draw over the model.
    The path is folded at the scan mirror, which the ray trace leaves out."""
    o, info = build(lpmm=out["grating_lpmm"])
    sg = o.surface_group
    use_lo, use_hi = out["usable_band_nm"]
    n_surf = len(info["surfaces"])
    k_first = 1                                   # first surface after the scene
    nrm = np.array([1.0, 1.0, 0.0]) / math.sqrt(2)     # scan mirror normal at rest
    m0 = np.array([P.X_MIRROR, 0.0, 0.0])              # a point on the mirror face
    paths = []
    for w in (use_lo + 10, out["center_wavelength_nm"], use_hi - 10):
        o.trace(Hx=0.0, Hy=0.0, wavelength=w * 1e-3, num_rays=9, distribution="line_y")
        _, _, ok = _sensor_frame(o, info)
        xs = np.array([np.asarray(sg.x[k], dtype=float).ravel() for k in range(k_first, n_surf)])
        ys = np.array([np.asarray(sg.y[k], dtype=float).ravel() for k in range(k_first, n_surf)])
        zs = np.array([np.asarray(sg.z[k], dtype=float).ravel() for k in range(k_first, n_surf)])
        rgb = wavelength_to_rgb(w)
        colour = "#%02x%02x%02x" % tuple(int(255 * c) for c in rgb)
        for j in np.where(ok)[0]:
            pts = np.stack([zs[:, j], -ys[:, j], xs[:, j]], axis=1)      # model (x, y, z) -> CAD (z, -y, x)
            # back from the first surface to the mirror, then out toward the scene
            d = np.array([1.0, 0.0, 0.0])                 # on-axis light from a distant scene
            t = np.dot(m0 - pts[0], nrm) / np.dot(d, nrm)
            hit = pts[0] + t * d
            d_in = d - 2 * np.dot(d, nrm) * nrm           # direction of travel before the mirror
            start = hit - 60.0 * d_in
            full = np.vstack([start, hit, pts])
            paths.append({"wavelength_nm": round(float(w)), "colour": colour,
                          "points": [[round(float(v), 3) for v in q] for q in full]})
    (RESULTS / f"rays_{tag}.json").write_text(json.dumps(paths))


def main():
    RESULTS.mkdir(exist_ok=True)
    out, extra = analyse()
    tag = str(out["grating_lpmm"])
    (RESULTS / f"summary_{tag}.json").write_text(json.dumps(out, indent=2))
    figures(out, extra, tag)
    export_rays(out, tag)
    lo, hi = out["band_on_sensor_nm"]
    print(f"grating            {out['grating_lpmm']} lines/mm, camera arm {out['arm_angle_deg']:.2f} deg")
    print(f"band on sensor     {lo:.0f} to {hi:.0f} nm, {out['nm_per_pixel']:.3f} nm/pixel")
    for w, r in out["resolution"].items():
        print(f"resolution @{w}  slit image {r['slit_image_px']:.1f} px = {r['fwhm_nm']:.2f} nm")
    print("smile (px at slit end)   ", {k: round(x, 1) for k, x in out["smile_px_at_slit_end"].items()})
    print("keystone spread (px)     ", round(out["keystone_spread_px"], 2))
    for name, t in out["throughput"].items():
        print(f"light along the slit with the {name} as objective (centre of slit to its end):")
        for w, row in t["relative"].items():
            print("    ", w, [round(x, 2) for x in row])
    print("beam radius on parts (mm)", {k: round(x, 2) for k, x in out["beam_radius_on_parts_mm"].items()})
    print("scene", {k: round(x, 3) for k, x in out["scene"].items()})
    print("sensitivities", {k: round(x, 2) for k, x in out["sensitivities"].items()})


if __name__ == "__main__":
    main()
