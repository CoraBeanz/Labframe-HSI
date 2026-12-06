"""The two drawings of docs/assembly.md that are not pictures of the CAD model:

    docs/img/hall_make.png   how the hall sensor is made from a bare A3144 and three wires
    docs/img/wiring.png      the scan controller on a breadboard, pin by pin

Run from the repo root:

    python tools/draw_diagrams.py

Needs matplotlib. The sizes in the first drawing come from parameters.py. The pin
list of the second is the wiring table of the previous build's firmware
(firmware/README.md, "Wiring"), which this instrument uses unchanged: check it
against that table if you change it.
"""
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
    ax.text(x, y, text, ha=ha, va=va, fontsize=size, color=colour, fontweight=weight, linespacing=1.25)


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
WIRE_W = 1.3         # a wire with its insulation
SLEEVE = (1.9, 6.0)  # heat-shrink: across, and its length
SLEEVE_INK = "#4a4a4a"
COPPER = "#c58b4a"


def side_view(ax, x0=0.0, z_face=0.0, uncut=None, wire=None, joint=False, sleeve_at=None):
    """The sensor lying printed face up, seen from the side, drawn to scale: the body with its printed
    face at z_face and its leg end at x0, the legs leaving toward +x and bent down.
    uncut: draw the rest of the legs, down to this far below the bend, as a dashed line.
    wire: a wire comes up beside the leg from this far below the legs' level. joint: show its bare end
    soldered along the leg. sleeve_at: the heat-shrink, its upper end this far below the legs' level.
    Gives back (x of the hanging legs, z of the legs where they leave the body)."""
    wide, long, thick = P.HALL
    zl = z_face - thick / 2
    xl = x0 + P.HALL_LEG_BEND
    drop = P.HALL_LEG_DROP
    ax.add_patch(Rectangle((x0 - long, z_face - thick), long, thick, fc=BODY, ec=INK, lw=1.0, zorder=4))
    ax.add_patch(Rectangle((x0 - long + 0.25, z_face - 0.16), long - 0.5, 0.16, fc="#f2f2f2", ec="none", zorder=5))
    ax.add_patch(Rectangle((x0, zl - LEG_W / 2), P.HALL_LEG_BEND + LEG_W / 2, LEG_W, fc=LEG, ec="none", zorder=3))
    ax.add_patch(Rectangle((xl - LEG_W / 2, zl - drop), LEG_W, drop + LEG_W / 2, fc=LEG, ec="none", zorder=3))
    if uncut:
        ax.plot([xl, xl], [zl - drop, zl - uncut], color=LEG, lw=1.6, ls=(0, (2.5, 2)), zorder=3)
    xw = xl + LEG_W / 2 + 0.25                                    # middle of the wire, which lies against the leg
    if wire:
        ax.add_patch(Rectangle((xw - WIRE_W / 2, zl - wire), WIRE_W, wire - drop - 0.3, fc=RED, ec="none", zorder=2))
        if joint:                                                 # the bare end along the leg, with solder over both
            ax.add_patch(Rectangle((xw - 0.25, zl - drop - 0.3), 0.5, drop - 0.7, fc=COPPER, ec="none", zorder=3))
            ax.add_patch(FancyBboxPatch((xl - 0.1, zl - drop + 0.35), xw + 0.2 - xl, drop - 1.6,
                                        boxstyle="round,pad=0.12,rounding_size=0.3", fc="#e6e8eb", ec="#8a8f96", lw=0.8,
                                        zorder=4))
    if sleeve_at is not None:
        across, length = SLEEVE
        ax.add_patch(Rectangle((xw - 0.25 - across / 2, zl - sleeve_at - length), across, length, fc=SLEEVE_INK, ec=INK,
                               lw=0.9, zorder=5))
    return xl, zl


