"""Every formula of the optics paper as a small Python function.

    python docs/optics_math/derivations.py

The paper (optical_design_math.tex in this folder) derives the optical design
of the Labframe-HSI camera stage by stage. This file is the same math in
Python. It does three things:

  1. works out every number that the paper quotes, from parameters.py,
  2. checks the closed-form results against the Optiland ray trace
     (optics/results/*.json) and stops if they disagree,
  3. writes numbers.tex, the file the paper reads its numbers from, so a
     number in the PDF is always the number computed here.

Only NumPy is needed. Optiland is not: the ray trace's answers are read from
the result files that optics/model.py and the other scripts have written.

Axes, as in optics/model.py: z runs along the optical axis, x along the slit,
y is the direction in which the grating spreads the light. On the sensor,
X runs along the slit's image and Y along the spectrum, both from the centre.
Lengths are in mm, wavelengths in nm, angles in radians unless a name says
otherwise.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "optics"))
import parameters as P  # noqa: E402
import light_budget as LB  # noqa: E402  (plain Python: the lamp, the losses and the sensor curve)

HERE = Path(__file__).resolve().parent
RESULTS = ROOT / "optics" / "results"

# --------------------------------------------------------------------------
# The inputs, under the names the paper uses
# --------------------------------------------------------------------------
F_OBJ, N_OBJ = P.OBJ_F, P.OBJ_FNUM          # objective
F_COL, N_COL = P.COLL_F, P.COLL_FNUM        # collimator
F_CAM, N_CAM = P.CAM_F, P.CAM_FNUM          # camera lens
D_NM = P.GRATING_PERIOD_UM * 1e3            # groove spacing d, in nm
LAM_C = P.CENTER_WAVELENGTH_NM              # wavelength sent down the camera's axis
THETA = math.asin(LAM_C / D_NM)             # camera arm angle
W_SLIT = P.SLIT_W                           # slit width w
PIX = P.PIXEL                               # pixel pitch a
S_OBJ = P.SCENE_DIST                        # distance the objective is focused at
D_STOP = F_CAM / N_CAM                      # the camera lens's opening: the aperture stop
Z_GRATING = P.X_GRATING                     # slit to grating
ARM_PUPIL = P.CAM_LENS_STANDOFF + P.CAM_EP_DEPTH   # grating to the camera lens's opening
SECOND_ORDER_VS_FIRST = 0.5                 # the same assumption as optics/margins.py


# --------------------------------------------------------------------------
# Section 2. Tools
# --------------------------------------------------------------------------
def image_distance(f, s):
    """Thin lens: 1/s + 1/s' = 1/f. Object s in front, image s' behind."""
    return 1.0 / (1.0 / f - 1.0 / s)


def object_distance(f, s_img):
    """The same equation solved for the object. Infinity if the image is in the focal plane or nearer."""
    return math.inf if s_img <= f else 1.0 / (1.0 / f - 1.0 / s_img)


# --------------------------------------------------------------------------
# Section 3. Scan mirror
# --------------------------------------------------------------------------
def view_step(microsteps=1):
    """Angle the view swings for a number of microsteps: twice the mirror's turn. Degrees."""
    return 2.0 * P.MOTOR_STEP_DEG / P.MICROSTEPS * microsteps


def beam_walk(view_deg, offset=P.MIRROR_FACE_OFFSET):
    """Where the optical axis meets the mirror, measured along the face from its middle.

    The face is `offset` from the shaft, so it slides sideways as it turns:
    walk = offset * (1 - sqrt(2) sin(phi)) / (sqrt(2) cos(phi)),  phi = 45 deg + view/2.
    """
    phi = math.radians(45.0 + view_deg / 2.0)
    return offset * (1.0 - math.sqrt(2.0) * math.sin(phi)) / (math.sqrt(2.0) * math.cos(phi))


def mirror_footprint_half_width(view_deg, beam_d):
    """Half the width a round beam of diameter beam_d covers on the tilted mirror."""
    phi = math.radians(45.0 + view_deg / 2.0)
    return beam_d / 2.0 / math.cos(phi)


def wall_position(azimuth, elevation, dist):
    """Where a line of sight meets a flat wall that faces the middle of the scan."""
    return dist * math.tan(azimuth), dist * math.tan(elevation) / math.cos(azimuth)


# --------------------------------------------------------------------------
# Section 4. Objective and slit
# --------------------------------------------------------------------------
S_IMG = image_distance(F_OBJ, S_OBJ)                # objective to slit
SLIT_USED = P.SENSOR_H * F_COL / F_CAM              # the length of slit the sensor sees
N_SLIT = F_COL / D_STOP                             # cone the spectrograph accepts, along the slit


def depth_of_field(blur=W_SLIT / 2.0):
    """Nearest and farthest scene distance at which the blur on the slit stays below `blur`.

    A cone of f-number N that comes to a point a distance e from the slit
    covers a circle of diameter e/N on it. So e may be blur*N either way.
    """
    e = blur * N_SLIT
    return object_distance(F_OBJ, S_IMG + e), object_distance(F_OBJ, S_IMG - e), e


# --------------------------------------------------------------------------
# Sections 5 to 7. Collimator, grating, camera lens: one ray from slit to sensor
# --------------------------------------------------------------------------
def collimated_direction(x, y, f_col=F_COL):
    """Direction (unit vector) of the parallel beam that a slit point (x, y) becomes."""
    r = math.sqrt(x * x + y * y + f_col * f_col)
    return -x / r, -y / r, f_col / r


def grating(k, lam, d=D_NM, m=1):
    """The grating equation for any ray: grooves along x, so only k_y changes."""
    kx, ky, _ = k
    ky2 = ky + m * lam / d
    return kx, ky2, math.sqrt(1.0 - kx * kx - ky2 * ky2)


def camera(k, theta=THETA, f_cam=F_CAM):
    """An ideal lens whose axis leans by theta toward +y sends a parallel beam to one point."""
    kx, ky, kz = k
    along = ky * math.sin(theta) + kz * math.cos(theta)
    across = ky * math.cos(theta) - kz * math.sin(theta)
    return f_cam * kx / along, f_cam * across / along


def sensor_position(x, y, lam, d=D_NM, m=1, theta=THETA, f_col=F_COL, f_cam=F_CAM):
    """Slit point (x, y) and wavelength -> sensor point (X, Y). The whole spectrograph."""
    return camera(grating(collimated_direction(x, y, f_col), lam, d, m), theta, f_cam)


def diffraction_angle(lam, d=D_NM, m=1, alpha=0.0):
    """Grating equation in the plane: d (sin(beta) - sin(alpha)) = m lambda."""
    return math.asin(m * lam / d + math.sin(alpha))


def wavelength_at(Y, X=0.0, d=D_NM, theta=THETA, f_cam=F_CAM):
    """The inverse: wavelength that lands at sensor point (X, Y), for light from the slit's centre line."""
    return d * (f_cam * math.sin(theta) + Y * math.cos(theta)) / math.sqrt(f_cam ** 2 + X * X + Y * Y)


def slit_point_at(X, Y, f_col=F_COL, f_cam=F_CAM):
    """The inverse: height on the slit that is imaged at sensor point (X, Y)."""
    return -f_col * X / math.sqrt(f_cam ** 2 + Y * Y)


def linear_dispersion(lam, d=D_NM, theta=THETA, f_cam=F_CAM):
    """dY/dlambda in mm per nm at the place where wavelength lam lands."""
    beta = diffraction_angle(lam, d)
    return f_cam / (d * math.cos(beta) * math.cos(beta - theta) ** 2)


def wavelength_series(d=D_NM, theta=THETA, f_cam=F_CAM, pix=PIX):
    """Taylor series of the wavelength against pixels from the centre: lam_c + c1 p + c2 p^2 + c3 p^3."""
    u = pix / f_cam
    return d * math.cos(theta) * u, -0.5 * d * math.sin(theta) * u ** 2, -0.5 * d * math.cos(theta) * u ** 3


