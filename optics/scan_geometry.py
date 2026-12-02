"""Does the scan mirror and its window pass the whole beam at every scan angle?

Run it from the repo root:

    python optics/scan_geometry.py

It follows the beam backwards from the objective's entrance pupil to the
mirror and out through the window, for every view angle in the scan range and
every position along the slit, and reports how much room is left on the
mirror and in the window. It writes optics/results/scan_geometry.json and a
top-view figure.

The mirror's face is 7.1 mm from the motor shaft (the clamp from the previous
build), so the mirror also moves sideways a little as it turns. This script
includes that.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import parameters as P  # noqa: E402

RESULTS = Path(__file__).resolve().parent / "results"


def mirror_frame(view_deg):
    """Mirror face for a view angle (0 = straight out of the front).
    Returns (a point on the face, its normal, the in-face direction across the shaft)."""
    a = math.radians(45.0 + view_deg / 2.0)          # the mirror turns half the view angle
    n = np.array([math.cos(a), math.sin(a), 0.0])
    t = np.array([-math.sin(a), math.cos(a), 0.0])
    shaft = np.array([P.SHAFT_X, P.SHAFT_Y, 0.0])
    return shaft + P.MIRROR_FACE_OFFSET * n, n, t


def trace(view_deg, n_pupil=24, n_field=9):
    """Rays leaving the entrance pupil toward the mirror (the reverse of the
    light). Returns their hits on the mirror and at both faces of the front wall."""
    pupil_x = P.X_OBJ_FRONT + P.OBJ_EP_DEPTH
    r_pupil = P.OBJ_F / P.OBJ_FNUM / 2
    half_field = math.atan((P.SENSOR_H / 2 * P.COLL_F / P.CAM_F) / P.OBJ_F)     # along the slit
    c, n, t = mirror_frame(view_deg)
    hits, wall_in, wall_out = [], [], []
    for phi in np.linspace(0, 2 * math.pi, n_pupil, endpoint=False):
        p0 = np.array([pupil_x, r_pupil * math.cos(phi), r_pupil * math.sin(phi)])
        for f in np.linspace(-half_field, half_field, n_field):
            d = np.array([-math.cos(f), 0.0, math.sin(f)])
            s = np.dot(c - p0, n) / np.dot(d, n)
            h = p0 + s * d
            r = d - 2 * np.dot(d, n) * n                    # reflected: heading out to the scene
            hits.append([np.dot(h - c, t), h[2], *h])
            for y, store in ((P.Y_FENCE, wall_in), (P.Y_FENCE + P.WALL_T, wall_out)):
                k = (y - h[1]) / r[1]
                store.append(h + k * r)
    return np.array(hits), np.array(wall_in), np.array(wall_out)


def analyse():
    views = np.linspace(-P.SCAN_HALF_RANGE_DEG, P.SCAN_HALF_RANGE_DEG, 41)
    mw, mh = P.MIRROR[0] / 2, P.MIRROR[1] / 2
    wx0, wx1 = P.X_MIRROR - P.WINDOW[0] / 2, P.X_MIRROR + P.WINDOW[0] / 2
    wz = P.WINDOW[1] / 2
    worst = dict(mirror_across=1e9, mirror_along=1e9, window_x=1e9, window_z=1e9)
    walk = []
    for v in views:
        hits, w_in, w_out = trace(float(v))
        worst["mirror_across"] = min(worst["mirror_across"], mw - np.abs(hits[:, 0]).max())
        worst["mirror_along"] = min(worst["mirror_along"], mh - np.abs(hits[:, 1]).max())
        for w in (w_in, w_out):
            worst["window_x"] = min(worst["window_x"], (w[:, 0] - wx0).min(), (wx1 - w[:, 0]).min())
            worst["window_z"] = min(worst["window_z"], wz - np.abs(w[:, 2]).max())
        walk.append(float(hits[:, 0].mean()))
    step = P.MOTOR_STEP_DEG / P.MICROSTEPS
    out = dict(
        scan_half_range_deg=P.SCAN_HALF_RANGE_DEG,
        mirror_turn_half_range_deg=P.SCAN_HALF_RANGE_DEG / 2,
        margin_mm={k: round(float(x), 2) for k, x in worst.items()},
        beam_walk_on_mirror_mm=[round(min(walk), 2), round(max(walk), 2)],
        view_step_per_microstep_deg=2 * step,
        microsteps_for_full_scan=int(round(2 * P.SCAN_HALF_RANGE_DEG / (2 * step))),
        microsteps_per_line=P.SCAN_LINE_STEP,
        lines_for_full_scan=int(round(2 * P.SCAN_HALF_RANGE_DEG / (2 * step * P.SCAN_LINE_STEP))),
        hall_sensor_at_mirror_deg=P.HOME_DEG,
        hall_sensor_at_microsteps=int(round(P.HOME_DEG / step)),
        note="margins are the smallest gap between the beam edge and the edge of the part, over all "
             "view angles and all positions along the slit; negative would mean clipping. Angles are "
             "counter-clockwise seen from above, from the mirror's 45 degree working angle",
    )
    return out


def figure(out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Rectangle

    fig, ax = plt.subplots(figsize=(7.2, 5.6), dpi=150)
    yo = P.Y_FENCE + P.WALL_T
    # walls of the scan chamber (top view)
    ax.add_patch(Rectangle((P.X_CHAMBER - P.WALL_T, P.Y_BACK - P.WALL_T), P.X_PARTITION - P.X_CHAMBER + 2 * P.WALL_T,
                           yo - P.Y_BACK + P.WALL_T, fc="#c7ccd1", ec="k", lw=0.8))
    ax.add_patch(Rectangle((P.X_CHAMBER, P.Y_BACK), P.X_PARTITION - P.X_CHAMBER, P.Y_FENCE - P.Y_BACK, fc="white", ec="k", lw=0.8))
    ax.add_patch(Rectangle((P.X_MIRROR - P.WINDOW[0] / 2, P.Y_FENCE), P.WINDOW[0], P.WALL_T, fc="white", ec="none"))
    ax.add_patch(Rectangle((P.X_OBJ_FRONT, -P.OBJ_HEAD_D / 2), P.X_PARTITION - P.X_OBJ_FRONT + P.WALL_T, P.OBJ_HEAD_D, fc="#2b2b2b"))
    ax.add_patch(Circle((P.SHAFT_X, P.SHAFT_Y), P.ROTOR_SWING_R, fc="none", ec="0.6", ls="--", lw=0.8))
    ax.plot(P.SHAFT_X, P.SHAFT_Y, "k+", ms=8)
    for v, col in ((-P.SCAN_HALF_RANGE_DEG, "#1565c0"), (0.0, "#2e7d32"), (P.SCAN_HALF_RANGE_DEG, "#b71c1c")):
        c, n, t = mirror_frame(v)
        a, b = c - P.MIRROR[0] / 2 * t, c + P.MIRROR[0] / 2 * t
        ax.plot([a[0], b[0]], [a[1], b[1]], color=col, lw=3, solid_capstyle="butt")
        pupil_x = P.X_OBJ_FRONT + P.OBJ_EP_DEPTH
        for off in (-3.0, 0.0, 3.0):
            p0 = np.array([pupil_x, off, 0.0])
            d = np.array([-1.0, 0.0, 0.0])
            s = np.dot(c - p0, n) / np.dot(d, n)
            h = p0 + s * d
            r = d - 2 * np.dot(d, n) * n
            e = h + 45.0 * r
            ax.plot([p0[0], h[0], e[0]], [p0[1], h[1], e[1]], color=col, lw=0.8)
        ax.plot([], [], color=col, lw=3, label=f"view {v:+.0f}°  (mirror {v / 2:+.0f}°)")
    ax.text(P.SHAFT_X - 1, P.SHAFT_Y - 3.5, "motor\nshaft", ha="center", va="top", fontsize=8)
    ax.text(P.X_OBJ_FRONT + 3, -P.OBJ_HEAD_D / 2 - 1.5, "objective", ha="center", va="top", fontsize=8)
    ax.text(P.X_MIRROR, yo + 1.5, "scan window (front)", ha="center", fontsize=8)
    ax.set_aspect("equal")
    ax.set_xlim(P.X_CHAMBER - 8, P.X_PARTITION + 8)
    ax.set_ylim(P.Y_BACK - 6, yo + 34)
    ax.set_xlabel("X (mm)")
    ax.set_ylabel("Y (mm), front of the instrument is up")
    m = out["margin_mm"]
    ax.set_title(f"Scan chamber from above. Smallest margins: mirror {m['mirror_across']:.1f} mm, "
                 f"window {m['window_x']:.1f} mm", fontsize=9)
    ax.legend(fontsize=8, loc="lower right")
    fig.tight_layout()
    fig.savefig(RESULTS / "scan_geometry.png")
    plt.close(fig)


def main():
    RESULTS.mkdir(exist_ok=True)
    out = analyse()
    (RESULTS / "scan_geometry.json").write_text(json.dumps(out, indent=2))
    figure(out)
    for k, v in out.items():
        print(f"{k:32s} {v}")
    if min(out["margin_mm"].values()) < 0:
        sys.exit("the beam is clipped somewhere in the scan range")


if __name__ == "__main__":
    main()