def hall_make():
    wide, long, thick = P.HALL
    pitch = P.HALL_LEG_PITCH
    bend, drop = P.HALL_LEG_BEND, P.HALL_LEG_DROP
    fig, axes = plt.subplots(2, 2, figsize=(13.0, 9.4))
    fig.subplots_adjust(left=0.015, right=0.99, top=0.93, bottom=0.01, wspace=0.03, hspace=0.14)
    titles = ("1  Which leg is which", "2  Bend the legs, then cut them", "3  Solder a wire to each leg, then sleeve the joint",
              "4  Where it sits in the base")

    # 1. which leg is which
    ax = axes[0][0]
    panel(ax, (-8.0, 16.0), (-12.0, 4.6))
    ax.add_patch(Polygon([(-wide / 2, 0), (wide / 2, 0), (wide / 2, long - 0.5), (wide / 2 - 0.45, long),
                          (-wide / 2 + 0.45, long), (-wide / 2, long - 0.5)], closed=True, fc=BODY, ec=INK, lw=1.0, zorder=4))
    ax.text(0, long / 2, "3144", color="#f2f2f2", fontsize=FONT, ha="center", va="center", zorder=5)
    for k in (-1, 0, 1):
        ax.add_patch(Rectangle((k * pitch - LEG_W / 2, -8.5), LEG_W, 8.5, fc=LEG, ec="none", zorder=3))
        ax.text(k * pitch, -9.0, str(k + 2), ha="center", va="top", fontsize=FONT + 1, fontweight="bold")
    note(ax, 0, -11.3, "printed face toward you, legs down", ha="center", colour=NOTE)
    rows = (("1", "supply, 5 V", "red wire", RED), ("2", "ground", "black wire", BLACK), ("3", "output", "yellow wire", YELLOW))
    for i, (num, what, wire, colour) in enumerate(rows):
        y = 0.6 - 2.2 * i
        ax.text(4.6, y, num, fontsize=FONT + 1, fontweight="bold", va="center")
        ax.text(5.7, y, what, fontsize=FONT + 1, va="center")
        ax.add_patch(Rectangle((10.6, y - 0.3), 1.8, 0.6, fc=colour, ec="none"))
        ax.text(12.8, y, wire, fontsize=FONT + 1, va="center")
    note(ax, 4.6, -6.6, "The body is 4.1 mm wide, 3.0 mm tall\nand 1.5 mm thick. The legs are\n1.27 mm apart.", colour=NOTE)

    # 2. bend and cut
    ax = axes[0][1]
    panel(ax, (-6.5, 16.6), (-11.0, 4.4))
    xl, zl = side_view(ax, uncut=9.5)
    note(ax, -long / 2, 2.4, "printed face up", ha="center", colour=NOTE)
    pointer(ax, (-long / 2, 1.8), (-long / 2, 0.0), colour=NOTE)
    dimension(ax, (0.0, zl + 1.5), (xl, zl + 1.5), "about %.0f mm" % bend, offset=(0.0, 0.9))
    dimension(ax, (xl + 1.3, zl), (xl + 1.3, zl - drop), "%.0f mm" % drop, offset=(0.4, 0.0), ha="left")
    note(ax, xl + 1.0, zl - drop - 2.6, "cut the rest off", colour=NOTE)
    pointer(ax, (xl + 0.9, zl - drop - 2.6), (xl + 0.05, zl - drop - 2.6), colour=NOTE)
    note(ax, 6.6, -1.0, "Bend all three down together,\naway from the printed face,\nabout %.0f mm from the body.\n\n"
                        "Hold them with flat pliers between\nthe body and the bend, so that the\nbending does not pull on the body.\n\n"
                        "Then cut them, so that %.0f mm is\nleft below the bend." % (bend, drop), va="center")

    # 3. solder and sleeve
    ax = axes[1][0]
    panel(ax, (-13.5, 21.3), (-19.5, 3.0))
    across, length = SLEEVE
    xl, zl = side_view(ax, wire=12.9, joint=True)
    xw = xl + LEG_W / 2 + 0.25
    z_wait = zl - drop - 1.6                                    # the upper end of the sleeve while it waits on the wire
    ax.add_patch(Rectangle((xw - 0.25 - across / 2, z_wait - length), across, length, fc=SLEEVE_INK, ec=INK, lw=0.9,
                           zorder=5))
    note(ax, -4.4, zl - 2.6, "strip 3 mm, lay the\nbare end along the\nleg, and solder it", ha="right", colour=NOTE)
    pointer(ax, (-4.1, zl - 2.6), (xl + 0.2, zl - 2.6), colour=NOTE)
    note(ax, -4.4, z_wait - length / 2, "heat-shrink, %.0f mm\nlong: slip it onto\nthe wire before\nyou solder" % length,
         ha="right", colour=NOTE)
    pointer(ax, (-4.1, z_wait - length / 2), (xw - 0.25 - across / 2, z_wait - length / 2), colour=NOTE)
    xr, zr = side_view(ax, x0=9.0, wire=12.9, sleeve_at=0.5)
    xa = xr + 2.9
    ax.add_patch(FancyArrowPatch((xa, zr - drop - 4.6), (xa, zr - 1.4), arrowstyle="-|>", mutation_scale=16, lw=1.6,
                                 color=INK))
    note(ax, xa + 0.8, zr - 4.0, "then push the\nsleeve up to\nthe bend and\nshrink it", colour=NOTE)
    note(ax, 4.0, -16.3, "The same for all three legs.", ha="center")

    # 4. in the base, seen from behind the back wall, which is cut away
    ax = axes[1][1]
    back, _ = P.HALL_POST
    top = 0.0                                                   # the top of the post
    face = top - (P.HALL_Z - P.HALL_FACE_Z)
    floor = top - (P.HALL_Z - P.Z_FLOOR)
    x_stop = -long                                              # the closed end of the pocket; the leg end of the body is at 0
    x_post0, x_post1 = x_stop - back, -P.HALL_OVERHANG
    left, right = -16.4, 20.2
    panel(ax, (left, right), (floor - 5.4, floor - 5.4 + 23.7))
    ax.add_patch(Rectangle((left, floor - 5.4), right - left, 5.4, fc=PLASTIC, ec="none", zorder=1))
    ax.add_patch(Polygon([(x_post0, floor), (x_post0, top), (x_stop, top), (x_stop, top - P.HALL_POCKET_DEPTH),
                          (x_post1, top - P.HALL_POCKET_DEPTH), (x_post1, floor)], closed=True, fc=PLASTIC, ec=INK, lw=1.0,
                         zorder=2))
    ax.plot([left, x_post0], [floor, floor], color=INK, lw=1.0, zorder=2)
    ax.plot([x_post1, right], [floor, floor], color=INK, lw=1.0, zorder=2)
    # the hole in the back wall lies in front of this view: 8 mm along from the middle of the sensor
    hx, hz, hr = P.HALL_CABLE_HOLE[0] - long / 2, floor + P.HALL_CABLE_HOLE[1], P.HALL_CABLE_HOLE[2] / 2
    ax.add_patch(Circle((hx, hz), hr, fc="white", ec=INK, lw=1.0, ls=(0, (4, 3)), zorder=1))
    xl, zl = side_view(ax, z_face=face, sleeve_at=0.5)
    xw = xl + LEG_W / 2 + 0.25
    z_end = zl - 0.5 - SLEEVE[1]                                # the lower end of the sleeves
    wire = Path([(xw, z_end + 0.6), (xw, z_end - 0.2), (xw, z_end - 1.2), (xw + 1.3, z_end - 1.2), (hx - 0.3, hz - 0.6)],
                [Path.MOVETO, Path.LINETO, Path.CURVE3, Path.CURVE3, Path.LINETO])
    ax.add_patch(PathPatch(wire, fc="none", ec=RED, lw=WIRE_W * mm_to_points(ax), capstyle="round", joinstyle="round",
                           zorder=2))
    mag_d, mag_t = P.MAGNET
    z_mag = top + P.HALL_GAP
    ax.add_patch(Rectangle((-long / 2 - 4.6, z_mag), 9.2, 3.4, fc="#d9534f", ec=INK, lw=1.0, zorder=2))
    ax.add_patch(Rectangle((-long / 2 - mag_d / 2, z_mag), mag_d, mag_t, fc="#8d9299", ec=INK, lw=1.0, zorder=3))
    note(ax, -long / 2, z_mag + 2.5, "mirror clamp", ha="center", colour="white", size=FONT - 1)
    dimension(ax, (-long / 2, face), (-long / 2, z_mag), "")
    xn = 9.3
    note(ax, xn, top + 6.05, "magnet, when the\nmirror is at home", colour=NOTE)
    pointer(ax, (xn - 0.2, top + 6.05), (-long / 2 + mag_d / 2 - 0.5, z_mag + 0.8), colour=NOTE)
    note(ax, xn, top + 1.9, "%.1f mm from the magnet\nto the sensor's face" % (P.ROTOR_BOTTOM - P.HALL_FACE_Z), colour=NOTE)
    pointer(ax, (xn - 0.2, top + 1.9), (-long / 2 + 0.15, (face + z_mag) / 2), colour=NOTE)
    # the legs are bare from the body to the sleeves, and the magnet passes over them
    note(ax, xn, top - 2.2, "bare legs: cover them\nonce the sensor is in", colour=NOTE)
    pointer(ax, (xn - 0.2, top - 2.2), (xl + LEG_W / 2 + 0.05, zl - 0.15), colour=NOTE)
    note(ax, xn, top - 5.5, "the three sleeves", colour=NOTE)
    pointer(ax, (xn - 0.2, top - 5.5), (xw - 0.25 + SLEEVE[0] / 2, top - 5.5), colour=NOTE)
    note(ax, xn, hz - 1.3, "hole in the back wall:\nthe wires leave by it", colour=NOTE)
    pointer(ax, (xn - 0.2, hz - 1.3), (hx + hr * 0.82, hz - 1.3), colour=NOTE)
    note(ax, -6.4, top + 0.8, "closed end of the\npocket: the sensor\nis pushed against it", ha="right", colour=NOTE)
    pointer(ax, (-6.2, top + 0.8), (x_stop, top - 0.8), colour=NOTE)
    note(ax, -6.4, top - 4.4, "a small drop of\nglue under the body", ha="right", colour=NOTE)
    pointer(ax, (-6.2, top - 4.4), (-long / 2 - 0.3, top - P.HALL_POCKET_DEPTH), colour=NOTE)
    note(ax, -6.4, floor + 2.2, "post", ha="right", colour=NOTE)
    pointer(ax, (-6.2, floor + 2.2), (x_post0 + 0.8, floor + 2.2), colour=NOTE)
    note(ax, left + 0.6, floor - 1.6, "floor of the scan chamber")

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
    # The previous build's board notes name one more pin between the two rows: DIAG, in the top row, 5.08 mm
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


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    hall_make()
    wiring()
    print("wrote docs/img/hall_make.png and docs/img/wiring.png")