# --------------------------------------------------------------------------
# Section 8. Spectral resolution
# --------------------------------------------------------------------------
def slit_image_width(lam, d=D_NM, theta=THETA):
    """Width of the slit's image along the spectrum, mm."""
    beta = diffraction_angle(lam, d)
    return W_SLIT * F_CAM / F_COL / (math.cos(beta) * math.cos(beta - theta) ** 2)


def bandpass(d=D_NM, m=1):
    """Width in nm of the band that reaches one point of the sensor: w d / (m f_col)."""
    return W_SLIT * d / (m * F_COL)


# --------------------------------------------------------------------------
# Section 9. Smile and keystone
# --------------------------------------------------------------------------
def smile_nm(lam, x):
    """How far the wavelength scale has moved at slit height x: lam (1/cos(gamma) - 1)."""
    gamma = math.atan(x / F_COL)
    return lam * (1.0 / math.cos(gamma) - 1.0)


def smile_px(lam, x, **kw):
    """The same in pixels, from the full ray formula."""
    return (sensor_position(x, 0.0, lam, **kw)[1] - sensor_position(0.0, 0.0, lam, **kw)[1]) / PIX


# --------------------------------------------------------------------------
# Section 10. Which rays get through
# --------------------------------------------------------------------------
def exit_pupil_distance(objective="CIL122"):
    """How far in front of the slit the light of the objective seems to come from."""
    if objective == "CIL122":
        return P.OBJ_EXIT_PUPIL_DIST
    return 3.6 / math.tan(math.radians(P.CAM_CRA_DEG))      # the CIL161, as optics/model.py has it


def pupil_image_z(p, f_col=F_COL):
    """Distance from the slit at which the collimator images an exit pupil that lies p in front of the slit."""
    return 2.0 * f_col + f_col ** 2 / p


def pupil_mismatch(x, p):
    """How far off centre the beam of slit point x arrives at the camera lens's opening."""
    return x / F_COL * (pupil_image_z(p) - (Z_GRATING + ARM_PUPIL))


APERTURES = (                                   # (name, distance from the slit, radius): as in optics/model.py
    ("collimator", F_COL, F_COL / N_COL / 2),
    ("wall opening", P.X_GWALL_FRONT + P.GWALL_SKIN / 2, P.GWALL_FRONT_D / 2),
    ("filter", P.X_FILTER_SLOT + P.FILTER_SLOT_W / 2, P.FILTER_D / 2 - 0.4),
    ("baffle", P.X_CART_SLOT - P.GWALL_SEPTUM / 2, P.BAFFLE_D / 2),
    ("grating", Z_GRATING, P.CART_APERTURE_D / 2),
)


def footprints(x, lam, objective="CIL122"):
    """Every opening as the beam of slit point x sees it, drawn in the plane of the grating.

    Between the collimator and the grating all rays of one slit point are
    parallel, so each opening is simply slid along the beam onto the grating
    plane. Returns a list of (name, centre x, centre y, half-width x, half-width y).
    """
    tx = -x / F_COL                                              # slope of the beam before the grating
    out = [(name, tx * (Z_GRATING - z), 0.0, r, r) for name, z, r in APERTURES]
    # the objective's exit pupil, seen from the slit point, fills an f/N cone: a circle on the collimator
    p = exit_pupil_distance(objective)
    n_obj = N_OBJ if objective == "CIL122" else N_CAM
    cx_at_collimator = x + (0.0 - x) * (-F_COL / p)              # chief ray: from the pupil's centre through x
    out.append(("objective", cx_at_collimator + tx * (Z_GRATING - F_COL), 0.0, F_COL / n_obj / 2, F_COL / n_obj / 2))
    # the camera lens's opening, traced back along the diffracted beam to the grating plane
    k = grating(collimated_direction(x, 0.0), lam)
    c = (0.0, math.sin(THETA), math.cos(THETA))                  # the arm's direction
    t = ARM_PUPIL * c[2] / k[2]                                  # path length back from the opening's centre to the grating plane
    cx = 0.0 - t * k[0]
    cy = ARM_PUPIL * c[1] - t * k[1]
    psi = diffraction_angle(lam) - THETA
    r = D_STOP / 2
    out.append(("camera lens", cx, cy, r, r * math.cos(psi) / math.cos(psi + THETA)))
    return out


def throughput(x, lam, objective="CIL122", n=400, r_grid=7.0):
    """Share of a square grid of rays (over a circle of radius r_grid on the grating) that reaches the sensor.

    The same quantity as throughput() in optics/model.py, without a ray tracer:
    a ray is kept if it lies inside every opening.
    """
    g = (np.arange(n) + 0.5) / n * 2 * r_grid - r_grid
    px, py = np.meshgrid(g, g)
    inside = px ** 2 + py ** 2 <= r_grid ** 2
    ok = inside.copy()
    tx = -x / F_COL
    for _, z, r in APERTURES:
        ok &= (px + tx * (z - Z_GRATING)) ** 2 + py ** 2 <= r ** 2
    # back through the collimator to the objective's exit pupil
    p = exit_pupil_distance(objective)
    n_obj = N_OBJ if objective == "CIL122" else N_CAM
    xc = px + tx * (F_COL - Z_GRATING)
    xe = x + (xc - x) * (-p) / F_COL
    ye = py * (-p) / F_COL
    ok &= xe ** 2 + ye ** 2 <= (p / n_obj / 2) ** 2
    # forward through the grating to the camera lens's opening
    kx, ky, kz = grating(collimated_direction(x, 0.0), lam)
    s, c = math.sin(THETA), math.cos(THETA)
    t = (ARM_PUPIL - py * s) / (ky * s + kz * c)
    hx, hy, hz = px + t * kx, py + t * ky - ARM_PUPIL * s, t * kz - ARM_PUPIL * c
    ok &= hx ** 2 + hy ** 2 + hz ** 2 <= (D_STOP / 2) ** 2
    return float(ok.sum()) / float(inside.sum())


# --------------------------------------------------------------------------
# Section 11. How much light
# --------------------------------------------------------------------------
H_PLANCK, C_LIGHT = LB.H, LB.C


def light_chain(lam_nm):
    """Lamp to electrons at one wavelength, every step of the way. Returns a dict."""
    irradiance = LB.LAMP_W * LB.LAMP_RADIANT * LB.LAMP_BEAM_GAIN / (4 * math.pi * LB.LAMP_DIST_M ** 2)   # W/m^2
    share = LB.blackbody_fraction_per_nm(lam_nm, LB.LAMP_TEMP_K)             # of the lamp's light, per nm
    e_scene = irradiance * share                                              # W/m^2/nm on the scene
    radiance = LB.SCENE_REFLECTANCE * e_scene / math.pi                       # W/m^2/sr/nm leaving it
    transmission = LB.T_MIRROR * LB.T_LENS ** 3 * LB.T_FILTER * LB.T_GRATING
    e_sensor = radiance * transmission * math.pi / (4 * N_CAM ** 2)           # W/m^2/nm on the sensor
    band = bandpass()                                                         # nm that reach one pixel
    watts = e_sensor * (PIX * 1e-3) ** 2 * band
    photon_j = H_PLANCK * C_LIGHT / (lam_nm * 1e-9)
    photons = watts * LB.EXPOSURE_S / photon_j
    qe = LB.QE.get(int(lam_nm), None)
    return dict(irradiance=irradiance, share=share, e_scene=e_scene, radiance=radiance, transmission=transmission,
                e_sensor=e_sensor, band=band, watts=watts, photon_j=photon_j, photons=photons, qe=qe,
                electrons=None if qe is None else photons * qe)


