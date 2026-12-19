"""The drawings of the docs that are not pictures of the CAD model:

    docs/img/hall_make.png       how the hall sensor is made from a bare A3144 and three wires
    docs/img/wiring.png          the scan controller on a breadboard, pin by pin
    docs/img/glass_grating.png   a glass grating in its cartridge, and what touches it

Run from the repo root:

    python tools/draw_diagrams.py                  # all three
    python tools/draw_diagrams.py glass_grating    # only the ones named

Needs matplotlib. The sizes in the first and the third drawing come from parameters.py.
The pin list of the second is the wiring table of the previous build's firmware
(firmware/README.md, "Wiring"), which this instrument uses unchanged: check it
against that table if you change it.
"""
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, PathPatch, Polygon, Rectangle  # noqa: E402
from matplotlib.path import Path  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import parameters as P  # noqa: E402

OUT = os.path.join(ROOT, "docs", "img")
INK = "#1b1b1b"
BODY = "#2b2b2b"
LEG = "#9aa0a6"
PLASTIC = "#c7ccd1"
RED, BLACK, YELLOW = "#d62828", "#2b2b2b", "#e0a800"
WIRES = (RED, BLACK, YELLOW)
NOTE = "#555555"
FONT = 12


def note(ax, x, y, text, ha="left", va="center", size=FONT, colour=INK, weight="normal"):
    return ax.text(x, y, text, ha=ha, va=va, fontsize=size, color=colour, fontweight=weight, linespacing=1.25)


def pointer(ax, tail, tip, colour=INK):
    """A thin line from a note to the thing it names, with a dot on the thing."""
    ax.plot([tail[0], tip[0]], [tail[1], tip[1]], color=colour, lw=0.9, zorder=6)
    ax.plot([tip[0]], [tip[1]], "o", color=colour, ms=3.2, zorder=6)


def dimension(ax, a, b, text, offset=(0.0, 0.0), ha="center", va="center"):
    """A dimension line between two points, with its number beside it."""
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="<->", mutation_scale=9, lw=0.9, color=INK, zorder=6,
                                 shrinkA=0, shrinkB=0))
    note(ax, (a[0] + b[0]) / 2 + offset[0], (a[1] + b[1]) / 2 + offset[1], text, ha=ha, va=va, size=FONT - 1)


def panel(ax, xlim, ylim):
    """A drawing to scale, in millimetres, with no axes shown."""
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal", adjustable="datalim")
    ax.axis("off")


def mm_to_points(ax):
    """How many points one millimetre of a to-scale panel is on the page. The figure must have its
    final layout (subplots_adjust) before this is asked."""
    fig = ax.figure
    fig.canvas.draw()
    (xa, _), (xb, _) = ax.transData.transform([(0.0, 0.0), (1.0, 0.0)])
    return (xb - xa) * 72.0 / fig.dpi


# --------------------------------------------------------------------------
# The hall sensor
# --------------------------------------------------------------------------
LEG_W = 0.4          # a leg, as drawn
LEG_STRAIGHT = 0.4   # an outer leg leaves the body straight for this far, under the tip of the pliers, before it bends outward
LEG_JOG = P.HALL_JOINT[0]   # ... and from here, where the sleeves begin, it runs on parallel to the middle leg again
WIRE_W = 1.3         # a wire with its insulation
STRIP = 3.0          # bare end of a wire
SLEEVE_INK = "#4a4a4a"
COPPER = "#c58b4a"
SOLDER = "#e6e8eb"
TAPE = "#d08a1e"
BEYOND = "#e4e7ea"   # plastic that lies beyond a cut


def leg_x(xa, xb, d):
    """Where the middle of a leg is, d below the body: xa at the body, xb from LEG_JOG to its end."""
    if d <= LEG_STRAIGHT:
        return xa
    return xa + (xb - xa) * min(1.0, (d - LEG_STRAIGHT) / (LEG_JOG - LEG_STRAIGHT))


def front_view(ax, x0=0.0, spread=True, name=True):
    """The sensor seen with its printed face toward you and its legs down, to scale: the lower edge of its
    body at height 0, its middle at x0, the legs cut to P.HALL_LEG_CUT. spread: the two outer legs are bent out
    at the body and back parallel at LEG_JOG, and run on P.HALL_LEG_SPREAD from the middle one. Gives back, for
    each leg, x at the body and x at its end."""
    wide, long, _ = P.HALL
    ax.add_patch(Polygon([(x0 - wide / 2, 0), (x0 + wide / 2, 0), (x0 + wide / 2, long - 0.5), (x0 + wide / 2 - 0.45, long),
                          (x0 - wide / 2 + 0.45, long), (x0 - wide / 2, long - 0.5)], closed=True, fc=BODY, ec=INK, lw=1.0,
                         zorder=4))
    if name:
        ax.text(x0, long / 2, "3144", color="#f2f2f2", fontsize=FONT, ha="center", va="center", zorder=5)
    legs = []
    h = LEG_W / 2
    for k in (-1, 0, 1):
        xa = x0 + k * P.HALL_LEG_PITCH
        xb = x0 + k * (P.HALL_LEG_SPREAD if spread else P.HALL_LEG_PITCH)
        ax.add_patch(Polygon([(xa - h, 0), (xa + h, 0), (xa + h, -LEG_STRAIGHT), (xb + h, -LEG_JOG), (xb + h, -P.HALL_LEG_CUT),
                              (xb - h, -P.HALL_LEG_CUT), (xb - h, -LEG_JOG), (xa - h, -LEG_STRAIGHT)], closed=True, fc=LEG,
                             ec="none", zorder=3))
        legs.append((xa, xb))
    return legs


