"""Draws the figures of the optics paper into figures/.

    python docs/optics_math/figures.py            # all of them
    python docs/optics_math/figures.py train smile   # only the ones named

Every curve comes from the functions in derivations.py, and the points marked
"ray trace" are read from the Optiland results in optics/results/. Needs NumPy
and Matplotlib.

Colours: blue is the blue edge of the sensor, black the centre wavelength, red
the red edge. They stand for the place in the spectrum, not for the colour the
eye would see. Wherever two lines could be confused they also differ in dash
pattern or carry a label.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Arc, Ellipse, FancyArrowPatch, Polygon, Rectangle  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import derivations as D  # noqa: E402

P = D.P
OUT = HERE / "figures"

BLUE, RED, INK = "#257de0", "#ec4647", "#1a1a1a"
ORANGE, AQUA = "#f47230", "#00b894"
GREY, LIGHT = "#666666", "#c8c8c8"
WIDTH = 6.5          # inches: the text width of the paper

plt.rcParams.update({
    "font.family": ["Latin Modern Roman", "DejaVu Serif"],
    "mathtext.fontset": "cm",
    "font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9, "legend.fontsize": 8,
    "xtick.labelsize": 8, "ytick.labelsize": 8,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "axes.spines.top": False, "axes.spines.right": False,
    "grid.color": "#e3e3e3", "grid.linewidth": 0.5,
    "lines.linewidth": 1.4, "legend.frameon": False,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.03,
    "axes.unicode_minus": True,
})

HALF_W = P.SENSOR_W / 2
X_END = D.SLIT_USED / 2
PSI_MAX = math.atan(HALF_W / D.F_CAM)
LAM_LO = D.D_NM * math.sin(D.THETA - PSI_MAX)
LAM_HI = D.D_NM * math.sin(D.THETA + PSI_MAX)
THREE = ((LAM_LO, BLUE, "-"), (D.LAM_C, INK, "-"), (LAM_HI, RED, "-"))


def results(name):
    return json.loads((D.RESULTS / name).read_text())


def save(fig, name):
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / f"{name}.pdf", metadata={"CreationDate": None})      # no time stamp: the same picture gives the same file
    plt.close(fig)
    print("wrote", OUT / f"{name}.pdf")


def bare(ax):
    """An axes for a drawing: no frame, no ticks, true proportions."""
    ax.set_aspect("equal")
    ax.axis("off")


def lens(ax, z, half, angle=0.0, centre_y=0.0, **kw):
    """A thin lens, drawn as a line with an arrow head at both ends. `angle` leans it."""
    dz, dy = -half * math.sin(angle), half * math.cos(angle)
    style = dict(arrowstyle="<->", mutation_scale=7, lw=1.3, color=INK, shrinkA=0, shrinkB=0)
    style.update(kw)
    ax.add_patch(FancyArrowPatch((z - dz, centre_y - dy), (z + dz, centre_y + dy), **style))


def dim(ax, p0, p1, text, offset=(0, 0), ha="center", va="bottom", **kw):
    """A dimension line with a label at its middle."""
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="<->", mutation_scale=5, lw=0.6, color=GREY, shrinkA=0, shrinkB=0))
    ax.text((p0[0] + p1[0]) / 2 + offset[0], (p0[1] + p1[1]) / 2 + offset[1], text, ha=ha, va=va, color=GREY, **kw)


def label(ax, xy, text, xytext, ha="center", va="center", **kw):
    """A label with a thin leader line."""
    ax.annotate(text, xy=xy, xytext=xytext, ha=ha, va=va,
                arrowprops=dict(arrowstyle="-", lw=0.5, color=GREY, shrinkA=1, shrinkB=1), **kw)


# --------------------------------------------------------------------------
# Figure 1. The optical train, from above and from the side
# --------------------------------------------------------------------------
def fig_train():
    th = D.THETA
    zg, arm = D.Z_GRATING, D.ARM_PUPIL
    z_obj = -D.S_IMG
    z_filter = P.X_FILTER_SLOT + P.FILTER_SLOT_W / 2
    xlim = (z_obj - 17, zg + 41)
    ya, yb = (-24.5, 14.5), (-10.5, 12.5)
    scale = WIDTH / (xlim[1] - xlim[0])
    fig, (a, b) = plt.subplots(2, 1, figsize=(WIDTH, scale * (ya[1] - ya[0] + yb[1] - yb[0]) + 0.1),
                               gridspec_kw=dict(height_ratios=[ya[1] - ya[0], yb[1] - yb[0]], hspace=0.0))
    small = dict(fontsize=8, linespacing=1.1)

    # ---- (a) from above: the plane in which the grating spreads the light. y is drawn downward
    bare(a)
    c = (math.cos(th), -math.sin(th))                 # along the arm, in (z, -y)
    e = (math.sin(th), math.cos(th))                  # across the arm
    lens_c = (zg + arm * c[0], arm * c[1])
    sens_c = (zg + (arm + D.F_CAM) * c[0], (arm + D.F_CAM) * c[1])
    for y0 in (-3.3, 0.0, 3.3):                       # three rays of one slit point, as they cross the collimator
        h_obj = y0 * D.S_IMG / D.F_COL
        a.plot([z_obj - 16, z_obj, 0, D.F_COL, zg], [h_obj * (1 - 16 / D.S_OBJ), h_obj, 0, -y0, -y0], color=GREY, lw=0.7)
        for lam, col, _ in THREE:
            beta = D.diffraction_angle(lam)
            dz, dy = math.cos(beta), -math.sin(beta)
            t = (arm - (-y0) * c[1]) / (dz * c[0] + dy * c[1])        # to the plane of the camera lens
            hit = (zg + t * dz, -y0 + t * dy)
            Y = D.F_CAM * math.tan(beta - th)
            spot = (sens_c[0] - Y * e[0], sens_c[1] - Y * e[1])
            a.plot([zg, hit[0], spot[0]], [-y0, hit[1], spot[1]], color=col, lw=0.8)
    a.plot([zg, zg + 27], [0, 0], color=GREY, lw=0.6, ls=(0, (4, 3)))
    a.text(zg + 28, 0, "zero order", va="center", color=GREY, **small)
    lens(a, z_obj, 3.6)
    a.plot([0, 0], [-5.5, -0.3], color=INK, lw=1.6); a.plot([0, 0], [0.3, 5.5], color=INK, lw=1.6)
    lens(a, D.F_COL, 6.25)
    a.add_patch(Rectangle((z_filter - 1.5, -6.25), 3.0, 12.5, fc="#f2c94c", ec=GREY, lw=0.5, alpha=0.75))
    a.plot([zg, zg], [-6.6, 6.6], color=INK, lw=2.2, ls=(0, (0.6, 0.6)))
    lens(a, lens_c[0], 3.9, centre_y=lens_c[1], angle=th)
    hw = HALF_W
    a.plot([sens_c[0] - hw * e[0], sens_c[0] + hw * e[0]], [sens_c[1] - hw * e[1], sens_c[1] + hw * e[1]], color=INK, lw=3, solid_capstyle="butt")
    a.plot([zg, sens_c[0] + 4 * c[0]], [0, sens_c[1] + 4 * c[1]], color=GREY, lw=0.5, ls=(0, (1, 2)))
    a.add_patch(Arc((zg, 0), 40, 40, theta1=-math.degrees(th), theta2=0, color=GREY, lw=0.6))
    a.text(zg + 21, -4.0, rf"$\theta={math.degrees(th):.1f}^\circ$", color=GREY, ha="left", va="center", fontsize=8)
    a.text(z_obj - 2.5, 6.3, f"objective\n$f_\\mathrm{{obj}}={D.F_OBJ:g}$ mm", ha="center", va="bottom", **small)
    a.text(0, 6.3, "slit\n$w=50$ µm", ha="center", va="bottom", **small)
    a.text(D.F_COL, 7.1, f"collimator\n$f_\\mathrm{{col}}={D.F_COL:g}$ mm", ha="center", va="bottom", **small)
    a.text(z_filter, -7.1, "long-pass\nfilter", ha="center", va="top", **small)
    a.text(zg + 3, 7.1, f"grating\n{P.GRATING_LPMM} lines/mm", ha="center", va="bottom", **small)
    label(a, (lens_c[0] - 3.5 * e[0], lens_c[1] - 3.5 * e[1]), f"camera lens\n$f_\\mathrm{{cam}}={D.F_CAM:g}$ mm", (lens_c[0] - 5, lens_c[1] - 13), **small)
    a.text(sens_c[0] - 1.0, sens_c[1] - 4.3, "sensor", ha="center", va="top", **small)
    a.text(xlim[0], -4.4, "from the scene,\n1 m away", ha="left", va="top", **small)
    for (lam, col, _), dy in zip(THREE, (4.2, 0.0, -4.2)):            # which colour lands where
        Y = D.F_CAM * math.tan(D.diffraction_angle(lam) - th)
        spot = (sens_c[0] - Y * e[0] + 0.5 * c[0], sens_c[1] - Y * e[1] + 0.5 * c[1])
        label(a, spot, f"{lam:.0f} nm", (sens_c[0] + 8.5, sens_c[1] + dy), ha="left", color=col, fontsize=8)
    a.text(xlim[0], 13.3, "(a) from above", ha="left", va="center", fontweight="bold")
    a.set_xlim(*xlim); a.set_ylim(*ya)

    # ---- (b) from the side: the plane that holds the slit, with the bend straightened out
    bare(b)
    z_cam, z_sens = zg + arm, zg + arm + D.F_CAM
    b.plot([z_obj - 16, z_sens + 2], [0, 0], color=GREY, lw=0.5, ls=(0, (1, 2)))
    for x, col in ((X_END, ORANGE), (0.0, INK), (-X_END, AQUA)):
        slope = -x / D.F_COL                               # of the parallel beam
        for h in (-D.D_STOP / 2, 0.0, D.D_STOP / 2):        # height in the camera lens's opening
            h_col = h - slope * (z_cam - D.F_COL)           # the same ray at the collimator
            h_obj = x + (x - h_col) * D.S_IMG / D.F_COL     # and at the objective
            src = -x * D.S_OBJ / D.S_IMG                    # the scene point it came from, 1 m to the left
            h_far = h_obj + (src - h_obj) * 16.0 / D.S_OBJ
            b.plot([z_obj - 16, z_obj, 0, D.F_COL, z_cam, z_sens], [h_far, h_obj, x, h_col, h, -x * D.F_CAM / D.F_COL],
                   color=col, lw=1.1 if h == 0 else 0.5)
    lens(b, z_obj, 3.6); lens(b, D.F_COL, 6.25); lens(b, z_cam, 3.9)
    b.add_patch(Rectangle((z_filter - 1.5, -6.25), 3.0, 12.5, fc="#f2c94c", ec=GREY, lw=0.5, alpha=0.6))
    b.plot([zg, zg], [-6.6, 6.6], color=INK, lw=2.2, ls=(0, (0.6, 0.6)))
    b.plot([0, 0], [-5.5, -X_END - 0.05], color=INK, lw=1.6); b.plot([0, 0], [X_END + 0.05, 5.5], color=INK, lw=1.6)
    b.plot([z_sens, z_sens], [-P.SENSOR_H / 2, P.SENSOR_H / 2], color=INK, lw=3, solid_capstyle="butt")
    yd = -8.0
    for z0, z1, t in ((z_obj, 0, rf"$s'={D.S_IMG:.2f}$"), (0, D.F_COL, rf"$f_\mathrm{{col}}={D.F_COL:g}$"),
                      (D.F_COL, z_cam, f"{z_cam - D.F_COL:.1f}"), (z_cam, z_sens, rf"$f_\mathrm{{cam}}={D.F_CAM:g}$")):
        dim(b, (z0, yd), (z1, yd), t, va="top", offset=(0, -0.3), fontsize=8)
    b.text(1.0, 5.8, f"{D.SLIT_USED:.2f} mm of the\nslit is in use", ha="left", va="bottom", **small)
    b.text(z_sens + 1.5, 0, f"sensor,\n{P.SENSOR_H:.1f} mm tall", ha="left", va="center", **small)
    b.text(z_cam, 4.4, "stop", ha="center", va="bottom", **small)
    b.text(zg + 0.3, 7.0, "grating", ha="center", va="bottom", **small)
    b.text(xlim[0], 11.3, "(b) from the side", ha="left", va="center", fontweight="bold")
    b.set_xlim(*xlim); b.set_ylim(*yb)
    save(fig, "train")


# --------------------------------------------------------------------------
# Figure 2. The scan mirror
# --------------------------------------------------------------------------
def mirror_state(view_deg):
    """Mirror for a view angle, in a frame whose origin is the mirror's centre at rest.
    Returns (centre, normal, direction along the face)."""
    a = P.MIRROR_FACE_OFFSET
    phi = math.radians(45.0 + view_deg / 2.0)
    n = np.array([math.cos(phi), math.sin(phi)])
    t = np.array([-math.sin(phi), math.cos(phi)])
    shaft = np.array([-a / math.sqrt(2), -a / math.sqrt(2)])
    return shaft + a * n, n, t


def fig_mirror():
    G = results("scan_geometry.json")
    fig = plt.figure(figsize=(WIDTH, 2.2))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.1, 0.9, 1.15], wspace=0.72)
    a, b, c = (fig.add_subplot(g) for g in gs)

    # ---- (a) the geometry, from above. The turned mirror is drawn at twice the real limit, to show the angles
    bare(a)
    a.set_anchor("N")
    off = P.MIRROR_FACE_OFFSET
    shaft = np.array([-off / math.sqrt(2), -off / math.sqrt(2)])
    for view, col in ((0.0, INK), (40.0, ORANGE)):
        cen, n, t = mirror_state(view)
        p0, p1 = cen - 10 * t, cen + 10 * t
        a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=col, lw=2.4, solid_capstyle="butt", label="mirror at rest" if view == 0 else r"mirror turned by $\delta$")
        a.plot([shaft[0], cen[0]], [shaft[1], cen[1]], color=col, lw=0.6, ls=(0, (2, 2)))
        hit = np.array([shaft[0] + (off + shaft[1] * n[1]) / n[0], 0.0])       # where the axis meets the face
        d = np.array([-1.0, 0.0])
        r = d - 2 * np.dot(d, n) * n
        a.plot([9.5, hit[0]], [0, 0], color=col, lw=0.9)
        a.add_patch(FancyArrowPatch(tuple(hit), tuple(hit + 15.5 * r), arrowstyle="-|>", mutation_scale=7, lw=0.9, color=col, shrinkA=0, shrinkB=0))
    a.plot(*shaft, marker="+", color=INK, ms=7, mew=1.0)
    a.text(shaft[0] - 1.0, shaft[1], "shaft", ha="right", va="center", fontsize=8)
    lens(a, 9.5, 3.6)
    a.text(9.5, 4.2, "objective", ha="center", va="bottom", fontsize=8)
    a.text(1.0, 15.0, "to the\nscene", ha="left", va="top", fontsize=8, linespacing=1.1)
    a.add_patch(Arc((0, 0), 22, 22, theta1=90, theta2=130, color=GREY, lw=0.6))
    a.text(-4.6, 12.3, r"$2\delta$", color=GREY, ha="center", va="center", fontsize=9)
    a.text(-1.5, -4.4, "$b$", color=GREY, ha="center", va="center", fontsize=9)
    a.legend(loc="lower center", fontsize=7.5, handlelength=1.4, bbox_to_anchor=(0.5, -0.02), borderaxespad=0.0)
    a.set_xlim(-14.5, 15); a.set_ylim(-17.0, 17.5)
    a.set_title("(a) from above", loc="left", fontweight="bold")

    # ---- (b) where the beam sits on the mirror during a scan
    v = np.linspace(-P.SCAN_HALF_RANGE_DEG, P.SCAN_HALF_RANGE_DEG, 81)
    walk = np.array([D.beam_walk(x) for x in v])
    half = np.array([D.mirror_footprint_half_width(x, D.F_OBJ / D.N_OBJ) for x in v])
    b.fill_between(v, walk - half, walk + half, color=BLUE, alpha=0.22, lw=0)
    b.plot(v, walk, color=BLUE)
    for edge in (-P.MIRROR[0] / 2, P.MIRROR[0] / 2):
        b.axhline(edge, color=INK, lw=1.0)
    b.text(0, P.MIRROR[0] / 2 - 1.1, "edge of the mirror", ha="center", va="top", fontsize=8)
    b.text(-19, 1.6, "centre of\nthe beam", ha="left", va="bottom", fontsize=8, linespacing=1.1)
    b.text(0, -5.2, "6 mm beam", ha="center", va="center", fontsize=8)
    b.annotate("", xy=(20, P.MIRROR[0] / 2 * -1), xytext=(20, walk[-1] - half[-1]), arrowprops=dict(arrowstyle="<->", lw=0.6, color=GREY, shrinkA=0, shrinkB=0))
    b.text(19, -8.4, f"{G['margin_mm']['mirror_across']:.1f} mm", ha="right", va="center", fontsize=8, color=GREY)
    b.set_xlabel("view angle (degrees)"); b.set_ylabel("place on the mirror (mm)")
    b.set_xlim(-21, 21); b.set_ylim(-11.5, 11.5); b.set_xticks([-20, -10, 0, 10, 20])
    b.set_title("(b) on the mirror", loc="left", fontweight="bold")

    # ---- (c) the lines of sight on a flat wall 1 m away
    half_field = math.atan(X_END / D.S_IMG)
    for az in np.radians(np.arange(-20, 20.1, 2.5)):
        p0, p1 = D.wall_position(az, -half_field, D.S_OBJ), D.wall_position(az, half_field, D.S_OBJ)
        c.plot([p0[0], p1[0]], [p0[1], p1[1]], color=BLUE, lw=0.7)
    azs = np.radians(np.linspace(-20, 20, 61))
    for el in (-half_field, 0.0, half_field):
        pts = np.array([D.wall_position(x, el, D.S_OBJ) for x in azs])
        c.plot(pts[:, 0], pts[:, 1], color=GREY, lw=0.6)
    c.set_aspect("equal"); c.set_anchor("N")
    c.set_xlabel("across the wall (mm)"); c.set_ylabel("height (mm)")
    c.set_xticks([-300, 0, 300]); c.set_yticks([-150, 0, 150]); c.set_ylim(-190, 190); c.set_xlim(-400, 400)
    c.set_title("(c) on a wall at 1 m", loc="left", fontweight="bold")
    save(fig, "mirror")


# --------------------------------------------------------------------------
# Figure 3. The objective and the slit
# --------------------------------------------------------------------------
def fig_objective():
    fig, (a, b) = plt.subplots(1, 2, figsize=(WIDTH, 1.9), gridspec_kw=dict(wspace=0.08))
    # ---- (a) the slit seen through the centre of the lens (not to scale)
    bare(a)
    zs, zi, t, w = -10.0, 4.0, 2.4, 0.96
    a.plot([zs - 0.6, zi + 0.6], [0, 0], color=GREY, lw=0.5, ls=(0, (1, 2)))
    lens(a, 0, 2.6)
    a.plot([zs, zs], [-3, 3], color=LIGHT, lw=5, solid_capstyle="butt")
    a.plot([zs, zs], [-t / 2, t / 2], color=BLUE, lw=5, solid_capstyle="butt")
    a.plot([zi, zi], [-3, -w / 2], color=INK, lw=2.2); a.plot([zi, zi], [w / 2, 3], color=INK, lw=2.2)
    for sgn in (-1, 1):
        a.plot([zs, zi], [sgn * t / 2, -sgn * w / 2], color=BLUE, lw=0.8)
    dim(a, (zs, -3.8), (0, -3.8), "$s$", va="top", offset=(0, -0.15))
    dim(a, (0, -3.8), (zi, -3.8), "$s'$", va="top", offset=(0, -0.15))
    a.text(zs - 0.5, 0, "$T$", ha="right", va="center", color=BLUE)
    a.text(zi + 0.6, 0, "$w$", ha="left", va="center", bbox=dict(fc="white", ec="none", pad=0.6))
    a.text(zs, 3.4, "scene", ha="center", va="bottom", fontsize=8)
    a.text(zi, 3.4, "slit", ha="center", va="bottom", fontsize=8)
    a.text(0, 3.4, "objective", ha="center", va="bottom", fontsize=8)
    a.set_xlim(-11.8, 5.8); a.set_ylim(-5.2, 4.8)
    a.set_title("(a) what the slit lets through", loc="left", fontweight="bold")
    # ---- (b) a point that is not at the focus distance
    bare(b)
    z_slit, e, h = 8.0, 1.6, 2.0
    b.plot([-2.5, z_slit + 3.2], [0, 0], color=GREY, lw=0.5, ls=(0, (1, 2)))
    lens(b, 0, 2.6)
    b.plot([z_slit, z_slit], [-3, -0.12], color=INK, lw=2.2); b.plot([z_slit, z_slit], [0.12, 3], color=INK, lw=2.2)
    for sgn in (-1, 1):
        b.plot([-2.5, 0, z_slit], [sgn * h * 1.0, sgn * h, 0], color=INK, lw=0.8)
        b.plot([-2.5, 0, z_slit + e, z_slit + 2.6], [sgn * h * 0.9, sgn * h, 0, -sgn * h * 1.0 / (z_slit + e)], color=ORANGE, lw=0.8, ls=(0, (4, 2)))
    blur = h * e / (z_slit + e)
    b.plot([z_slit, z_slit], [-blur, blur], color=ORANGE, lw=3.0, solid_capstyle="butt")
    dim(b, (z_slit, -3.8), (z_slit + e, -3.8), "$e$", va="top", offset=(0, -0.15))
    b.plot([z_slit + e, z_slit + e], [-3.8, 0], color=GREY, lw=0.4)
    label(b, (z_slit - 0.1, blur), "blur $c$", (z_slit - 2.6, 2.6), fontsize=8)
    dim(b, (-0.9, -h), (-0.9, h), "$D$", ha="right", va="center", offset=(-0.2, 0), bbox=dict(fc="white", ec="none", pad=0.6))
    b.text(4.0, -3.3, "in focus", ha="center", va="center", fontsize=8)
    b.text(z_slit + 3.4, 1.4, "nearer\npoint", ha="left", va="center", fontsize=8, color=ORANGE, linespacing=1.1)
    b.text(z_slit, 3.4, "slit", ha="center", va="bottom", fontsize=8)
    b.set_xlim(-3.4, 14.2); b.set_ylim(-5.2, 4.8)
    b.set_title("(b) a point nearer than the focus distance", loc="left", fontweight="bold")
    save(fig, "objective")


# --------------------------------------------------------------------------
# Figure 4. The grating
# --------------------------------------------------------------------------
def fig_grating():
    fig, (a, b) = plt.subplots(1, 2, figsize=(WIDTH, 2.6), gridspec_kw=dict(wspace=0.05, width_ratios=[0.9, 1.25]))
    # ---- (a) two neighbouring grooves
    bare(a)
    al, be, d = math.radians(16), math.radians(38), 1.0
    A, B = np.array([0.0, d / 2]), np.array([0.0, -d / 2])
    ui, ud = np.array([math.cos(al), math.sin(al)]), np.array([math.cos(be), math.sin(be)])
    for y0, y1 in ((-1.25, -0.56), (-0.44, 0.44), (0.56, 1.25)):
        a.plot([0, 0], [y0, y1], color=INK, lw=3, solid_capstyle="butt")
    for pt in (A, B):
        s0, s1 = pt - 1.7 * ui, pt + 1.9 * ud
        a.plot([s0[0], pt[0], s1[0]], [s0[1], pt[1], s1[1]], color=INK, lw=0.9)
    foot_in = A - (d * math.sin(al)) * ui            # the point on A's ray level with B on the incoming wave front
    foot_out = B + (d * math.sin(be)) * ud           # the point on B's ray level with A on the outgoing wave front
    a.plot([B[0], foot_in[0]], [B[1], foot_in[1]], color=GREY, lw=0.6, ls=(0, (3, 2)))
    a.plot([A[0], foot_out[0]], [A[1], foot_out[1]], color=GREY, lw=0.6, ls=(0, (3, 2)))
    a.plot([foot_in[0], A[0]], [foot_in[1], A[1]], color=ORANGE, lw=3, solid_capstyle="butt")
    a.plot([B[0], foot_out[0]], [B[1], foot_out[1]], color=BLUE, lw=3, solid_capstyle="butt")
    a.text(foot_in[0] / 2 - 0.02, (foot_in[1] + A[1]) / 2 + 0.11, r"$d\sin\alpha$", color=ORANGE, ha="right", va="bottom")
    a.text(foot_out[0] / 2 + 0.2, (foot_out[1] + B[1]) / 2 - 0.3, r"$d\sin\beta$", color=BLUE, ha="left", va="top")
    a.plot([-1.7, 2.0], [-d / 2, -d / 2], color=GREY, lw=0.4, ls=(0, (1, 2)))
    a.add_patch(Arc(tuple(B), 1.5, 1.5, theta1=180, theta2=180 + math.degrees(al), color=GREY, lw=0.6))
    a.text(-0.9, -0.63, r"$\alpha$", color=GREY, ha="center", va="center")
    a.add_patch(Arc(tuple(B), 1.7, 1.7, theta1=0, theta2=math.degrees(be), color=GREY, lw=0.6))
    a.text(0.98, -0.2, r"$\beta$", color=GREY, ha="center", va="center")
    dim(a, (0.13, -d / 2), (0.13, d / 2), "$d$", ha="left", va="center", offset=(0.05, 0.0))
    a.text(-1.75, 1.45, "dashed: wave fronts", color=GREY, fontsize=8, ha="left")
    a.text(0.27, 0.47, "A", ha="center", va="center", fontsize=8); a.text(0.07, -0.57, "B", ha="left", va="top", fontsize=8)
    a.set_xlim(-1.8, 2.2); a.set_ylim(-1.45, 1.75)
    a.set_title("(a) two neighbouring grooves", loc="left", fontweight="bold")

    # ---- (b) the directions the light leaves in (y drawn downward, as in figure 1)
    bare(b)
    L = 14.0

    def ray(beta, length, **kw):
        b.plot([0, length * math.cos(beta)], [0, -length * math.sin(beta)], **kw)

    b.add_patch(Polygon([(0, 0)] + [(L * 0.93 * math.cos(x), -L * 0.93 * math.sin(x)) for x in np.linspace(D.THETA - PSI_MAX, D.THETA + PSI_MAX, 20)],
                        closed=True, fc="#e9e9e9", ec="none"))
    b.plot([0, 0], [-2.2, 2.2], color=INK, lw=2.2, ls=(0, (0.6, 0.6)))
    b.plot([-6.5, 0], [0, 0], color=GREY, lw=0.9)
    ray(0.0, L, color=GREY, lw=0.7, ls=(0, (4, 3)))
    b.text(L + 0.2, 0, "$m=0$, every wavelength", va="center", ha="left", fontsize=8, color=GREY)
    for lam, col, _ in THREE:
        beta = D.diffraction_angle(lam)
        ray(beta, L, color=col, lw=1.1)
        b.text((L + 0.25) * math.cos(beta), -(L + 0.25) * math.sin(beta), f"$m=1$: {lam:.0f} nm, ${math.degrees(beta):.1f}^\\circ$",
               color=col, va="center", ha="left", fontsize=8)
    two = D.diffraction_angle(LAM_LO, m=2)
    ray(two, L, color=BLUE, lw=0.9, ls=(0, (2, 2)))
    b.text((L + 0.25) * math.cos(two), -(L + 0.25) * math.sin(two) - 1.15, f"$m=2$: {LAM_LO:.0f} nm, ${math.degrees(two):.1f}^\\circ$",
           color=BLUE, va="center", ha="left", fontsize=8)
    b.text(7.0 * math.cos(D.THETA) - 1.6, -7.0 * math.sin(D.THETA) - 2.3, "what the\nsensor sees", ha="center", va="top", fontsize=8, linespacing=1.1, color=GREY)
    b.text(-6.5, -0.4, "from the\ncollimator", ha="left", va="top", fontsize=8, color=GREY, linespacing=1.1)
    b.text(0, 2.5, "grating", ha="center", va="bottom", fontsize=8)
    b.set_xlim(-6.8, 24.5); b.set_ylim(-9.4, 3.4)
    b.set_title("(b) where the light goes in this design", loc="left", fontweight="bold")
    save(fig, "grating")


# --------------------------------------------------------------------------
# Figure 5. The wavelength scale
# --------------------------------------------------------------------------
def fig_wavelength():
    fig, (a, b) = plt.subplots(1, 2, figsize=(WIDTH, 2.35), gridspec_kw=dict(wspace=0.33))
    p = np.linspace(-P.SENSOR_PX_DISP / 2, P.SENSOR_PX_DISP / 2, 321)
    lam = np.array([D.wavelength_at(x * D.PIX) for x in p])
    c1, c2, c3 = D.wavelength_series()
    a.plot(p, D.LAM_C + c1 * p, color=GREY, lw=0.8, ls=(0, (4, 2)), label="straight line")
    a.plot(p, lam, color=BLUE, label="exact")
    a.set_xlabel("pixels from the centre of the sensor, $p$"); a.set_ylabel("wavelength (nm)")
    a.set_xticks([-640, -320, 0, 320, 640]); a.grid(True)
    a.legend(loc="upper left", handlelength=1.8)
    a.set_title("(a) wavelength of each column", loc="left", fontweight="bold")
    b.axhline(0, color=GREY, lw=0.6)
    b.plot(p, lam - (D.LAM_C + c1 * p), color=BLUE, label="exact")
    b.plot(p, c2 * p ** 2, color=ORANGE, lw=1.1, ls=(0, (4, 2)), label="$c_2p^2$ alone")
    b.plot(p[::16], (c2 * p ** 2 + c3 * p ** 3)[::16], ls="none", marker="o", ms=3.2, mfc="white", mec=INK, mew=0.7, label="$c_2p^2+c_3p^3$")
    b.set_xlabel("pixels from the centre of the sensor, $p$"); b.set_ylabel("distance from the straight line (nm)")
    b.set_xticks([-640, -320, 0, 320, 640]); b.grid(True)
    b.legend(loc="lower center", handlelength=1.8)
    b.set_title("(b) how far from a straight line", loc="left", fontweight="bold")
    save(fig, "wavelength")


# --------------------------------------------------------------------------
# Figure 6. Where each order lands in the plane of the sensor
# --------------------------------------------------------------------------
def fig_orders():
    fig, ax = plt.subplots(figsize=(WIDTH, 2.15))

    def where(lam, m):
        s_ = m * lam / D.D_NM
        return None if abs(s_) >= 1 else D.F_CAM * math.tan(math.asin(s_) - D.THETA)

    ax.axvspan(-HALF_W, HALF_W, color="#e9e9e9", lw=0)
    ax.text(0, 2.62, "sensor", ha="center", va="center", fontsize=8)
    rows = {1: 1.0, 2: 2.0}
    for m, y in rows.items():
        lams = np.arange(380, 1101, 1.0)
        pos = np.array([where(x, m) if where(x, m) is not None else np.nan for x in lams])
        passed = np.array([D.filter_transmission(x) for x in lams])
        ok = np.isfinite(pos) & (pos < 6.2)
        ax.plot(pos[ok], np.full(ok.sum(), y), color=LIGHT, lw=5, solid_capstyle="butt")
        strong = ok & (passed > 0.05)
        ax.plot(pos[strong], np.full(strong.sum(), y), color=BLUE if m == 1 else ORANGE, lw=5, solid_capstyle="butt")
        ticks = (500, 600, 700, 800, 900, 1000) if m == 1 else (400, 450, 500, 550)
        for t in ticks:
            x = where(t, m)
            if x is not None and x < 6.2:
                ax.plot([x, x], [y - 0.17, y + 0.17], color="white", lw=0.9)
                ax.text(x, y - 0.3, f"{t}", ha="center", va="top", fontsize=7.5)
    ax.plot([where(0, 0)], [0.0], marker="o", ms=6, color=INK)
    ax.text(where(0, 0) + 0.25, 0.0, "every wavelength at one spot", ha="left", va="center", fontsize=8)
    edge = where(2 * P.FILTER_LEAK_NM, 1)
    ax.annotate(f"second order of {P.FILTER_LEAK_NM:.0f} nm\nlands where {2 * P.FILTER_LEAK_NM:.0f} nm would",
                xy=(edge, 2.12), xytext=(3.6, 2.75), ha="left", va="center", fontsize=8, linespacing=1.1,
                arrowprops=dict(arrowstyle="-", lw=0.5, color=GREY))
    ax.set_yticks([0, 1, 2]); ax.set_yticklabels(["$m=0$", "$m=1$", "$m=2$"])
    ax.set_ylim(-0.55, 3.05); ax.set_xlim(-7.2, 6.4)
    ax.set_xlabel("position $Y$ in the plane of the sensor (mm from its centre)")
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.text(-7.2, 2.95, "numbers under the bars: wavelength in nm\ncoloured: passed by the filter\ngrey: blocked by it", ha="left", va="top", fontsize=7.5, color=GREY, linespacing=1.15)
    save(fig, "orders")


# --------------------------------------------------------------------------
# Figure 7. The slit's image and what a spectral line looks like
# --------------------------------------------------------------------------
def fig_lineshape():
    fig, (a, b) = plt.subplots(1, 2, figsize=(WIDTH, 2.3), gridspec_kw=dict(wspace=0.3))
    lam = np.linspace(LAM_LO, LAM_HI, 200)
    width_px = np.array([D.slit_image_width(x) / D.PIX for x in lam])
    nm_px = np.array([D.PIX / D.linear_dispersion(x) for x in lam])
    a.plot(lam, width_px / width_px[100], color=BLUE, label="width of the slit's image, in pixels")
    a.plot(lam, nm_px / nm_px[100], color=ORANGE, ls=(0, (4, 2)), label="nm per pixel")
    a.plot(lam, width_px * nm_px / (width_px[100] * nm_px[100]), color=INK, lw=1.0, label="their product: the band in nm")
    a.set_xlabel("wavelength (nm)"); a.set_ylabel("relative to the centre of the sensor")
    a.set_ylim(0.9, 1.2); a.grid(True)
    a.legend(loc="upper left", handlelength=1.8)
    a.set_title("(a) across the spectrum", loc="left", fontweight="bold")

    # what one sharp line, and two close ones, look like along a row of pixels
    def profile(centres_nm, lam0):
        w = D.slit_image_width(lam0) / D.PIX                      # pixels
        scale = D.PIX / D.linear_dispersion(lam0)                 # nm per pixel
        x = np.linspace(-16, 16, 3201)                            # pixels
        y = np.zeros_like(x)
        for c in centres_nm:
            y += (np.abs(x - (c - lam0) / scale) <= w / 2).astype(float)
        k = np.ones(int(round(1.0 / (x[1] - x[0]))))              # one pixel wide
        return x, np.convolve(y, k / k.size, mode="same"), w

    x, y, w = profile([546.07], 546.07)
    b.plot(x, y, color=BLUE, label="one line (546.07 nm)")
    x2, y2, w2 = profile([576.96, 579.07], 578.015)
    b.plot(x2, y2 / 2, color=ORANGE, ls=(0, (4, 2)), label="two lines 2.1 nm apart\n(576.96 and 579.07 nm)")
    b.annotate("", xy=(-w / 2, 0.2), xytext=(w / 2, 0.2), arrowprops=dict(arrowstyle="<->", lw=0.6, color=GREY, shrinkA=0, shrinkB=0))
    b.text(0, 0.24, f"{w:.0f} pixels\n= {D.bandpass():.0f} nm", ha="center", va="bottom", fontsize=8, color=GREY, linespacing=1.1)
    b.set_xlabel("pixels along the spectrum"); b.set_ylabel("signal (each curve's own scale)")
    b.set_ylim(0, 1.62); b.set_xlim(-16, 16); b.set_yticks([0, 0.5, 1.0])
    b.legend(loc="upper left", handlelength=1.8)
    b.set_title("(b) the shape of a spectral line", loc="left", fontweight="bold")
    save(fig, "lineshape")


# --------------------------------------------------------------------------
# Figure 8. Smile and keystone
# --------------------------------------------------------------------------
def fig_smile():
    S = results(f"summary_{P.GRATING_LPMM}.json")
    fig, (a, b) = plt.subplots(1, 2, figsize=(WIDTH, 2.6), gridspec_kw=dict(wspace=0.33))
    ramp = ("#84b9f3", "#519ced", "#257de0", "#1b64be", "#0e3d7e")
    probes = [S["usable_band_nm"][0] + 10, 600.0, D.LAM_C, 850.0, S["usable_band_nm"][1] - 10]
    xs = np.linspace(-X_END, X_END, 81)
    for lam, col, (key, ray) in zip(probes, ramp, S["smile_px_at_slit_end"].items()):
        rows = np.array([D.sensor_position(x, 0.0, lam)[0] / D.PIX for x in xs])
        shift = np.array([D.smile_px(lam, x) for x in xs])
        a.plot(shift, rows, color=col)
        a.plot([ray, ray], [rows[0], rows[-1]], ls="none", marker="o", ms=4, mfc="white", mec=INK, mew=0.8)
        a.plot([], [], color=col, label=f"{lam:.0f} nm")
    a.plot([], [], ls="none", marker="o", ms=4, mfc="white", mec=INK, mew=0.8, label="ray trace")
    a.legend(loc="center right", handlelength=1.6, title="closed form:", title_fontsize=8, alignment="left")
    a.set_xlabel("shift along the spectrum (pixels)"); a.set_ylabel("rows from the centre of the sensor")
    a.set_ylim(-470, 470); a.set_xlim(-0.6, 9.8); a.set_yticks([-400, -200, 0, 200, 400]); a.grid(True)
    a.set_title("(a) smile: a spectral line is curved", loc="left", fontweight="bold")

    lam = np.linspace(LAM_LO, LAM_HI, 120)
    extra = np.array([abs(D.sensor_position(X_END, 0.0, x)[0]) / D.PIX - P.SENSOR_PX_SLIT / 2 for x in lam])
    b.plot(lam, extra, color=BLUE, label="closed form")
    b.plot(probes, [v - P.SENSOR_PX_SLIT / 2 for v in S["keystone_px_at_slit_end"].values()], ls="none", marker="o", ms=4,
           mfc="white", mec=INK, mew=0.8, label="ray trace")
    b.set_xlabel("wavelength (nm)"); b.set_ylabel("rows beyond 400")
    b.set_ylim(-0.2, 3.4); b.grid(True); b.legend(loc="upper center", handlelength=1.6)
    b.set_title("(b) keystone: where the slit's end lands", loc="left", fontweight="bold")
    save(fig, "smile")


# --------------------------------------------------------------------------
# Figure 9. Pupils: chief rays and footprints for the two candidate objectives
# --------------------------------------------------------------------------
def fig_pupils():
    fig = plt.figure(figsize=(WIDTH, 4.3))
    gs = fig.add_gridspec(2, 2, width_ratios=[2.3, 1.0], wspace=0.04, hspace=0.3, bottom=0.11)
    z_cam = D.Z_GRATING + D.ARM_PUPIL
    x = X_END
    stretch = 2.2                                               # heights are drawn this much larger than lengths
    for row, (name, title) in enumerate((("CIL122", "12 mm lens as the objective (the design)"),
                                        ("CIL161", "16 mm lens as the objective"))):
        p = D.exit_pupil_distance(name)
        a = fig.add_subplot(gs[row, 0])
        a.set_aspect(stretch); a.axis("off")
        z_end = 112.0
        a.plot([-12, z_end], [0, 0], color=GREY, lw=0.5, ls=(0, (1, 2)))
        centre_col = x * (1 + D.F_COL / p)                      # chief ray at the collimator
        r_beam = D.F_COL / D.N_OBJ / 2
        slope = -x / D.F_COL
        # the whole f/2 beam of the objective from the end of the slit
        top = [centre_col + r_beam, centre_col + r_beam + slope * (z_end - D.F_COL)]
        bot = [centre_col - r_beam, centre_col - r_beam + slope * (z_end - D.F_COL)]
        a.add_patch(Polygon([(0, x), (D.F_COL, top[0]), (z_end, top[1]), (z_end, bot[1]), (D.F_COL, bot[0])], closed=True, fc="#e3e3e3", ec="none"))
        # the part of it that every opening lets pass
        lo_, hi_ = centre_col - r_beam, centre_col + r_beam
        for _, z, r in D.APERTURES:
            lo_ = max(lo_, -r - slope * (z - D.F_COL)); hi_ = min(hi_, r - slope * (z - D.F_COL))
        lo_ = max(lo_, -D.D_STOP / 2 - slope * (z_cam - D.F_COL)); hi_ = min(hi_, D.D_STOP / 2 - slope * (z_cam - D.F_COL))
        a.add_patch(Polygon([(0, x), (D.F_COL, hi_), (z_cam, hi_ + slope * (z_cam - D.F_COL)), (z_cam, lo_ + slope * (z_cam - D.F_COL)), (D.F_COL, lo_)],
                            closed=True, fc=BLUE, alpha=0.4, ec="none"))
        # the chief ray: through the middle of the objective's beam
        a.plot([-12, 0, D.F_COL, z_end], [x * (1 - 12 / p), x, centre_col, centre_col + slope * (z_end - D.F_COL)], color=INK, lw=1.0)
        zi = D.pupil_image_z(p)
        a.plot([zi], [0], marker="o", ms=4, color=INK)
        a.annotate(f"the chief ray crosses the axis\n{zi:.0f} mm from the slit", xy=(zi, 0.25), xytext=(zi + 8 if row == 0 else zi - 4, 5.2 if row == 0 else 6.6), ha="left" if row == 0 else "center", va="bottom",
                   fontsize=7.5, linespacing=1.1, arrowprops=dict(arrowstyle="-", lw=0.5, color=GREY))
        lens(a, D.F_COL, 6.25); lens(a, z_cam, 3.9)
        for _, z, r in D.APERTURES[1:]:
            a.plot([z, z], [r, r + 1.4], color=INK, lw=1.1); a.plot([z, z], [-r, -r - 1.4], color=INK, lw=1.1)
        a.plot([0, 0], [-5.5, x - 0.25], color=INK, lw=1.6); a.plot([0, 0], [x + 0.25, 7.5], color=INK, lw=1.6)
        a.text(-1.5, x + 1.2, "end of\nthe line", ha="right", va="bottom", fontsize=7.5, linespacing=1.1)
        a.text(z_cam, -4.6, "camera\nlens", ha="center", va="top", fontsize=7.5, linespacing=1.1)
        a.text(D.F_COL - 1, -6.9, "collimator", ha="right", va="top", fontsize=7.5)
        a.text(38.5, 8.0, "holes in the wall", ha="center", va="bottom", fontsize=7.5)
        a.text(-2, -6.0, "slit", ha="right", va="top", fontsize=7.5)
        a.set_xlim(-13, 113); a.set_ylim(-10.5, 10.5)
        a.set_title(f"({'ab'[row]}) {title}", loc="left", fontweight="bold")

        # footprints in the plane of the grating: across the page is y (the spectrum's direction), up is x (along the slit)
        b = fig.add_subplot(gs[row, 1]); bare(b)
        fps = {n: (cx, cy, rx, ry) for n, cx, cy, rx, ry in D.footprints(x, D.LAM_C, name)}
        g = np.linspace(-9.5, 13.0, 600)
        gx, gy = np.meshgrid(g, g)
        keep = np.ones_like(gx, dtype=bool)
        for cx, cy, rx, ry in fps.values():
            keep &= ((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2 <= 1.0
        cam = fps["camera lens"]
        in_cam = ((gx - cam[0]) / cam[2]) ** 2 + ((gy - cam[1]) / cam[3]) ** 2 <= 1.0
        b.contourf(gy, gx, in_cam.astype(float), levels=[0.5, 1.5], colors=[LIGHT])
        b.contourf(gy, gx, keep.astype(float), levels=[0.5, 1.5], colors=[BLUE], alpha=0.55)
        for n, col, ls in (("collimator", INK, "-"), ("baffle", GREY, (0, (3, 2))), ("objective", ORANGE, "-"), ("camera lens", BLUE, "-")):
            cx, cy, rx, ry = fps[n]
            b.add_patch(Ellipse((cy, cx), 2 * ry, 2 * rx, fc="none", ec=col, lw=1.0, ls=ls))
        b.plot([0], [0], marker="+", color=INK, ms=5, mew=0.7)
        b.set_xlim(-10.5, 10.5); b.set_ylim(-11.5, 13.0)
        share = keep.sum() / in_cam.sum()
        b.text(0, -8.2, f"{100 * share:.0f}% of the camera lens's\nopening gets light", ha="center", va="top", fontsize=7.5, linespacing=1.1)
        if row == 1:
            from matplotlib.lines import Line2D
            from matplotlib.patches import Patch
            h = [Patch(fc="#e3e3e3", ec="none", label="the objective's whole beam"), Patch(fc=BLUE, alpha=0.45, ec="none", label="the part that reaches the sensor"),
                 Line2D([], [], color=INK, lw=1.0, label="collimator"), Line2D([], [], color=GREY, lw=1.0, ls=(0, (3, 2)), label="hole in the wall"),
                 Line2D([], [], color=ORANGE, lw=1.0, label="objective's beam"), Line2D([], [], color=BLUE, lw=1.0, label="camera lens")]
            fig.legend(handles=h, loc="lower center", ncol=3, fontsize=7.5, handlelength=1.6, columnspacing=1.6, bbox_to_anchor=(0.5, 0.0))
    save(fig, "pupils")


# --------------------------------------------------------------------------
# Figure 10. Light along the slit
# --------------------------------------------------------------------------
def fig_slitlight():
    S = results(f"summary_{P.GRATING_LPMM}.json")
    fig, axes = plt.subplots(1, 2, figsize=(WIDTH, 2.4), sharey=True, gridspec_kw=dict(wspace=0.08))
    probes = [S["usable_band_nm"][0] + 10, D.LAM_C, S["usable_band_nm"][1] - 10]
    xs = np.linspace(0, X_END, 21)
    for ax, (name, title) in zip(axes, (("CIL122", "(a) 12 mm lens as the objective"), ("CIL161", "(b) 16 mm lens as the objective"))):
        ref = D.throughput(0.0, D.LAM_C, name)
        for lam, (col, ls, mk) in zip(probes, ((BLUE, (0, (4, 2)), "s"), (INK, "-", "o"), (RED, (0, (1, 1.5)), "^"))):
            ax.plot(xs, [D.throughput(x, lam, name, n=300) / ref for x in xs], color=col, ls=ls)
            ray = S["throughput"][name]["relative"][str(round(lam))]
            ax.plot(np.linspace(0, X_END, 6), ray, ls="none", marker=mk, ms=4, mfc="white", mec=col, mew=0.9)
        ax.set_xlabel("distance from the slit's centre (mm)")
        ax.set_ylim(0.6, 1.12); ax.grid(True)
        ax.set_title(title, loc="left", fontweight="bold")
    axes[0].set_ylabel("light reaching the sensor\n(centre of slit, 740 nm = 1)")
    from matplotlib.lines import Line2D
    h = [Line2D([], [], color=BLUE, ls=(0, (4, 2)), marker="s", ms=4, mfc="white", mec=BLUE, label=f"{probes[0]:.0f} nm"),
         Line2D([], [], color=INK, ls="-", marker="o", ms=4, mfc="white", mec=INK, label=f"{probes[1]:.0f} nm"),
         Line2D([], [], color=RED, ls=(0, (1, 1.5)), marker="^", ms=4, mfc="white", mec=RED, label=f"{probes[2]:.0f} nm")]
    axes[0].legend(handles=h, loc="lower left", title="lines: this paper's model\nmarkers: ray trace", title_fontsize=8, handlelength=2.6)
    save(fig, "slitlight")


# --------------------------------------------------------------------------
# Figure 11. The light budget
# --------------------------------------------------------------------------
def fig_light():
    B = results("light_budget.json")
    fig, (a, b) = plt.subplots(1, 2, figsize=(WIDTH, 2.35), gridspec_kw=dict(wspace=0.3))
    lam = np.linspace(LAM_LO, LAM_HI, 200)
    photons = np.array([D.LB.blackbody_fraction_per_nm(x, D.LB.LAMP_TEMP_K) * x for x in lam])
    a.plot(lam, photons / photons.max(), color=ORANGE, ls=(0, (4, 2)), label="lamp: photons per nm, relative")
    a.plot(lam, [D.sensor_qe(x) for x in lam], color=BLUE, label="sensor: electrons per photon")
    a.plot(lam, [D.filter_transmission(x) for x in lam], color=INK, lw=1.0, ls=(0, (1, 1.5)), label="filter: share passed")
    a.set_xlabel("wavelength (nm)"); a.set_ylabel("fraction"); a.set_ylim(0, 1.45); a.set_yticks([0, 0.25, 0.5, 0.75, 1.0]); a.grid(True)
    a.legend(loc="upper left", handlelength=1.8)
    a.set_title("(a) what changes with wavelength", loc="left", fontweight="bold")
    lam2 = np.linspace(520, 950, 120)
    el = []
    for x in lam2:
        c = D.light_chain(x)
        el.append(c["photons"] * D.sensor_qe(x))
    b.plot(lam2, el, color=BLUE)
    keys = [float(k) for k in B["by_wavelength_nm"]]
    b.plot(keys, [r["electrons_per_pixel"] for r in B["by_wavelength_nm"].values()], ls="none", marker="o", ms=4, mfc="white", mec=INK, mew=0.8)
    for k, r in B["by_wavelength_nm"].items():
        b.text(float(k), r["electrons_per_pixel"] + 2.0, f"{r['electrons_per_pixel']:.0f}", ha="center", va="bottom", fontsize=7.5)
    b.set_xlabel("wavelength (nm)"); b.set_ylabel(f"electrons per pixel in {D.LB.EXPOSURE_S * 1e3:.0f} ms")
    b.set_ylim(0, 40); b.set_xlim(LAM_LO - 5, LAM_HI + 5); b.grid(True)
    b.set_title("(b) the signal", loc="left", fontweight="bold")
    save(fig, "light")


# --------------------------------------------------------------------------
# Figure 12. Second-order light
# --------------------------------------------------------------------------
def fig_second():
    fig, (a, b) = plt.subplots(1, 2, figsize=(WIDTH, 2.4), gridspec_kw=dict(wspace=0.33))
    lam = np.linspace(470, 520, 201)
    a.semilogy(lam, [100 * D.filter_transmission(x) for x in lam], color=BLUE, label="curve used here")
    pts = sorted(P.FILTER_INTERNAL_T.items())
    a.semilogy([q[0] for q in pts], [100 * q[1] * P.FILTER_SURFACES_T for q in pts], ls="none", marker="o", ms=4, mfc="white", mec=INK, mew=0.8, label="data sheet")
    a.set_xlabel("wavelength (nm)"); a.set_ylabel("light passed (%)")
    a.set_ylim(5e-4, 200); a.grid(True, which="major"); a.legend(loc="lower right", handlelength=1.8)
    a.set_title("(a) the edge of the filter", loc="left", fontweight="bold")

    lam1 = np.linspace(945, 995, 201)
    b.axvspan(945, LAM_HI, color="#e9e9e9", lw=0)
    b.text(946, 60, "on the\nsensor", ha="left", va="center", fontsize=8, linespacing=1.1)
    tol = P.FILTER_EDGE_TOL_NM
    for shift, col, ls, name in ((-tol, ORANGE, (0, (4, 2)), f"{P.FILTER_CUT_ON_NM - tol:.0f} nm"), (0.0, BLUE, "-", f"{P.FILTER_CUT_ON_NM:.0f} nm"),
                                 (tol, AQUA, (0, (1, 1.5)), f"{P.FILTER_CUT_ON_NM + tol:.0f} nm")):
        b.semilogy(lam1, [100 * D.second_order_share(x, shift) for x in lam1], color=col, ls=ls, label=name)
    b.axhline(1.0, color=GREY, lw=0.6)
    b.text(994.5, 1.15, "1%", ha="right", va="bottom", fontsize=8, color=GREY)
    b.set_xlabel("wavelength the column is read as (nm)"); b.set_ylabel("second-order light (% of the signal)")
    b.set_ylim(3e-4, 200); b.set_xlim(945, 995); b.grid(True, which="major")
    b.legend(loc="lower right", handlelength=2.2, title="filter's edge at", title_fontsize=8, alignment="left")
    b.set_title("(b) how much gets into the red end", loc="left", fontweight="bold")
    save(fig, "second")


FIGURES = {"train": fig_train, "mirror": fig_mirror, "objective": fig_objective, "grating": fig_grating,
           "wavelength": fig_wavelength, "orders": fig_orders, "lineshape": fig_lineshape, "smile": fig_smile,
           "pupils": fig_pupils, "slitlight": fig_slitlight, "light": fig_light, "second": fig_second}


def main():
    names = sys.argv[1:] or list(FIGURES)
    for n in names:
        if n not in FIGURES:
            raise SystemExit(f"no figure called {n}. There are: {', '.join(FIGURES)}")
        FIGURES[n]()


if __name__ == "__main__":
    main()