# --------------------------------------------------------------------------
# Section 12. Second-order light
# --------------------------------------------------------------------------
def filter_transmission(nm, edge_shift_nm=0.0):
    """GG-495, 3 mm thick, with its two surface reflections (the same reading of the data sheet as optics/margins.py)."""
    pts = sorted(P.FILTER_INTERNAL_T.items())
    xs = [q[0] for q in pts]
    ys = [math.log(-math.log(q[1])) for q in pts]
    return P.FILTER_SURFACES_T * math.exp(-math.exp(float(np.interp(nm - edge_shift_nm, xs, ys))))


def sensor_qe(nm):
    """The light budget's sensor curve, carried on in a straight line past its two ends."""
    pts = sorted(LB.QE.items())
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    if nm < xs[0]:
        v = ys[0] + (nm - xs[0]) * (ys[1] - ys[0]) / (xs[1] - xs[0])
    elif nm > xs[-1]:
        v = ys[-1] + (nm - xs[-1]) * (ys[-1] - ys[-2]) / (xs[-1] - xs[-2])
    else:
        v = float(np.interp(nm, xs, ys))
    return max(v, 0.01)


def second_order_share(nm, edge_shift_nm=0.0):
    """Second-order light of nm/2 as a share of the first-order signal of nm in the same pixel."""
    half = nm / 2.0
    lamp = (LB.blackbody_fraction_per_nm(half, LB.LAMP_TEMP_K) * half) / (LB.blackbody_fraction_per_nm(nm, LB.LAMP_TEMP_K) * nm)
    return (lamp * filter_transmission(half, edge_shift_nm) / filter_transmission(nm, edge_shift_nm)
            * sensor_qe(half) / sensor_qe(nm) * SECOND_ORDER_VS_FIRST * 0.5)


# --------------------------------------------------------------------------
# Checks against the ray trace, and the numbers file
# --------------------------------------------------------------------------
CHECKS = []          # (what, closed form, ray trace, allowed difference)


def check(what, mine, theirs, tol):
    CHECKS.append((what, mine, theirs, tol))
    if not abs(mine - theirs) <= tol:
        raise SystemExit(f"CHECK FAILED: {what}: closed form {mine!r}, ray trace {theirs!r}, allowed {tol}")


def load(name):
    f = RESULTS / name
    if not f.exists():
        raise SystemExit(f"{f} is missing: run the scripts in optics/ first")
    return json.loads(f.read_text())


def compare_with_ray_trace():
    """Each closed-form result against what Optiland found. Returns the rows for the paper's table."""
    S = load(f"summary_{P.GRATING_LPMM}.json")
    G = load("scan_geometry.json")
    M = load(f"margins_{P.GRATING_LPMM}.json")
    B = load("light_budget.json")
    half_w, x_end = P.SENSOR_W / 2, SLIT_USED / 2
    psi_max = math.atan(half_w / F_CAM)
    lo, hi = D_NM * math.sin(THETA - psi_max), D_NM * math.sin(THETA + psi_max)

    check("arm angle (deg)", math.degrees(THETA), S["arm_angle_deg"], 1e-9)
    check("blue edge of the sensor (nm)", lo, S["band_on_sensor_nm"][0], 0.01)      # the ray trace interpolates on a 5 nm grid
    check("red edge of the sensor (nm)", hi, S["band_on_sensor_nm"][1], 0.01)
    check("dispersion at the centre (um/nm)", linear_dispersion(LAM_C) * 1e3, S["dispersion_um_per_nm"], 1e-3)
    check("nm per pixel at the centre", PIX / linear_dispersion(LAM_C), S["nm_per_pixel"], 1e-5)
    c1, c2, c3 = wavelength_series()
    fit = S["pixel_to_nm_cubic"]
    check("wavelength scale, linear term (nm/px)", c1, fit[2], 2e-5)
    check("wavelength scale, quadratic term (nm/px^2)", c2, fit[1], 3e-7)
    check("wavelength scale, cubic term (nm/px^3)", c3, fit[0], 2e-10)
    for key, r in S["resolution"].items():
        lam = {0: S["usable_band_nm"][0] + 15, 1: LAM_C, 2: S["usable_band_nm"][1] - 15}[list(S["resolution"]).index(key)]
        check(f"slit image width at {key} nm (um)", slit_image_width(lam) * 1e3, r["slit_image_um"], 1e-4)
        check(f"band on one pixel at {key} nm (nm)", bandpass(), r["fwhm_nm"], 1e-3)
    probes = [S["usable_band_nm"][0] + 10, 600.0, LAM_C, 850.0, S["usable_band_nm"][1] - 10]
    for lam, (key, v) in zip(probes, S["smile_px_at_slit_end"].items()):
        check(f"smile at {key} nm (px)", smile_px(lam, -x_end), v, 1e-6)
    for lam, (key, v) in zip(probes, S["keystone_px_at_slit_end"].items()):
        check(f"slit end at {key} nm (px)", sensor_position(-x_end, 0.0, lam)[0] / PIX, v, 1e-6)
    for lam, (key, v) in zip(S["usable_band_nm"], S["smile_px_at_the_ends_of_the_usable_range"].items()):
        check(f"smile at {key} nm (px)", smile_px(lam, -x_end), v, 1e-6)
    check("zero order from the camera axis (deg)", -math.degrees(THETA), S["other_orders_deg_from_camera_axis"]["0"][str(round(LAM_C))], 1e-9)
    check("camera half field (deg)", math.degrees(psi_max), S["camera_half_field_deg"], 1e-9)
    check("f-number at the slit", N_SLIT, S["f_number_at_slit"], 1e-12)
    check("slit length in use (mm)", SLIT_USED, S["scene"]["slit_length_used_mm"], 1e-12)
    # the ray trace's own scene is the exact one for a focus at 1 m: its edge ray starts this far off the axis
    check("half length of the line at 1 m (mm)", x_end * S_OBJ / S_IMG, S["beam_radius_on_parts_mm"]["scene"], 1e-6)
    # light along the slit, for both candidate objectives (a 64 x 64 grid in the ray trace: about 1% of noise)
    for name in ("CIL122", "CIL161"):
        ref = throughput(0.0, LAM_C, name)
        for lam, (key, row) in zip((S["usable_band_nm"][0] + 10, LAM_C, S["usable_band_nm"][1] - 10),
                                   S["throughput"][name]["relative"].items()):
            for frac, theirs in zip(np.linspace(0.0, 1.0, 6), row):
                check(f"light at {frac:.1f} of the slit, {key} nm, {name}", throughput(frac * x_end, lam, name) / ref, theirs, 0.012)
    # the map back from a pixel to a wavelength and a place on the slit undoes the map forward
    for x in (-x_end, 0.0, 0.6 * x_end):
        for lam in (lo + 5, LAM_C, hi - 5):
            X, Y = sensor_position(x, 0.0, lam)
            check(f"pixel back to wavelength ({lam:.0f} nm, x = {x:+.2f} mm)", wavelength_at(Y, X), lam, 1e-9)
            check(f"pixel back to slit height ({lam:.0f} nm, x = {x:+.2f} mm)", slit_point_at(X, Y), x, 1e-12)
    # the camera lens's opening, slid back along the beam onto the grating: its outline holds exactly the rays that pass
    for lam in (lo + 10, LAM_C, hi - 10):
        _, cx, cy, rx, ry = footprints(0.0, lam)[-1]
        g = (np.arange(1200) + 0.5) / 1200 * 14.0 - 7.0
        qx, qy = np.meshgrid(g, g)
        kx, ky, kz = grating(collimated_direction(0.0, 0.0), lam)
        s_, c_ = math.sin(THETA), math.cos(THETA)
        t = (ARM_PUPIL - qy * s_) / (ky * s_ + kz * c_)
        passes = (qx + t * kx) ** 2 + (qy + t * ky - ARM_PUPIL * s_) ** 2 + (t * kz - ARM_PUPIL * c_) ** 2 <= (D_STOP / 2) ** 2
        check(f"camera lens seen from the grating at {lam:.0f} nm: lowest point (mm)", cy - ry, qy[passes].min(), 0.012)
        check(f"camera lens seen from the grating at {lam:.0f} nm: highest point (mm)", cy + ry, qy[passes].max(), 0.012)
    # scan mirror
    check("beam walk at -20 deg (mm)", beam_walk(-P.SCAN_HALF_RANGE_DEG), G["beam_walk_on_mirror_mm"][1], 0.006)
    check("beam walk at +20 deg (mm)", beam_walk(+P.SCAN_HALF_RANGE_DEG), G["beam_walk_on_mirror_mm"][0], 0.006)
    worst = max(abs(beam_walk(v)) + mirror_footprint_half_width(v, F_OBJ / N_OBJ) for v in (-P.SCAN_HALF_RANGE_DEG, P.SCAN_HALF_RANGE_DEG))
    check("room left on the mirror (mm)", P.MIRROR[0] / 2 - worst, G["margin_mm"]["mirror_across"], 0.006)
    check("lines in a scan", P.SCAN_LINES, G["lines_for_full_scan"], 0)
    # depth of field and focus
    near, far, e = depth_of_field()
    check("sharp from (mm)", near, M["depth_of_field"]["sharp_from_mm"], 0.06)
    check("sharp to (mm)", far, M["depth_of_field"]["sharp_to_mm"], 0.06)
    check("image may move (um)", e * 1e3, S["sensitivities"]["objective_focus_tolerance_um"], 1e-9)
    # second-order light
    for key, r in M["second_order_light"]["strength"].items():
        lam = 2 * r["comes_from_nm"]        # the first row is the red edge of the sensor, rounded to 0.1 nm
        check(f"filter at {r['comes_from_nm']} nm (%)", 100 * filter_transmission(lam / 2), r["filter_passes_percent_there"], 0.006)
        check(f"second order at {key} nm (%)", 100 * second_order_share(lam), r["second_order_as_percent_of_signal"], 0.006)
    # light budget
    for key, r in B["by_wavelength_nm"].items():
        check(f"electrons per pixel at {key} nm", light_chain(float(key))["electrons"], r["electrons_per_pixel"], 0.051)
    # tolerances
    sens = S["sensitivities"]
    disp = linear_dispersion(LAM_C)
    check("arm angle 0.5 deg (nm)", F_CAM * math.tan(math.radians(0.5)) / disp, sens["arm_angle_0p5deg_nm"], 1e-3)
    check("sensor 0.2 mm off (nm)", 0.2 / disp, sens["sensor_off_lens_axis_0p2mm_nm"], 1e-3)
    check("collimator 0.1 mm sideways (nm)", 0.1 / F_COL * D_NM, sens["collimator_sideways_0p1mm_nm"], 1e-3)
    return S, G, M, B