def wires_on(ax, legs, down_to, sleeves_at=None):
    """A wire soldered to each leg of front_view(): its bare end lies along the leg, and the wire leads on
    away from the body, down to down_to. sleeves_at: where the upper end of each piece of heat-shrink is,
    below the body. Up at P.HALL_JOINT[0] it covers the joint, further down it still waits on the wire."""
    start, length, across = P.HALL_JOINT
    cut = P.HALL_LEG_CUT
    for (xa, xb), colour in zip(legs, WIRES):
        ax.add_patch(Rectangle((xb - WIRE_W / 2, down_to), WIRE_W, -cut - down_to, fc=colour, ec="none", zorder=2))
        if sleeves_at is None or sleeves_at > start + 0.01:           # the joint is in view
            side = 0.42                                               # the bare end lies beside the leg
            ax.add_patch(Polygon([(leg_x(xa, xb, cut - STRIP) + side - 0.25, -(cut - STRIP)),
                                  (leg_x(xa, xb, cut - STRIP) + side + 0.25, -(cut - STRIP)), (xb + 0.25, -cut - 0.05),
                                  (xb - 0.25, -cut - 0.05)], closed=True, fc=COPPER, ec="none", zorder=3))
            xm = leg_x(xa, xb, cut - STRIP / 2) + side / 2
            ax.add_patch(FancyBboxPatch((xm - 0.38, -(cut - 0.5)), 0.76, STRIP - 1.0,
                                        boxstyle="round,pad=0.12,rounding_size=0.3", fc=SOLDER, ec="#8a8f96", lw=0.8, zorder=4))
        if sleeves_at is not None:
            if sleeves_at > start + 0.01:                             # waiting on the wire
                ax.add_patch(Rectangle((xb - across / 2, -sleeves_at - length), across, length, fc=SLEEVE_INK, ec=INK, lw=0.9,
                                       zorder=5))
            else:                                                     # over the joint: thinner where it holds the bare leg only
                thin = 0.72 * across / 2
                x_top, x_mid = leg_x(xa, xb, start), leg_x(xa, xb, cut - STRIP)
                ax.add_patch(Polygon([(x_top - thin, -start), (x_top + thin, -start), (x_mid + across / 2, -(cut - STRIP)),
                                      (xb + across / 2, -start - length), (xb - across / 2, -start - length),
                                      (x_mid - across / 2, -(cut - STRIP))], closed=True, fc=SLEEVE_INK, ec=INK, lw=0.9,
                                     zorder=5))


def tray_numbers():
    """The hall arm's tray cut along its middle line, in the drawing's own measures: u from the closed end
    of the pocket toward the web, v up from the top of the tray."""
    long = P.HALL[1]
    y_end = P.SENSOR_Y + long / 2
    n = {"tip": -P.HALL_ARM_TRAY[2], "t_tip": P.HALL_ARM_TRAY[0], "t_root": P.HALL_ARM_TRAY[1],
         "pocket": -P.HALL_POCKET_DEPTH, "trough": -P.HALL_ARM_TROUGH[1], "body": long,
         "web0": y_end - (P.Y_BACK + P.MOTOR_PLATE_FIT + P.NOTCH[2]), "web1": y_end - (P.Y_BACK + P.HALL_ARM_BACK_GAP)}
    n["ramp"] = n["body"] + P.HALL_ARM_RAMP                          # the rise from the trough's floor to the pocket's begins here
    n["groove"] = n["web1"] - P.HALL_ARM_GROOVE[1]
    n["window"] = n["trough"] + P.HALL_ARM_WINDOW
    n["face"] = n["pocket"] + P.HALL[2]
    n["foot"] = P.HALL_ARM_GAP
    return n


def tray_section(ax, top=9.0):
    """Draws that cut, with the sensor, one leg, its sleeved joint and its wire, and the foot of the mirror
    clamp with the magnet over the sensor. Gives back tray_numbers() and where the wire runs."""
    n = tray_numbers()
    wide, long, thick = P.HALL
    start, length, across = P.HALL_JOINT
    # plastic beyond the cut: the far wall of the pocket and the trough, of the opening, and of the groove
    ax.add_patch(Polygon([(0.0, 0.0), (n["web0"], 0.0), (n["web0"], n["window"]), (n["groove"], n["window"]), (n["groove"], top),
                          (n["web1"], top), (n["web1"], n["trough"]), (n["ramp"], n["trough"]), (n["body"], n["pocket"]),
                          (0.0, n["pocket"])], closed=True, fc=BEYOND, ec="#9aa0a6", lw=0.7, zorder=1))
    # plastic in the cut: the tray under the pocket and the trough with the foot of the web, and the web above the opening
    ax.add_patch(Polygon([(n["tip"], 0.0), (0.0, 0.0), (0.0, n["pocket"]), (n["body"], n["pocket"]), (n["ramp"], n["trough"]),
                          (n["web1"], n["trough"]), (n["web1"], -n["t_root"]), (n["web0"], -n["t_root"]), (n["tip"], -n["t_tip"])],
                         closed=True, fc=PLASTIC, ec=INK, lw=1.0, zorder=2))
    ax.add_patch(Polygon([(n["web0"], n["window"]), (n["groove"], n["window"]), (n["groove"], top), (n["web0"], top)],
                         closed=True, fc=PLASTIC, ec=INK, lw=1.0, zorder=2))
    for u in (n["web0"], n["groove"], n["web1"]):                    # the web goes on upward
        ax.plot([u, u], [top, top + 1.2], color=INK, lw=1.0, ls=(0, (2.5, 2)), zorder=2)
    # the sensor, printed face up, against the closed end
    ax.add_patch(Rectangle((0.0, n["pocket"]), long, thick, fc=BODY, ec=INK, lw=1.0, zorder=4))
    ax.add_patch(Rectangle((0.25, n["face"] - 0.16), long - 0.5, 0.16, fc="#f2f2f2", ec="none", zorder=5))
    # one leg, its joint under the sleeve, pressed down until the sleeve lies on the floor of the trough
    v_leg = n["pocket"] + thick / 2
    v_low = n["trough"] + across / 2
    u0, u1 = long + start, long + start + length
    v0 = v_leg + (v_low - v_leg) * 0.35
    ax.plot([long, u0, long + P.HALL_LEG_CUT], [v_leg, v0, v0 + (v_low - v0) * (P.HALL_LEG_CUT - start) / length], color=LEG,
            lw=LEG_W * mm_to_points(ax), solid_capstyle="butt", zorder=3)
    h = across / 2
    ax.add_patch(Polygon([(u0, v0 - h * 0.72), (u0, v0 + h * 0.72), (u1, v_low + h), (u1, v_low - h)], closed=True, fc=SLEEVE_INK,
                         ec=INK, lw=0.9, zorder=5))
    # its wire: through the opening and up the groove
    uw = n["groove"] + WIRE_W / 2 + 0.25
    wire = Path([(u1 - 0.4, v_low), (uw - 2.3, v_low), (uw, v_low), (uw, v_low + 2.3), (uw, top + 1.2)],
                [Path.MOVETO, Path.LINETO, Path.CURVE3, Path.CURVE3, Path.LINETO])
    ax.add_patch(PathPatch(wire, fc="none", ec=RED, lw=WIRE_W * mm_to_points(ax), capstyle="butt", joinstyle="round", zorder=3))
    # the foot of the mirror clamp at home, cut where the magnet is, and the magnet in it
    mag_d, mag_t = P.MAGNET
    half = P.ROTOR_TAB[2] * P.MAGNET_R / (P.SHAFT_Y - P.SENSOR_Y)    # the foot is cut at a slant, so it comes out wider
    ax.add_patch(Rectangle((long / 2 - half, n["foot"]), 2 * half, P.ROTOR_TAB[0], fc="#d9534f", ec=INK, lw=1.0, zorder=2))
    ax.add_patch(Rectangle((long / 2 - mag_d / 2, n["foot"]), mag_d, mag_t, fc="#8d9299", ec=INK, lw=1.0, zorder=3))
    n.update(v_leg=v_leg, v_low=v_low, u0=u0, u1=u1, v0=v0, uw=uw, half=half, top=top)
    return n


def hall_make():
    wide, long, thick = P.HALL
    pitch = P.HALL_LEG_PITCH
    cut, spread = P.HALL_LEG_CUT, P.HALL_LEG_SPREAD
    start, length, across = P.HALL_JOINT
    fig, axes = plt.subplots(2, 2, figsize=(13.0, 9.4), gridspec_kw={"height_ratios": [3.4, 4.8]})
    fig.subplots_adjust(left=0.015, right=0.99, top=0.93, bottom=0.01, wspace=0.03, hspace=0.16)
    titles = ("1  Which leg is which", "2  Cut the legs, and spread the outer two",
              "3  Solder a wire to each leg, then sleeve the joint", "4  Where it sits on the hall arm")

    # 1. which leg is which
    ax = axes[0][0]
    panel(ax, (-8.0, 17.5), (-10.2, 3.9))
    front_view(ax, spread=False)
    for k in (-1, 0, 1):
        ax.text(k * pitch, -cut - 0.5, str(k + 2), ha="center", va="top", fontsize=FONT + 1, fontweight="bold")
    note(ax, 0, -cut - 3.0, "printed face toward you, legs down", ha="center", colour=NOTE)
    rows = (("1", "supply, 5 V", "red wire", RED), ("2", "ground", "black wire", BLACK), ("3", "output", "yellow wire", YELLOW))
    for i, (num, what, wire, colour) in enumerate(rows):
        y = 1.6 - 2.1 * i
        ax.text(5.0, y, num, fontsize=FONT + 1, fontweight="bold", va="center")
        ax.text(6.1, y, what, fontsize=FONT + 1, va="center")
        ax.add_patch(Rectangle((11.2, y - 0.3), 1.8, 0.6, fc=colour, ec="none"))
        ax.text(13.4, y, wire, fontsize=FONT + 1, va="center")
    note(ax, 5.0, -6.3, "The body is 4.1 mm wide, 3.0 mm tall\nand 1.5 mm thick. The legs are\n1.27 mm apart. They are drawn "
                        "cut\nto the length of drawing 2.", colour=NOTE)

    # 2. cut and spread: the same view as drawing 1
    ax = axes[0][1]
    panel(ax, (-9.5, 17.8), (-11.6, 4.2))
    front_view(ax)
    for k in (-1, 0, 1):                                        # what is cut off
        ax.plot([k * spread, k * spread], [-cut - 0.5, -cut - 2.6], color=LEG, lw=1.6, ls=(0, (2.5, 2)), zorder=3)
    dimension(ax, (-4.0, 0.0), (-4.0, -cut), "about\n%.0f mm" % cut, offset=(-0.4, 0.0), ha="right")
    zd = -cut - 3.5
    dimension(ax, (0.0, zd), (spread, zd), "about %g mm" % spread, offset=(0.0, -0.9))
    ax.plot([0.0, 0.0], [zd + 0.6, zd - 0.4], color=INK, lw=0.7)
    ax.plot([spread, spread], [zd + 0.6, zd - 0.4], color=INK, lw=0.7)
    note(ax, -3.0, -cut - 1.6, "cut the\nrest off", ha="right", colour=NOTE)
    pointer(ax, (-2.8, -cut - 1.6), (-spread - 0.15, -cut - 1.6), colour=NOTE)
    note(ax, 5.2, -3.6, "Leave the legs straight, and\ncut all three to about %.0f mm.\n\n"
                        "Grip an outer leg with the tip\nof flat pliers right at the body,\nand bend it out about 30°. Grip\n"
                        "it again %g mm from the body\nand bend the rest back parallel.\nDo the same with the other one.\n\n"
                        "The legs then run on about\n%g mm apart: room for three\nsleeves side by side."
                        % (cut, LEG_JOG, spread), va="center")

    # 3. solder and sleeve, still the same view
    ax = axes[1][0]
    panel(ax, (-21.5, 24.5), (-29.0, 5.0))
    down = -22.5
    xl, xr = -4.2, 5.6
    legs = front_view(ax, x0=xl, name=False)
    wait = cut + 4.5                                            # the sleeves wait this far below the body
    wires_on(ax, legs, down, sleeves_at=wait)
    note(ax, xl - 4.3, -(cut - STRIP / 2), "strip %.0f mm, lay the\nbare end along the\nleg, and solder it" % STRIP, ha="right",
         colour=NOTE)
    pointer(ax, (xl - 4.0, -(cut - STRIP / 2)), (xl - spread + 0.1, -(cut - STRIP / 2)), colour=NOTE)
    note(ax, xl - 4.3, -wait - length / 2, "heat-shrink, %.0f mm\nlong: slip it onto\nthe wire before\nyou solder" % length,
         ha="right", colour=NOTE)
    pointer(ax, (xl - 4.0, -wait - length / 2), (xl - spread - across / 2, -wait - length / 2), colour=NOTE)
    legs = front_view(ax, x0=xr, name=False)
    wires_on(ax, legs, down, sleeves_at=start)
    xa = xr + spread + across / 2 + 1.5
    ax.add_patch(FancyArrowPatch((xa, -wait - 1.0), (xa, -start - 1.5), arrowstyle="-|>", mutation_scale=16, lw=1.6, color=INK))
    note(ax, xa + 0.9, -(start + wait) / 2 - 1.2, "then push each\nsleeve up over its\njoint and shrink it", colour=NOTE)
    note(ax, xa + 0.9, 1.3, "about %g mm of\neach leg stays bare" % start, colour=NOTE)
    pointer(ax, (xa + 0.7, 1.3), (xr + pitch + 0.25, -start / 2), colour=NOTE)
    note(ax, (xl + xr) / 2, -25.6, "Red on leg 1, black on leg 2, yellow on leg 3.\nEach sleeve covers its joint, the bare end "
                                   "of the wire\nand the end of the leg.", ha="center")

    # 4. on the arm: a cut along the arm's middle line, seen from the side of the flange's screw hole
    ax = axes[1][1]
    panel(ax, (-10.6, 24.6), (-14.0, 12.0))
    n = tray_section(ax, top=5.6)
    mid = long / 2
    gap = P.ROTOR_BOTTOM - P.SENSOR_FACE_Z
    dimension(ax, (mid, n["face"]), (mid, n["foot"]), "%.1f mm" % gap, offset=(0.35, 0.05), ha="left")
    note(ax, (n["web0"] + n["groove"]) / 2, 3.3, "web", ha="center", colour=INK, size=FONT - 2).set_rotation(90)
    note(ax, 3.6, (n["trough"] - 0.5 * (n["t_tip"] + n["t_root"])) / 2 - 0.35, "tray", ha="center", colour=INK, size=FONT - 1)
    # above
    note(ax, -10.2, 9.7, "magnet, when the\nmirror is at home", colour=NOTE)
    pointer(ax, (-5.6, 8.5), (mid - P.MAGNET[0] / 2 + 0.7, n["foot"] + 0.8), colour=NOTE)
    note(ax, 2.2, 9.7, "foot of the mirror clamp:\nit passes %.1f mm above\nthe top of the tray" % n["foot"], colour=NOTE)
    pointer(ax, (4.6, 7.9), (mid + n["half"] - 1.0, n["foot"] + P.ROTOR_TAB[0] - 0.7), colour=NOTE)
    xn = n["web1"] + 1.4
    note(ax, xn, 7.4, "the wires go up\nthe groove in the\nback of the web", colour=NOTE)
    pointer(ax, (xn - 0.2, 6.6), (n["uw"] + WIRE_W / 2, 4.4), colour=NOTE)
    note(ax, xn, 0.2, "opening at the\nfoot of the web:\nthe wires go\nthrough it to\nthe groove", colour=NOTE)
    pointer(ax, (xn - 0.2, 0.2), (n["web1"] - 0.5, (n["trough"] + n["window"]) / 2 + 1.1), colour=NOTE)
    # at the left
    xm = n["tip"] - 1.1
    note(ax, xm, -1.6, "closed end of\nthe pocket: the\nsensor is pushed\nagainst it", ha="right", colour=NOTE)
    pointer(ax, (xm + 0.2, -0.9), (0.0, n["pocket"] + 0.8), colour=NOTE)
    note(ax, xm, -7.4, "CA glue: a small drop\nunder the body.\nHot glue: none under it", ha="right", colour=NOTE)
    pointer(ax, (xm + 0.2, -6.6), (mid - 0.6, n["pocket"]), colour=NOTE)
    # below
    note(ax, -10.2, -11.6, "bare legs: cover them\nonce the sensor is in", colour=NOTE)
    pointer(ax, (-2.6, -10.5), (long + 0.75, n["v_leg"] - 0.3), colour=NOTE)
    note(ax, 5.4, -11.6, "the three sleeved joints, pressed\ndown into the trough: nothing may\nstand higher than the top of the\n"
                         "tray (dashed line)", colour=NOTE)
    pointer(ax, (9.0, -9.6), ((n["u0"] + n["u1"]) / 2 + 0.6, n["v_low"] - across / 2 + 0.25), colour=NOTE)
    ax.plot([n["tip"] - 1.0, n["web0"]], [0.0, 0.0], color=NOTE, lw=0.9, ls=(0, (5, 3)), zorder=6)

    for ax, title in zip(axes.flat, titles):
        box = ax.get_position()
        fig.text(box.x0 + 0.005, box.y1 + 0.012, title, fontsize=FONT + 3, fontweight="bold", ha="left", va="bottom")
    fig.savefig(os.path.join(OUT, "hall_make.png"), dpi=150, facecolor="white")
    plt.close(fig)