def write_numbers(S, G, M, B):
    """numbers.tex: one LaTeX macro per number the paper quotes."""
    out = {}

    def put(name, value, fmt="{:.2f}"):
        if name in out:
            raise SystemExit(f"number {name} defined twice")
        if not name.isalpha():
            raise SystemExit(f"macro names are letters only: {name}")
        out[name] = fmt.format(value) if not isinstance(value, str) else value

    deg = math.degrees
    half_w, x_end = P.SENSOR_W / 2, SLIT_USED / 2
    psi_max = math.atan(half_w / F_CAM)
    lo, hi = D_NM * math.sin(THETA - psi_max), D_NM * math.sin(THETA + psi_max)

    # ---- the parts -----------------------------------------------------
    put("Fobj", F_OBJ, "{:g}"); put("Fcol", F_COL, "{:g}"); put("Fcam", F_CAM, "{:g}")
    put("Nobj", N_OBJ, "{:g}"); put("Ncol", N_COL, "{:g}"); put("Ncam", N_CAM, "{:g}")
    put("Dobj", F_OBJ / N_OBJ, "{:.1f}"); put("Dcol", F_COL / N_COL, "{:.1f}"); put("Dstop", D_STOP, "{:.1f}")
    put("SlitUm", W_SLIT * 1e3, "{:.0f}"); put("SlitLen", P.SLIT_LEN, "{:g}")
    put("PixUm", PIX * 1e3, "{:g}"); put("PxDisp", P.SENSOR_PX_DISP, "{:d}"); put("PxSlit", P.SENSOR_PX_SLIT, "{:d}")
    put("SensorW", P.SENSOR_W, "{:.2f}"); put("SensorH", P.SENSOR_H, "{:.2f}"); put("SensorHalfW", half_w, "{:.2f}")
    put("Lpmm", P.GRATING_LPMM, "{:d}"); put("Dnm", D_NM, "{:.0f}"); put("LamC", LAM_C, "{:.0f}")
    put("Sobj", S_OBJ, "{:.0f}"); put("FilterEdge", P.FILTER_CUT_ON_NM, "{:.0f}"); put("FilterTol", P.FILTER_EDGE_TOL_NM, "{:.0f}")
    put("FilterD", P.FILTER_D, "{:g}"); put("FilterT", P.FILTER_T, "{:g}")
    put("ObjCra", P.OBJ_CRA_DEG, "{:g}"); put("CamCra", P.CAM_CRA_DEG, "{:g}")
    put("ObjCraHeight", P.OBJ_IMAGE_HALF_HEIGHT, "{:g}")

    # ---- section 3: scan mirror -------------------------------------------
    put("StepDeg", P.MOTOR_STEP_DEG, "{:g}"); put("Microsteps", P.MICROSTEPS, "{:d}")
    put("MirrorStepDeg", P.MOTOR_STEP_DEG / P.MICROSTEPS, "{:.5f}")
    put("ViewStepDeg", view_step(1), "{:.4f}")
    put("LineSteps", P.SCAN_LINE_STEP, "{:d}")
    put("LineStepDeg", view_step(P.SCAN_LINE_STEP), "{:.3f}")
    put("LineStepMrad", math.radians(view_step(P.SCAN_LINE_STEP)) * 1e3, "{:.2f}")
    put("ScanHalf", P.SCAN_HALF_RANGE_DEG, "{:g}"); put("ScanFull", 2 * P.SCAN_HALF_RANGE_DEG, "{:g}")
    put("ScanEnd", P.SCAN_END_POS, "{:d}"); put("ScanLines", P.SCAN_LINES, "{:d}")
    put("ScanEndMinus", P.SCAN_END_POS - P.SCAN_LINE_STEP, "{:d}")
    put("ScanHalfLines", (P.SCAN_LINES - 1) // 2, "{:d}")
    put("ScanHalfExact", P.SCAN_END_POS * view_step(1), "{:.3f}")
    put("MirrorOffset", P.MIRROR_FACE_OFFSET, "{:g}"); put("MirrorSize", P.MIRROR[0], "{:g}")
    put("WalkPlus", beam_walk(P.SCAN_HALF_RANGE_DEG), "{:.2f}"); put("WalkMinus", beam_walk(-P.SCAN_HALF_RANGE_DEG), "{:.2f}")
    put("WalkTotal", beam_walk(-P.SCAN_HALF_RANGE_DEG) - beam_walk(P.SCAN_HALF_RANGE_DEG), "{:.1f}")
    put("FootRest", 2 * mirror_footprint_half_width(0.0, F_OBJ / N_OBJ), "{:.1f}")
    foot_end = mirror_footprint_half_width(P.SCAN_HALF_RANGE_DEG, F_OBJ / N_OBJ)
    put("FootHalfEnd", foot_end, "{:.2f}")
    put("WalkPlusAbs", abs(beam_walk(P.SCAN_HALF_RANGE_DEG)), "{:.2f}")
    put("FootReach", foot_end + abs(beam_walk(P.SCAN_HALF_RANGE_DEG)), "{:.2f}")
    put("MirrorRoom", G["margin_mm"]["mirror_across"], "{:.1f}"); put("WindowRoom", G["margin_mm"]["window_x"], "{:.1f}")
    put("MirrorRoomAlong", G["margin_mm"]["mirror_along"], "{:.1f}")
    az = math.radians(P.SCAN_HALF_RANGE_DEG)
    put("WallWidth", 2 * S_OBJ * math.tan(az), "{:.0f}")
    put("WallStretch", 100 * (1 / math.cos(az) - 1), "{:.1f}")
    put("OverlapPct", 100 * (1 - math.radians(view_step(P.SCAN_LINE_STEP)) / (W_SLIT / S_IMG)), "{:.0f}")

    # ---- section 4: objective and slit --------------------------------------
    put("Simg", S_IMG, "{:.3f}"); put("FocusOut", S_IMG - F_OBJ, "{:.3f}"); put("FocusOutUm", (S_IMG - F_OBJ) * 1e3, "{:.0f}")
    put("MagObj", S_IMG / S_OBJ, "{:.5f}"); put("MagObjInv", S_OBJ / S_IMG, "{:.1f}")
    put("IfovMrad", W_SLIT / S_IMG * 1e3, "{:.2f}"); put("IfovDeg", deg(W_SLIT / S_IMG), "{:.3f}")
    put("IfovInfMrad", W_SLIT / F_OBJ * 1e3, "{:.2f}"); put("IfovInfDeg", deg(W_SLIT / F_OBJ), "{:.2f}")
    put("LineThick", W_SLIT * S_OBJ / S_IMG, "{:.2f}"); put("LineThickInf", W_SLIT * S_OBJ / F_OBJ, "{:.1f}")
    put("SlitUsed", SLIT_USED, "{:.3f}"); put("SlitUsedShort", SLIT_USED, "{:.2f}"); put("SlitHalf", x_end, "{:.3f}")
    put("FovDeg", 2 * deg(math.atan(x_end / S_IMG)), "{:.1f}"); put("FovInfDeg", 2 * deg(math.atan(x_end / F_OBJ)), "{:.1f}")
    put("LineLen", SLIT_USED * S_OBJ / S_IMG, "{:.0f}"); put("LineLenInf", round(SLIT_USED * S_OBJ / F_OBJ, -1), "{:.0f}")
    put("FocusDiffPct", 100 * (S_IMG / F_OBJ - 1), "{:.1f}")
    near, far, e = depth_of_field()
    put("Nslit", N_SLIT, "{:.2f}"); put("NslitShort", N_SLIT, "{:.1f}")
    put("BlurOk", W_SLIT / 2 * 1e3, "{:.0f}"); put("FocusTol", e * 1e3, "{:.0f}")
    put("DofNear", near, "{:.0f}"); put("DofFar", far, "{:.0f}")
    put("DofNearM", near / 1e3, "{:.2f}"); put("DofFarM", far / 1e3, "{:.1f}")
    put("BlurHalfM", M["depth_of_field"]["blur_at_500_mm_um"], "{:.0f}"); put("BlurInf", M["depth_of_field"]["blur_at_infinity_um"], "{:.0f}")
    put("SlitDiffMrad", LAM_C * 1e-6 / W_SLIT * 1e3, "{:.1f}"); put("SlitDiffDeg", deg(LAM_C * 1e-6 / W_SLIT), "{:.2f}")
    put("ConeHalfDeg", deg(math.atan(0.5 / N_SLIT)), "{:.1f}"); put("ConeHalfMrad", math.atan(0.5 / N_SLIT) * 1e3, "{:.0f}")
    put("ObjConeHalfDeg", deg(math.atan(0.5 / N_OBJ)), "{:.1f}")

    # ---- section 5: collimator ----------------------------------------------
    gamma_end = math.atan(x_end / F_COL)
    put("SlitAngMrad", W_SLIT / F_COL * 1e3, "{:.1f}"); put("GammaEndDeg", deg(gamma_end), "{:.2f}")
    put("GammaEndMrad", gamma_end * 1e3, "{:.1f}")
    put("BeamX", D_STOP, "{:.1f}"); put("BeamY", D_STOP / math.cos(THETA), "{:.1f}")
    put("CollShiftNm", 0.1 / F_COL * D_NM, "{:.0f}"); put("CollShiftMrad", 0.1 / F_COL * 1e3, "{:.0f}")

    # ---- section 6: grating ----------------------------------------------------
    put("ThetaDeg", deg(THETA), "{:.2f}"); put("ThetaDegShort", deg(THETA), "{:.1f}")
    put("SinTheta", math.sin(THETA), "{:.3f}"); put("CosTheta", math.cos(THETA), "{:.4f}")
    put("LamLo", lo, "{:.1f}"); put("LamHi", hi, "{:.1f}"); put("LamLoShort", lo, "{:.0f}"); put("LamHiShort", hi, "{:.0f}")
    put("BetaLo", deg(diffraction_angle(lo)), "{:.2f}"); put("BetaHi", deg(diffraction_angle(hi)), "{:.2f}")
    put("BandWidth", hi - lo, "{:.0f}"); put("BandMid", (hi + lo) / 2, "{:.1f}")
    put("AngDispMradNm", 1e3 / (D_NM * math.cos(THETA)), "{:.3f}"); put("AngDispDegNm", deg(1 / (D_NM * math.cos(THETA))), "{:.4f}")
    put("AnamLo", math.cos(diffraction_angle(lo)), "{:.3f}"); put("AnamC", math.cos(THETA), "{:.3f}"); put("AnamHi", math.cos(diffraction_angle(hi)), "{:.3f}")
    put("ZeroOrderMm", F_CAM * math.tan(THETA), "{:.1f}"); put("ZeroOrderRatio", F_CAM * math.tan(THETA) / half_w, "{:.1f}")
    two_lo = deg(diffraction_angle(lo, m=2)) - deg(THETA)
    put("SecondLoOff", two_lo, "{:.1f}"); put("SecondLoBeta", deg(diffraction_angle(lo, m=2)), "{:.1f}")
    put("SecondSameLo", 2 * lo, "{:.0f}")
    put("HalfHi", hi / 2, "{:.1f}"); put("HalfLo", lo / 2, "{:.0f}")

    # ---- section 7: camera lens and sensor -------------------------------------
    put("PsiMaxDeg", deg(psi_max), "{:.2f}"); put("TanPsiMax", half_w / F_CAM, "{:.4f}")
    put("DispUmNm", linear_dispersion(LAM_C) * 1e3, "{:.2f}"); put("DispUmNmShort", linear_dispersion(LAM_C) * 1e3, "{:.1f}")
    put("NmPx", PIX / linear_dispersion(LAM_C), "{:.3f}"); put("NmPxShort", PIX / linear_dispersion(LAM_C), "{:.2f}")
    put("NmPxLo", PIX / linear_dispersion(lo), "{:.3f}"); put("NmPxHi", PIX / linear_dispersion(hi), "{:.3f}")
    c1, c2, c3 = wavelength_series()
    fit = S["pixel_to_nm_cubic"]
    put("SeriesOne", c1, "{:.5f}"); put("SeriesTwo", c2 * 1e5, "{:.3f}"); put("SeriesThree", c3 * 1e9, "{:.2f}")
    put("FitOne", fit[2], "{:.5f}"); put("FitTwo", fit[1] * 1e5, "{:.3f}"); put("FitThree", fit[0] * 1e9, "{:.2f}")
    put("FitErr", S["pixel_to_nm_fit_error_nm"], "{:.2f}")
    half_px = P.SENSOR_PX_DISP / 2
    put("BowTwo", abs(c2) * half_px ** 2, "{:.1f}"); put("BowThree", abs(c3) * half_px ** 3, "{:.1f}"); put("HalfPx", half_px, "{:.0f}")
    put("LinearSpan", c1 * P.SENSOR_PX_DISP, "{:.0f}")

    # ---- section 8: spectral resolution ------------------------------------------
    put("Mag", F_CAM / F_COL, "{:.3f}"); put("MagShort", F_CAM / F_COL, "{:.2f}")
    put("SlitImgPlain", W_SLIT * F_CAM / F_COL * 1e3, "{:.1f}")
    for tag, lam in (("Lo", lo), ("C", LAM_C), ("Hi", hi)):
        wimg = slit_image_width(lam)
        put("SlitImg" + tag, wimg * 1e3, "{:.1f}"); put("SlitImgPx" + tag, wimg / PIX, "{:.1f}")
        put("ResPower" + tag, lam / bandpass(), "{:.0f}")
    put("Bandpass", bandpass(), "{:.1f}"); put("BandpassLong", bandpass(), "{:.2f}")
    put("Bands", (hi - lo) / bandpass(), "{:.0f}")
    put("PxPerBand", bandpass() / (PIX / linear_dispersion(LAM_C)), "{:.1f}")
    grooves = D_STOP / math.cos(THETA) * P.GRATING_LPMM
    put("Grooves", grooves, "{:.0f}"); put("GratingLimit", LAM_C / grooves, "{:.2f}")
    airy = 2.44 * LAM_C * 1e-6 * N_CAM
    put("AiryUm", airy * 1e3, "{:.1f}"); put("AiryPx", airy / PIX, "{:.1f}"); put("AiryNm", airy / linear_dispersion(LAM_C), "{:.2f}")
    blur2 = 2 * PIX
    put("LensBlurNm", blur2 / linear_dispersion(LAM_C), "{:.1f}")
    total = math.sqrt(bandpass() ** 2 + (airy / linear_dispersion(LAM_C)) ** 2 + (blur2 / linear_dispersion(LAM_C)) ** 2
                      + (PIX / linear_dispersion(LAM_C)) ** 2 + (LAM_C / grooves) ** 2)
    put("ResTotal", total, "{:.1f}")
    put("DoubletSep", 579.07 - 576.96, "{:.1f}")

    # ---- section 9: the picture ----------------------------------------------------
    put("PixOnSlit", PIX / (F_CAM / F_COL) * 1e3, "{:.2f}")
    put("PixIfovMrad", PIX / (F_CAM / F_COL) / S_IMG * 1e3, "{:.3f}"); put("PixIfovInfMrad", PIX / (F_CAM / F_COL) / F_OBJ * 1e3, "{:.2f}")
    put("PixIfovDeg", deg(PIX / (F_CAM / F_COL) / F_OBJ), "{:.3f}")
    put("PixAtOneM", PIX / (F_CAM / F_COL) / S_IMG * S_OBJ, "{:.2f}")
    put("RowsPerLine", W_SLIT / (PIX / (F_CAM / F_COL)), "{:.1f}")
    put("PointsAlong", P.SENSOR_PX_SLIT / (W_SLIT / (PIX / (F_CAM / F_COL))), "{:.0f}")
    put("HalfRows", P.SENSOR_PX_SLIT / 2, "{:.0f}")
    for tag, lam in (("Lo", lo), ("Six", 600.0), ("C", LAM_C), ("Eight", 850.0), ("Hi", hi)):
        put("SmilePx" + tag, smile_px(lam, x_end), "{:.1f}"); put("SmileNm" + tag, smile_nm(lam, x_end), "{:.2f}")
        put("KeyPx" + tag, abs(sensor_position(x_end, 0.0, lam)[0]) / PIX - P.SENSOR_PX_SLIT / 2, "{:.1f}")
    put("SmileFrac", 1e3 * (1 / math.cos(gamma_end) - 1), "{:.3f}"); put("SmileFracApprox", 1e3 * gamma_end ** 2 / 2, "{:.3f}")
    put("KeyPct", 100 * (1 / math.cos(psi_max) - 1), "{:.2f}")
    put("KeySpread", S["keystone_spread_px_over_the_whole_usable_range"], "{:.1f}")

    # ---- section 10: which rays get through -------------------------------------------
    put("NslitY", N_SLIT * math.cos(THETA), "{:.2f}")
    put("EpX", D_STOP * S_IMG / F_COL, "{:.1f}"); put("EpY", D_STOP / math.cos(THETA) * S_IMG / F_COL, "{:.1f}")
    z_k = Z_GRATING + ARM_PUPIL
    put("Zgrating", Z_GRATING, "{:.1f}"); put("ArmPupil", ARM_PUPIL, "{:.0f}"); put("Zcam", z_k, "{:.1f}")
    put("TwoFcol", 2 * F_COL, "{:.0f}")
    for tag, name in (("A", "CIL122"), ("B", "CIL161")):
        p = exit_pupil_distance(name)
        put("ExitPupil" + tag, p, "{:.1f}"); put("CraEnd" + tag, deg(math.atan(x_end / p)), "{:.1f}")
        put("PupilImage" + tag, pupil_image_z(p), "{:.1f}"); put("PupilShift" + tag, F_COL ** 2 / p, "{:.1f}")
        put("Mismatch" + tag, pupil_mismatch(x_end, p), "{:.2f}")
        put("Need" + tag, D_STOP / 2 + pupil_mismatch(x_end, p), "{:.1f}")
        put("AtCollimator" + tag, x_end * (1 + F_COL / p), "{:.1f}")
        ref = throughput(0.0, LAM_C, name)
        losses = [100 * (1 - throughput(x_end, lam, name) / throughput(0.0, lam, name)) for lam in (lo + 10, LAM_C, hi - 10)]
        put("LossMin" + tag, min(losses), "{:.0f}"); put("LossMax" + tag, max(losses), "{:.0f}")
        del ref
    put("HaveRadius", P.BAFFLE_D / 2, "{:.1f}"); put("StopRadius", D_STOP / 2, "{:.1f}")
    put("HoleD", P.BAFFLE_D, "{:g}")
    probe_lo, probe_hi = S["usable_band_nm"][0] + 10, S["usable_band_nm"][1] - 10
    fine = throughput(0.0, LAM_C, n=1200)
    put("TpLoFine", throughput(0.0, probe_lo, n=1200) / fine, "{:.3f}"); put("TpHiFine", throughput(0.0, probe_hi, n=1200) / fine, "{:.3f}")
    cam_lens = footprints(0.0, probe_hi)[-1]
    put("RedReach", abs(cam_lens[2]) + cam_lens[4], "{:.2f}")
    put("CollRadius", F_COL / N_COL / 2, "{:.2f}")
    put("ProbeLo", lo + 10, "{:.0f}"); put("ProbeHi", hi - 10, "{:.0f}")
    put("TpLo", throughput(0.0, lo + 10) / throughput(0.0, LAM_C), "{:.2f}"); put("TpHi", throughput(0.0, hi - 10) / throughput(0.0, LAM_C), "{:.2f}")
    put("TpLoRay", S["throughput"]["CIL122"]["relative"][str(round(lo + 10))][0], "{:.2f}")
    put("TpHiRay", S["throughput"]["CIL122"]["relative"][str(round(hi - 10))][0], "{:.2f}")
    b_lo, b_hi = diffraction_angle(lo + 10), diffraction_angle(hi - 10)
    put("AnamTpLo", math.cos(THETA) * math.cos(b_lo - THETA) / math.cos(b_lo), "{:.2f}")
    put("AnamTpHi", math.cos(THETA) * math.cos(b_hi - THETA) / math.cos(b_hi), "{:.2f}")
    put("CornerLoss", 100 * (1 - throughput(x_end, hi - 10) / throughput(0.0, hi - 10)), "{:.0f}")

    # ---- section 11: how much light ------------------------------------------------------
    ch = light_chain(700.0)
    put("LampW", LB.LAMP_W, "{:.0f}"); put("LampRadiant", LB.LAMP_RADIANT, "{:g}"); put("LampRadiantPct", 100 * LB.LAMP_RADIANT, "{:.0f}"); put("LampK", LB.LAMP_TEMP_K, "{:.0f}")
    put("LampDist", LB.LAMP_DIST_M, "{:g}"); put("Reflectance", LB.SCENE_REFLECTANCE, "{:g}")
    put("ExposureMs", LB.EXPOSURE_S * 1e3, "{:.0f}")
    put("Tmirror", LB.T_MIRROR, "{:.2f}"); put("Tlens", LB.T_LENS, "{:.2f}"); put("Tfilter", LB.T_FILTER, "{:.2f}"); put("Tgrating", LB.T_GRATING, "{:.2f}")
    put("Ttotal", ch["transmission"], "{:.3f}"); put("TtotalPct", 100 * ch["transmission"], "{:.0f}")
    put("LampIrr", ch["irradiance"], "{:.1f}"); put("LampShare", ch["share"] * 1e4, "{:.2f}")
    put("SceneIrrMw", ch["e_scene"] * 1e3, "{:.1f}"); put("RadianceMw", ch["radiance"] * 1e3, "{:.2f}")
    put("SolidAngle", math.pi / (4 * N_CAM ** 2), "{:.3f}")
    put("SensorIrrUw", ch["e_sensor"] * 1e6, "{:.1f}")
    put("PixWattsE", ch["watts"] * 1e15, "{:.2f}")
    put("PhotonJ", ch["photon_j"] * 1e19, "{:.2f}"); put("Photons", ch["photons"], "{:.0f}")
    put("QeSeven", ch["qe"], "{:.2f}"); put("ElectronsSeven", ch["electrons"], "{:.0f}")
    put("EtenduePix", (PIX ** 2) * math.pi / (4 * N_CAM ** 2) * 1e6, "{:.2f}")
    px_w, px_t = B["resolution_element_px"]
    put("ElemW", px_w, "{:.1f}"); put("ElemT", px_t, "{:.1f}"); put("ElemPx", px_w * px_t, "{:.0f}")
    rows = []
    for key, r in B["by_wavelength_nm"].items():
        c = light_chain(float(key))
        rows.append(f"{key} & {c['share'] * 1e4:.2f} & {c['e_sensor'] * 1e6:.1f} & {c['photons']:.0f} & {c['qe']:.2f} & "
                    f"{r['electrons_per_pixel']:.0f} & {r['electrons_per_resolution_element']:,} & {r['shot_noise_snr_per_element']:.0f} \\\\".replace(",", r"\,"))
    put("LightRows", "\n".join(rows))
    e_all = [r["electrons_per_pixel"] for r in B["by_wavelength_nm"].values()]
    put("ElecMin", min(e_all), "{:.0f}"); put("ElecMax", max(e_all), "{:.0f}")
    put("ScanSeconds", P.SCAN_LINES * 2 * 0.1, "{:.0f}")
    put("PanBand", 400.0 / bandpass(), "{:.0f}")

    # ---- section 12: second-order light -----------------------------------------------------
    leak = 2 * P.FILTER_LEAK_NM
    put("LeakNm", P.FILTER_LEAK_NM, "{:.0f}"); put("SecondFrom", leak, "{:.0f}"); put("SecondMargin", leak - hi, "{:.0f}")
    put("SecondMarginPx", (sensor_position(0, 0, leak)[1] - half_w) / PIX, "{:.0f}")
    put("SecondMarginMm", sensor_position(0, 0, leak)[1] - half_w, "{:.2f}")
    put("SecondLimitLo", leak - 2 * P.FILTER_EDGE_TOL_NM, "{:.0f}"); put("SecondLimitHi", leak + 2 * P.FILTER_EDGE_TOL_NM, "{:.0f}")
    rows = []
    for nm in (hi, 970.0, 980.0, 990.0):
        rows.append(f"{nm:.0f} & {nm / 2:.1f} & {100 * filter_transmission(nm / 2):.1f} & {100 * second_order_share(nm):.1f} \\\\")
    put("SecondRows", "\n".join(rows))
    put("SecondAtEdge", 100 * second_order_share(hi), "{:.1f}"); put("SecondAtLeak", 100 * second_order_share(leak), "{:.1f}")
    put("SecondAtEdgeLowFilter", 100 * second_order_share(hi, -P.FILTER_EDGE_TOL_NM), "{:.0f}")
    put("FilterAtLeak", 100 * filter_transmission(P.FILTER_LEAK_NM), "{:.0f}"); put("FilterAtEdge", 100 * filter_transmission(P.FILTER_CUT_ON_NM), "{:.0f}")
    put("FilterAtHalfHi", 100 * filter_transmission(hi / 2), "{:.1f}")
    put("TwiceEdge", 2 * P.FILTER_CUT_ON_NM, "{:.0f}")
    put("QeRatio", sensor_qe(P.FILTER_LEAK_NM) / sensor_qe(leak), "{:.0f}")
    put("ColsBeyondLimit", (half_w - sensor_position(0, 0, leak - 2 * P.FILTER_EDGE_TOL_NM)[1]) / PIX, "{:.0f}")

    # ---- section 13: tolerances -----------------------------------------------------------------
    disp = linear_dispersion(LAM_C)
    sens = S["sensitivities"]
    put("TolArm", F_CAM * math.tan(math.radians(0.5)) / disp, "{:.0f}"); put("TolArmMm", F_CAM * math.tan(math.radians(0.5)), "{:.3f}")
    put("TolSensor", 0.2 / disp, "{:.0f}"); put("TolColl", 0.1 / F_COL * D_NM, "{:.0f}")
    put("TolGratingTilt", sens["grating_clocking_1deg_px_across_spectrum"], "{:.0f}")
    put("TolGratingShift", sens["grating_clocking_1deg_px_shift_of_band"], "{:.0f}")
    put("TolSlitLean", sens["slit_clocking_1deg_px_along_slit"], "{:.0f}")
    put("TolCamFocus", sens["camera_focus_tolerance_um"], "{:.0f}"); put("TolCollFocus", sens["camera_focus_tolerance_um"] / (F_CAM / F_COL) ** 2, "{:.0f}")
    put("LongMag", (F_CAM / F_COL) ** 2, "{:.2f}")
    put("ThreadPitch", P.M12_PITCH, "{:g}")
    put("TurnObj", e / P.M12_PITCH, "{:.2f}"); put("TurnColl", sens["camera_focus_tolerance_um"] / (F_CAM / F_COL) ** 2 * 1e-3 / P.M12_PITCH, "{:.2f}")
    # how much the red edge moves with the grating's pitch and the camera lens's focal length
    f_short = F_CAM * 0.96
    put("RedEdgeShortF", D_NM * math.sin(THETA + math.atan(half_w / f_short)), "{:.0f}")
    put("RedEdgeCoarse", 1.01 * hi, "{:.0f}")

    # ---- section 14: what to look for at first light ----------------------------------------------
    rows = []
    lines = (("mercury, green", 546.07), ("mercury, yellow pair", 576.96), ("", 579.07), ("europium phosphor, red (about)", 611.6))
    cols = {}
    for name, lam in lines:
        y = sensor_position(0.0, 0.0, lam)[1]
        cols[lam] = y / PIX
        rows.append(f"{name} & {lam:.2f} & ${y:+.3f}$ & ${y / PIX:+.0f}$ & {PIX / linear_dispersion(lam):.3f} \\\\")
    put("LineRows", "\n".join(rows))
    put("LineGap", round(cols[611.6]) - round(cols[546.07]), "{:.0f}")
    put("DoubletPx", cols[579.07] - cols[576.96], "{:.1f}")
    put("DoubletWidthPx", cols[579.07] - cols[576.96] + slit_image_width(578.0) / PIX, "{:.0f}")

    # ---- the comparison table ------------------------------------------------------------------
    def row(what, mine, theirs, fmt):
        return f"{what} & ${fmt.format(mine)}$ & ${fmt.format(theirs)}$ \\\\"

    comp = [
        row(r"Camera arm angle $\theta$ (deg)", deg(THETA), S["arm_angle_deg"], "{:.3f}"),
        row(r"Blue edge of the sensor (nm)", lo, S["band_on_sensor_nm"][0], "{:.2f}"),
        row(r"Red edge of the sensor (nm)", hi, S["band_on_sensor_nm"][1], "{:.2f}"),
        row(r"Dispersion at the centre (\si{\um\per\nm})", linear_dispersion(LAM_C) * 1e3, S["dispersion_um_per_nm"], "{:.3f}"),
        row(r"Wavelength scale, linear term (nm/px)", c1, fit[2], "{:.5f}"),
        row(r"Wavelength scale, quadratic term ($10^{-5}$ nm/px$^2$)", c2 * 1e5, fit[1] * 1e5, "{:.3f}"),
        row(r"Wavelength scale, cubic term ($10^{-9}$ nm/px$^3$)", c3 * 1e9, fit[0] * 1e9, "{:.2f}"),
        row(r"Slit image at \SI{740}{\nm} (\si{\um})", slit_image_width(LAM_C) * 1e3, S["resolution"][str(round(LAM_C))]["slit_image_um"], "{:.3f}"),
        row(r"Band on one pixel (nm)", bandpass(), S["resolution"][str(round(LAM_C))]["fwhm_nm"], "{:.3f}"),
    ]
    probes = [S["usable_band_nm"][0] + 10, 600.0, LAM_C, 850.0, S["usable_band_nm"][1] - 10]
    for lam, (key, v) in zip(probes, S["smile_px_at_slit_end"].items()):
        comp.append(row(rf"Smile at the slit's end, \SI{{{key}}}{{\nm}} (px)", smile_px(lam, -x_end), v, "{:.3f}"))
    for lam, (key, v) in zip(probes, S["keystone_px_at_slit_end"].items()):
        if key in (str(round(probes[0])), str(round(LAM_C)), str(round(probes[-1]))):
            comp.append(row(rf"Slit's end lands at, \SI{{{key}}}{{\nm}} (px from centre)", sensor_position(-x_end, 0.0, lam)[0] / PIX, v, "{:.2f}"))
    for name, label in (("CIL122", r"\SI{12}{\mm} objective"), ("CIL161", r"\SI{16}{\mm} objective")):
        key = str(round(probes[-1]))
        mine = throughput(x_end, probes[-1], name) / throughput(0.0, LAM_C, name)
        comp.append(row(rf"Light at the slit's end, \SI{{{key}}}{{\nm}}, {label}", mine, S["throughput"][name]["relative"][key][-1], "{:.2f}"))
    comp += [
        row(r"Beam walk on the mirror at $+\SI{20}{\degree}$ (mm)", beam_walk(P.SCAN_HALF_RANGE_DEG), G["beam_walk_on_mirror_mm"][0], "{:.2f}"),
        row(r"Room left on the mirror (mm)", P.MIRROR[0] / 2 - max(abs(beam_walk(v)) + mirror_footprint_half_width(v, F_OBJ / N_OBJ) for v in (-20.0, 20.0)), G["margin_mm"]["mirror_across"], "{:.2f}"),
        row(r"Sharp from (mm)", near, M["depth_of_field"]["sharp_from_mm"], "{:.0f}"),
        row(r"Sharp to (mm)", far, M["depth_of_field"]["sharp_to_mm"], "{:.0f}"),
    ]
    put("CompareRows", "\n".join(comp))

    # ---- appendix: the 300 lines/mm option --------------------------------------------------------
    other = RESULTS / "summary_300.json"
    if P.GRATING_LPMM == 500 and other.exists():
        T = json.loads(other.read_text())
        d3, lam3 = 1e6 / 300.0, T["center_wavelength_nm"]
        th3 = math.asin(lam3 / d3)
        lo3, hi3 = d3 * math.sin(th3 - psi_max), d3 * math.sin(th3 + psi_max)
        disp3 = F_CAM / (d3 * math.cos(th3))
        check("300 lines/mm: arm angle (deg)", deg(th3), T["arm_angle_deg"], 1e-9)
        check("300 lines/mm: blue edge (nm)", lo3, T["band_on_sensor_nm"][0], 0.02)
        check("300 lines/mm: red edge (nm)", hi3, T["band_on_sensor_nm"][1], 0.02)
        check("300 lines/mm: nm per pixel", PIX / disp3, T["nm_per_pixel"], 1e-4)
        check("300 lines/mm: band on one pixel (nm)", W_SLIT * d3 / F_COL, T["resolution"][str(round(lam3))]["fwhm_nm"], 1e-3)
        use = T["usable_band_nm"]
        sm = [(sensor_position(x_end, 0, lam, d=d3, theta=th3)[1] - sensor_position(0, 0, lam, d=d3, theta=th3)[1]) / PIX for lam in use]
        for mine, (key, v) in zip(sm, T["smile_px_at_the_ends_of_the_usable_range"].items()):
            check(f"300 lines/mm: smile at {key} nm (px)", mine, v, 1e-6)
        put("ThreeTheta", deg(th3), "{:.2f}"); put("ThreeLamC", lam3, "{:.0f}"); put("ThreeD", d3, "{:.0f}")
        put("ThreeLo", lo3, "{:.0f}"); put("ThreeHi", hi3, "{:.0f}")
        put("ThreeNmPx", PIX / disp3, "{:.3f}"); put("ThreeDisp", disp3 * 1e3, "{:.1f}")
        put("ThreeBandpass", W_SLIT * d3 / F_COL, "{:.1f}")
        put("ThreeSmileLo", sm[0], "{:.1f}"); put("ThreeSmileHi", sm[1], "{:.1f}")
        put("ThreeZero", F_CAM * math.tan(th3), "{:.1f}")
        put("ThreeUseLo", use[0], "{:.0f}"); put("ThreeUseHi", use[1], "{:.0f}")
        put("ThreeBands", (use[1] - use[0]) / (W_SLIT * d3 / F_COL), "{:.0f}")
        put("ThreeSlitImg", W_SLIT * F_CAM / F_COL / math.cos(th3) * 1e3, "{:.1f}")

    put("NumChecks", len(CHECKS), "{:d}")
    lines_out = ["% Written by derivations.py. Do not edit: change parameters.py and run the script again.\n"]
    for name, text in out.items():
        lines_out.append(f"\\newcommand{{\\v{name}}}{{{text}}}\n")
    (HERE / "numbers.tex").write_text("".join(lines_out))
    return out


def main():
    if P.GRATING_LPMM != 500:
        raise SystemExit("the paper is written for the 500 lines/mm film: run this without HSI_GRATING set")
    S, G, M, B = compare_with_ray_trace()
    out = write_numbers(S, G, M, B)
    width = max(len(c[0]) for c in CHECKS)
    print(f"{'closed form against the ray trace':<{width}}  {'closed form':>14}  {'ray trace':>14}")
    for what, mine, theirs, _ in CHECKS:
        print(f"{what:<{width}}  {mine:>14.6g}  {theirs:>14.6g}")
    print(f"\n{len(CHECKS)} checks passed. {len(out)} numbers written to {HERE / 'numbers.tex'}")


if __name__ == "__main__":
    main()