# --------------------------------------------------------------------------
# The controller on a breadboard
# --------------------------------------------------------------------------
# The driver module seen from its potentiometer side with the potentiometer at the top: its two rows
# of pins from the top, and what each one is connected to. bold marks a pin of the ESP32.
LEFT = [("EN", "GPIO 27", ", and 10 kΩ from EN to 3.3 V"), ("MS1", "", "GND"), ("MS2", "", "GND"),
        ("RX", "GPIO 16", " direct, and GPIO 17 through 1 kΩ"), ("TX", "", "leave unconnected"), ("CLK", "", "GND"),
        ("STEP", "GPIO 26", ""), ("DIR", "GPIO 25", "")]
RIGHT = [("VS", "12 V +", ", with the + leg of the 100 µF capacitor"), ("GND", "12 V −", ", with the capacitor's striped − leg"),
         ("A2", "", ""), ("A1", "", ""), ("B1", "", ""), ("B2", "", ""),
         ("VIO", "3.3 V", " of the ESP32"), ("GND", "GND", " of the ESP32")]


def resistor(ax, x0, x1, y, label):
    ax.add_patch(Rectangle((x0, y - 0.22), x1 - x0, 0.44, fc="white", ec=INK, lw=1.2, zorder=4))
    note(ax, (x0 + x1) / 2, y + 0.55, label, ha="center", size=FONT - 1)


def wiring():
    fig, ax = plt.subplots(figsize=(13.5, 9.7))
    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    ax.set_xlim(0, 27)
    ax.set_ylim(0, 19.4)
    ax.axis("off")

    def width(t):
        """The width of a text that is already in the picture, in the picture's units."""
        fig.canvas.draw()
        return t.get_window_extent().transformed(ax.transData.inverted()).width

    note(ax, 13.5, 18.85, "The TMC2209 module (BTT V1.3), seen from its potentiometer side with the potentiometer at the top",
         ha="center", size=FONT + 2, weight="bold")

    # the module
    x0, x1, top, pitch = 9.6, 15.6, 17.9, 1.05
    ax.add_patch(Rectangle((x0, top - 2.2 - 7 * pitch - 0.8), x1 - x0, 2.2 + 7 * pitch + 0.8, fc="#232b3a", ec=INK, lw=1.2))
    ax.add_patch(Circle(((x0 + x1) / 2, top - 0.75), 0.42, fc="#d9dde3", ec="#555555", lw=1.2))
    ax.plot([(x0 + x1) / 2 - 0.25, (x0 + x1) / 2 + 0.25], [top - 0.75, top - 0.75], color="#555555", lw=2.0)
    note(ax, (x0 + x1) / 2, top - 1.5, "potentiometer", ha="center", colour="#c9ced6", size=FONT - 2)
    for k, (pin, bold, rest) in enumerate(LEFT):
        y = top - 2.2 - k * pitch
        ax.add_patch(Circle((x0 + 0.5, y), 0.17, fc="#f5b942", ec="#7a5a12", lw=0.8))
        note(ax, x0 + 0.95, y, pin, colour="white", weight="bold")
        grey = rest in ("GND", "leave unconnected")
        ax.plot([x0 - 1.0, x0], [y, y], color="#999999" if rest == "leave unconnected" else INK,
                lw=1.2, ls=":" if rest == "leave unconnected" else "-")
        t = ax.text(x0 - 1.2, y, rest, ha="right", va="center", fontsize=FONT, color=NOTE if grey else INK)
        if bold:
            ax.text(x0 - 1.2 - width(t), y, bold, ha="right", va="center", fontsize=FONT, fontweight="bold", color=INK)
    # The previous build's board files draw one more pin between the two rows: DIAG, in the top row, 5.08 mm
    # (two holes) from EN, where the rows are 12.7 mm apart. On a breadboard it may go into no hole.
    xd, yd, faint = x0 + 0.5 + (x1 - x0 - 1.0) * 5.08 / 12.7, top - 2.2, "#aab1bd"
    ax.add_patch(Circle((xd, yd), 0.17, fc="none", ec=faint, lw=1.1, ls=(0, (2, 1.5))))
    note(ax, xd + 0.35, yd, "DIAG", colour=faint, size=FONT - 2)
    note(ax, (x0 + x1) / 2, yd - 0.5, "an extra pin, if fitted: it goes in no hole", ha="center", colour=faint, size=FONT - 3)
    for k, (pin, bold, rest) in enumerate(RIGHT):
        y = top - 2.2 - k * pitch
        ax.add_patch(Circle((x1 - 0.5, y), 0.17, fc="#f5b942", ec="#7a5a12", lw=0.8))
        note(ax, x1 - 0.95, y, pin, colour="white", weight="bold", ha="right")
        if pin in ("A2", "A1", "B1", "B2"):
            continue
        ax.plot([x1, x1 + 1.0], [y, y], color=INK, lw=1.2)
        t = ax.text(x1 + 1.2, y, bold, ha="left", va="center", fontsize=FONT, fontweight="bold",
                    color="#8a4b00" if bold in ("12 V +", "3.3 V") else INK)
        ax.text(x1 + 1.2 + width(t), y, rest, ha="left", va="center", fontsize=FONT, color=INK)
    for first, what in ((2, "one coil of the motor (its two leads read about 24 Ω)"), (4, "the motor's other coil")):
        ya, yb = top - 2.2 - first * pitch, top - 2.2 - (first + 1) * pitch
        ax.plot([x1, x1 + 0.7, x1 + 0.7, x1], [ya, ya, yb, yb], color=INK, lw=1.2)
        ax.plot([x1 + 0.7, x1 + 1.0], [(ya + yb) / 2, (ya + yb) / 2], color=INK, lw=1.2)
        note(ax, x1 + 1.2, (ya + yb) / 2, what)

    ax.plot([0.6, 26.4], [7.05, 7.05], color="#cccccc", lw=1.0)

    # the one-wire UART
    note(ax, 0.6, 6.35, "One pin for both UART wires", size=FONT + 2, weight="bold")
    for y, name in ((5.25, "GPIO 16"), (4.05, "GPIO 17")):
        note(ax, 0.6, y, name, weight="bold")
    ax.plot([2.6, 8.4], [5.25, 5.25], color=INK, lw=1.4)
    ax.plot([2.6, 3.9], [4.05, 4.05], color=INK, lw=1.4)
    resistor(ax, 3.9, 5.5, 4.05, "1 kΩ")
    ax.plot([5.5, 6.6, 6.6], [4.05, 4.05, 5.25], color=INK, lw=1.4)
    ax.plot([6.6], [5.25], "o", color=INK, ms=5)
    note(ax, 8.6, 5.25, "RX pin of the module", weight="bold")
    note(ax, 0.6, 2.75, "The ESP32 and the driver take turns on the one wire.\nThe 1 kΩ keeps them from fighting when both drive it.",
         colour=NOTE, size=FONT - 1)

    # the hall sensor
    hx = 13.4
    note(ax, hx, 6.35, "The hall sensor (A3144), printed face toward you", size=FONT + 2, weight="bold")
    bx, by = hx + 1.1, 4.5
    ax.add_patch(Rectangle((bx - 0.75, by), 1.5, 1.1, fc=BODY, ec=INK, lw=1.0))
    ax.text(bx, by + 0.55, "3144", color="#f2f2f2", fontsize=FONT - 2, ha="center", va="center")
    rows = (("1", RED, "red", "5 V pin of the ESP32 (VIN)"),
            ("2", BLACK, "black", "GND"),
            ("3", YELLOW, "yellow", "GPIO 33, and 10 kΩ from it to 3.3 V"))
    for k, (num, colour, name, goes) in zip((-1, 0, 1), rows):
        x = bx + 0.47 * k
        ax.plot([x, x], [by, by - 1.5], color=LEG, lw=3.0, solid_capstyle="butt")
        ax.text(x, by - 1.65, num, ha="center", va="top", fontsize=FONT, fontweight="bold")
        y = 5.45 - 0.9 * (k + 1)
        ax.text(hx + 3.0, y, num, fontsize=FONT, fontweight="bold", va="center")
        ax.plot([hx + 3.6, hx + 4.7], [y, y], color=colour, lw=5.0, solid_capstyle="round")
        ax.text(hx + 5.0, y, name, fontsize=FONT, va="center")
        ax.text(hx + 6.7, y, goes, fontsize=FONT, va="center")
    note(ax, hx + 3.0, 2.35, "The sensor needs 4.5 V or more. Its output only ever pulls its\n"
                             "wire down to ground, so the ESP32 never sees 5 V.\n"
                             "Never connect the 10 kΩ to 5 V: GPIO 33 takes 3.3 V at most.", colour=NOTE, size=FONT - 1)

    ax.plot([0.6, 26.4], [1.5, 1.5], color="#cccccc", lw=1.0)
    note(ax, 0.6, 0.8, "One common ground for the ESP32, the module, the 12 V supply and the hall sensor.\n"
                       "The ESP32 gets its power from its USB cable. The 12 V supply feeds only the motor.", size=FONT)
    fig.savefig(os.path.join(OUT, "wiring.png"), dpi=150, facecolor="white")
    plt.close(fig)


# --------------------------------------------------------------------------
# A glass grating in its cartridge
# --------------------------------------------------------------------------
GLASS = "#8ecae6"
GLASS_EDGE = "#1d6fa5"
FLOOR = "#e6e9ec"
RAIL = "#d7dbdf"
WALL = "#8d949b"
GROOVES = "#d62828"


def glass_numbers():
    """The sizes of the glass25 cartridge, as cad/parts/cartridge.py works them out (that file needs
    FreeCAD, so the few lines are repeated here), for a glass of the nominal size."""
    tol = P.GLASS_GRATING_TOL
    half = (P.GLASS25_SIDE + tol) / 2 + P.CART_GLASS_ROOM
    tip = -half + P.GLASS25_SIDE - tol - P.CART_SPRING_PRELOAD
    beam0 = half + P.CART_SPRING_GAP
    length = P.CART_SPRING_TOOTH_Y - P.CART_SPRING_ROOT_Y
    push_max = 2 * tol + P.CART_SPRING_PRELOAD
    window_top = beam0 + P.CART_SPRING_T + push_max * (1 + 1.5 * (P.CART_SPRING_TOOTH_W / 2) / length) + P.CART_SPRING_FREE
    top = -half + P.GLASS25_SIDE                    # top edge of a 25.0 mm glass standing on the bottom wall
    return dict(half=half, tip=tip, beam0=beam0, beam1=beam0 + P.CART_SPRING_T, length=length, window_top=window_top,
                top=top, push=top - tip, depth=P.CART_T - P.CART_GLASS_FLOOR)


def glass_grating():
    n = glass_numbers()
    half, hw = n["half"], P.CART_W / 2
    z0, z1 = P.CART_BOTTOM, P.CART_BOTTOM + P.CART_H
    ty, tw, root = P.CART_SPRING_TOOTH_Y, P.CART_SPRING_TOOTH_W, P.CART_SPRING_ROOT_Y
    right = ty + tw / 2 + 0.8
    side = P.GLASS25_SIDE
    fig, axes = plt.subplots(1, 2, figsize=(15.0, 7.0), gridspec_kw={"width_ratios": [8.2, 6.6]})
    fig.subplots_adjust(left=0.005, right=0.995, top=0.92, bottom=0.01, wspace=0.0)

    def to_scale(ax, xlim, ylim):
        """Like panel(), but the limits stay as given and the frame shrinks to fit them."""
        ax.set_xlim(*xlim)
        ax.set_ylim(*ylim)
        ax.set_aspect("equal", adjustable="box")
        ax.axis("off")

    # 1. from above, as it lies on the table. Across is Y of the assembly, up the page is Z: the same
    # view as from the camera wall with the cartridge in its slot
    ax = axes[0]
    to_scale(ax, (-33.5, 33.5), (-24.5, 24.5))
    c = 0.8                                                  # lead-in at the bottom end
    ax.add_patch(Polygon([(-hw + c, z0), (hw - c, z0), (hw, z0 + c), (hw, z1), (-hw, z1), (-hw, z0 + c)],
                         fc=PLASTIC, ec=INK, lw=1.2, zorder=1))
    ax.add_patch(Rectangle((-half, -half), 2 * half, 2 * half, fc=FLOOR, ec=INK, lw=0.9, zorder=2))        # pocket and its floor
    for s in (1, -1):                                        # cut-outs in the side walls
        ax.add_patch(Rectangle((min(s * half, s * hw), -P.CART_GRIP_Z), hw - half, 2 * P.CART_GRIP_Z,
                               fc=RAIL, ec=INK, lw=0.9, zorder=2))
    ax.add_patch(Circle((0, 0), P.CART_APERTURE_D / 2, fc="white", ec=INK, lw=0.9, zorder=3))
    ax.add_patch(Rectangle((root, half), right - root, n["window_top"] - half, fc="white", ec=INK, lw=0.9, zorder=3))
    ax.add_patch(Rectangle((ty - tw / 2 - 0.8, n["tip"] - 0.6), right - (ty - tw / 2 - 0.8), half - n["tip"] + 0.6,
                           fc="white", ec="none", zorder=3))
    ax.plot([ty - tw / 2 - 0.8, ty - tw / 2 - 0.8, right, right], [half, n["tip"] - 0.6, n["tip"] - 0.6, half],
            color=INK, lw=0.9, zorder=3)
    # the glass, of the nominal size, standing on the bottom wall of the pocket
    ax.add_patch(Rectangle((-side / 2, -half), side, side, fc=GLASS, ec=GLASS_EDGE, lw=1.4, alpha=0.55, zorder=4))
    for k in range(-5, 6):                                   # the grooves run up and down
        ax.plot([2.0 * k, 2.0 * k], [-half + 1.6, n["top"] - 1.6], color=GLASS_EDGE, lw=0.5, alpha=0.55, zorder=4)
    # the spring, lifted by this glass: a beam held at its root and pushed at the tooth
    push, length = n["push"], n["length"]
    xs = [root + (ty + tw / 2 - root) * i / 60.0 for i in range(61)]

    def lift(x):
        s = x - root
        if s <= length:
            return push * (3 * length * s * s - s ** 3) / (2 * length ** 3)
        return push * (1 + 1.5 * (s - length) / length)
    beam = [(x, n["beam0"] + lift(x)) for x in xs] + [(x, n["beam1"] + lift(x)) for x in reversed(xs)]
    ax.add_patch(Polygon(beam, fc=PLASTIC, ec=INK, lw=0.9, zorder=5))
    # the tooth: round where it meets the glass, and no higher than the top of the beam
    zc, top_of_beam = n["top"] + tw / 2, n["beam1"] + push
    ang = math.acos(min(1.0, (top_of_beam - zc) / (tw / 2)))          # the round end stops at this angle from straight up
    arc = [(ty + tw / 2 * math.sin(a), zc + tw / 2 * math.cos(a))
           for a in [ang + (2 * math.pi - 2 * ang) * i / 60.0 for i in range(61)]]
    ax.add_patch(Polygon(arc, closed=True, fc=PLASTIC, ec="none", zorder=5))
    ax.plot([q[0] for q in arc], [q[1] for q in arc], color=INK, lw=0.9, zorder=6)
    dy, dz, dd, _ = P.CART_DOT
    ax.add_patch(Circle((dy, dz), dd / 2, fc="#9aa0a6", ec=INK, lw=0.9, zorder=3))
    # the bright spectrum
    ax.add_patch(FancyArrowPatch((4.0, -19.6), (hw - 1.0, -19.6), arrowstyle="-|>", mutation_scale=16, lw=1.6,
                                 color=GROOVES, zorder=6))
    note(ax, -hw, -19.6, "bright rainbow on this side", ha="left", colour=GROOVES, size=FONT)
    note(ax, 0.0, -22.6, "Seen from above, as it lies on the table: pocket up, tab away from you.",
         ha="center", colour=NOTE, size=FONT - 1)
    # at the left
    xl = -hw - 2.6
    note(ax, xl, 19.0, "tab: hold the\ncartridge here", ha="right", colour=NOTE)
    pointer(ax, (xl + 0.4, 19.0), (-8.0, 19.0), colour=NOTE)
    note(ax, xl, 12.6, "spring: a thin bar\nthat bends", ha="right", colour=NOTE)
    pointer(ax, (xl + 0.4, 13.2), (-6.0, n["beam0"] + lift(-6.0) + 0.5), colour=NOTE)
    note(ax, xl, 1.2, "cut-out in each\nside wall: hold\nthe glass by these\ntwo edges only",
         ha="right", colour=NOTE)
    pointer(ax, (xl + 0.4, 1.2), (-(half + hw) / 2, 1.2), colour=NOTE)
    note(ax, xl, -13.6, "the glass stands\non the bottom\nwall of the pocket", ha="right", colour=NOTE)
    pointer(ax, (xl + 0.4, -13.0), (-7.0, -half), colour=NOTE)
    # at the right
    xr = hw + 2.6
    note(ax, xr, 20.2, "dimple: the bright\nrainbow has to be\non its side", colour=NOTE)
    pointer(ax, (xr - 0.4, 19.6), (dy, dz), colour=NOTE)
    note(ax, xr, 10.4, "tooth of the spring:\npresses on the top\nedge of the glass\nand keeps it in", colour=NOTE)
    pointer(ax, (xr - 0.4, 11.4), (ty + 1.0, n["top"] + 1.0), colour=NOTE)
    note(ax, xr, -0.8, "the glass, grooved\nface up. Its grooves\nrun up and down", colour=NOTE)
    pointer(ax, (xr - 0.4, 0.2), (9.0, 0.2), colour=NOTE)
    note(ax, xr, -10.6, "hole for the light:\nthe only part of\nthe glass in use", colour=NOTE)
    pointer(ax, (xr - 0.4, -9.8), (3.2, -3.2), colour=NOTE)

    # 2. cut through the bottom of the pocket, with the cartridge in its slot. Across is along the
    # optical axis, measured from the front wall of the slot
    ax = axes[1]
    slot, rim, floor, thick = P.CART_SLOT_W, 0.2 + P.CART_T, 0.2 + P.CART_GLASS_FLOOR, P.GLASS_GRATING_T
    zt = -7.4
    to_scale(ax, (-5.3, 11.9), (-20.3, -5.0))
    ax.add_patch(Polygon([(-P.GWALL_SEPTUM, zt), (0, zt), (0, z0), (slot, z0), (slot, zt),
                          (slot + P.GWALL_REAR_SKIN, zt), (slot + P.GWALL_REAR_SKIN, z0 - 1.3),
                          (-P.GWALL_SEPTUM, z0 - 1.3)], fc=WALL, ec=INK, lw=1.0, zorder=1))
    ax.add_patch(Polygon([(0.2 + c, z0), (rim - c, z0), (rim, z0 + c), (rim, -half), (floor, -half), (floor, zt),
                          (0.2, zt), (0.2, z0 + c)], fc=PLASTIC, ec=INK, lw=1.0, zorder=2))
    ax.add_patch(Rectangle((floor, -half), thick, zt + half, fc=GLASS, ec=GLASS_EDGE, lw=1.2, alpha=0.6, zorder=3))
    teeth = 14                                               # the grooved face, drawn as a saw
    saw = []
    for k in range(teeth):
        za = -half + (zt + half) * k / teeth
        zb = -half + (zt + half) * (k + 1) / teeth
        saw += [(floor + thick, za), (floor + thick - 0.16, zb)]
    saw.append((floor + thick, zt))
    ax.plot([q[0] for q in saw], [q[1] for q in saw], color=GROOVES, lw=1.6, zorder=4)
    ax.plot([rim, rim], [-half, zt], color=INK, lw=0.9, ls=(0, (4, 3)), zorder=4)
    # what the numbers are
    zd = -8.6
    dimension(ax, (floor + thick, zd), (rim, zd), "")
    note(ax, rim + 2.0, zd, "%.1f mm for a %.1f mm\nglass, %.1f mm for the\nthickest that Thorlabs\nmay send, %.1f mm"
         % (n["depth"] - thick, thick, n["depth"] - thick - P.GLASS_GRATING_TOL, thick + P.GLASS_GRATING_TOL),
         colour=INK, size=FONT - 1)
    pointer(ax, (rim + 1.9, zd), ((floor + thick + rim) / 2, zd), colour=INK)
    note(ax, rim + 2.0, -11.8, "rim of the pocket\n(dashed): it meets\nthe wall first", colour=NOTE)
    pointer(ax, (rim + 1.9, -11.8), (rim, -11.8), colour=NOTE)
    note(ax, rim + 2.0, -14.4, "wall of the slot,\ncamera side", colour=NOTE)
    pointer(ax, (rim + 1.9, -14.4), (slot + 0.5, -14.4), colour=NOTE)
    note(ax, -1.5, -9.6, "floor of the\npocket, 0.4 mm:\nthe flat face\nlies on it", ha="right", colour=NOTE)
    pointer(ax, (-1.4, -9.6), ((0.2 + floor) / 2, -9.6), colour=NOTE)
    note(ax, -1.5, -15.2, "bottom wall\nof the pocket", ha="right", colour=NOTE)
    pointer(ax, (-1.4, -15.2), (1.6, -15.2), colour=NOTE)
    note(ax, floor + thick / 2, -10.6, "glass", ha="center", colour=GLASS_EDGE, weight="bold")
    note(ax, floor + thick - 0.35, -12.0, "grooved\nface", ha="right", colour=GROOVES, size=FONT - 1)
    for xa, text in ((-5.1, "from the lens"), (rim + 2.0, "to the camera")):
        note(ax, xa, -5.9, text, colour=NOTE)
    ax.add_patch(FancyArrowPatch((-1.6, -5.9), (rim + 1.6, -5.9), arrowstyle="-|>", mutation_scale=14, lw=1.2,
                                 color=NOTE, zorder=6))
    note(ax, 3.3, -19.6, "Cut through the bottom of the pocket, seen from the side.", ha="center", colour=NOTE, size=FONT - 1)

    for ax, title in zip(axes, ("1  The glass in its cartridge", "2  Nothing reaches the grooved face")):
        box = ax.get_position()
        fig.text(box.x0 + 0.01, box.y1 + 0.012, title, fontsize=FONT + 3, fontweight="bold", ha="left", va="bottom")
    fig.savefig(os.path.join(OUT, "glass_grating.png"), dpi=150, facecolor="white")
    plt.close(fig)


DRAWINGS = {"hall_make": hall_make, "wiring": wiring, "glass_grating": glass_grating}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    wanted = sys.argv[1:] or list(DRAWINGS)
    for name in wanted:
        if name not in DRAWINGS:
            sys.exit("no drawing called %s: choose from %s" % (name, ", ".join(DRAWINGS)))
        DRAWINGS[name]()
    print("wrote " + ", ".join("docs/img/%s.png" % name for name in wanted))
