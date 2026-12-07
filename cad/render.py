"""Pictures of the assembly, drawn from the meshes that cad/build.py leaves in
cad/renders/_meshes/. Needs pyvista, and a display: on a headless machine run

    xvfb-run -a python cad/render.py
"""
import json
import os
import sys
import types

import numpy as np
import pyvista as pv
import vtk

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import parameters as P  # noqa: E402

SUFFIX = "" if P.GRATING_LPMM == 500 else "_%d" % P.GRATING_LPMM
MESHES = os.path.join(HERE, "renders", "_meshes" + SUFFIX)
OUT = os.path.join(HERE, "renders")

PRINTED = "#e8a33d"
COLOURS = {
    "base": "#c7ccd1", "lid": "#9aa3ad", "core_block": PRINTED, "slit_clamp": "#3d7fc4",
    "camera_plate": "#3d7fc4", "grating_cartridge_film": "#4caf6e", "motor_plate": "#3d7fc4",
    "port_plug": "#3d7fc4",
    "objective_lens": "#2b2b2b", "collimator_lens": "#2b2b2b", "camera_lens": "#2b2b2b",
    "slit_disc": "#111111", "long_pass_filter": "#f2c200", "camera_board": "#1f6b3a",
    "stepper_motor": "#55595e", "hall_sensor": "#111111", "hall_arm": PRINTED, "mirror_clamp": "#d9534f",
    "mirror": "#bfe3f2", "magnet": "#888888", "fit_coupon": PRINTED,
}


def load():
    """The meshes of the last build. The stand-in for the hall sensor's legs and wires that the build
    checks its clearances with is left out: hall_drawn() draws them on the hall arm, wire by wire."""
    meshes = {}
    for f in sorted(os.listdir(MESHES)):
        name = f[:-4]
        key = name[:-len(SUFFIX)] if SUFFIX and name.endswith(SUFFIX) else name
        if key != "hall_wires":
            meshes[key] = pv.read(os.path.join(MESHES, f))
    return meshes


def ray_paths():
    """Polylines of the light path (assembly frame), from optics/results."""
    f = os.path.join(os.path.dirname(HERE), "optics", "results", "rays_%d.json" % P.GRATING_LPMM)
    if not os.path.exists(f):
        return []
    return json.load(open(f))


def _cut(mesh, clip):
    """Cut a closed mesh with one plane or several and close the cut. clip is (axis, value, keep)
    with keep '+' or '-', or a list of those. Gives back the surface that is left and the faces
    of the cut on their own (None if the mesh is not touched)."""
    clips = [clip] if isinstance(clip[0], str) else list(clip)
    planes = vtk.vtkPlaneCollection()
    for axis, val, keep in clips:
        i = "xyz".index(axis)
        lo, hi = mesh.bounds[2 * i], mesh.bounds[2 * i + 1]
        if (keep == "-" and hi <= val) or (keep == "+" and lo >= val):
            continue                               # wholly on the kept side of this plane
        if (keep == "-" and lo >= val) or (keep == "+" and hi <= val):
            return None, None                      # wholly cut away
        normal, origin = [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]
        normal[i] = 1.0 if keep == "+" else -1.0   # clip_closed_surface keeps the side the normal points to
        origin[i] = val
        plane = vtk.vtkPlane()
        plane.SetNormal(normal)
        plane.SetOrigin(origin)
        planes.AddItem(plane)
    if planes.GetNumberOfItems() == 0:
        return mesh, None
    f = vtk.vtkClipClosedSurface()
    f.SetInputData(mesh.clean())
    f.SetClippingPlanes(planes)
    f.SetScalarModeToLabels()                      # marks the new faces, so that they can be told from the old
    f.Update()
    out = pv.wrap(f.GetOutput())
    new = np.asarray(out.cell_data["Labels"]) > 0
    out.cell_data.remove("Labels")
    if not new.any():
        return out, None
    return out.remove_cells(np.where(new)[0]), out.remove_cells(np.where(~new)[0])


def _darker(colour, k=0.78):
    c = colour.lstrip("#")
    return "#%02x%02x%02x" % tuple(int(int(c[i:i + 2], 16) * k) for i in (0, 2, 4))


def scene(meshes, hide=(), clip=None, opacity=None, rays=False, size=(1800, 1200), plotter=None):
    """clip = (axis, value, keep) with keep '+' or '-', or a list of them. The faces of a cut are
    drawn a shade darker than the part. With a plotter, the parts are added to the view of it
    that is active."""
    p = plotter or pv.Plotter(off_screen=True, window_size=size)
    p.set_background("white")
    opacity = opacity or {}
    for name, m in meshes.items():
        if name in hide:
            continue
        cut = None
        if clip:
            m, cut = _cut(m, clip)
            if m is None or m.n_points == 0:
                continue
        col = COLOURS.get(name, "#bbbbbb")
        shade = dict(opacity=opacity.get(name, 1.0), smooth_shading=False, specular=0.15, ambient=0.3, diffuse=0.75)
        p.add_mesh(m, color=col, **shade)
        if cut is not None and cut.n_cells:
            p.add_mesh(cut, color=_darker(col), **shade)
        if opacity.get(name, 1.0) > 0.6:
            e = m.extract_feature_edges(feature_angle=35)
            if e.n_points:
                p.add_mesh(e, color="#222222", line_width=1)
            if cut is not None and cut.n_cells:
                e = cut.clean().extract_feature_edges(boundary_edges=True, feature_edges=False, manifold_edges=False,
                                                      non_manifold_edges=False)
                if e.n_points:
                    p.add_mesh(e, color="#000000", line_width=2)
    if rays:
        lift = np.array([0.0, 0.0, 0.4])
        for r in ray_paths():
            pts = np.array(r["points"], dtype=float) + lift
            p.add_mesh(pv.lines_from_points(pts), color=r["colour"], line_width=2.5)
    p.enable_parallel_projection()
    return p


# name: (label, where it goes (L, R: beside the part, B: under it, C: on its face), nudge along X, nudge along Z)
LABELS = {
    "lid": ("lid", "R", 0, 0), "slit_clamp": ("slit clamp", "R", 0, 0), "slit_disc": ("slit", "R", 0, 0),
    "core_block": ("core block", "C", 0, 2), "collimator_lens": ("25 mm lens\n(collimator)", "R", 1, -3),
    "objective_lens": ("12 mm lens\n(objective)", "L", 0, 0),
    "long_pass_filter": ("long-pass filter", "R", 0, 0), "grating_cartridge_film": ("grating cartridge", "R", 3, 0),
    "stepper_motor": ("NEMA 8 motor", "L", 0, 0), "motor_plate": ("motor plate", "L", 0, 0),
    "mirror_clamp": ("mirror clamp\nand mirror", "L", 0, -4), "port_plug": ("port plug", "L", 0, 0),
    "hall_arm": ("hall arm, with the\nhall sensor", "L", -6, -13.5),
    "camera_plate": ("camera plate", "B", 0, 0), "camera_board": ("USB camera with\nthe 16 mm lens", "R", 5, 0),
    "base": ("base", "B", 0, 0),
}


def exploded(meshes):
    """Every part lifted out the way it goes in, with its name beside it."""
    d, _ = P.arm_vectors()
    up, arm, x = np.array([0, 0, 1.0]), np.array([d[0], d[1], 0.0]), np.array([1.0, 0, 0])
    head = 78 * up                         # motor, its plate, the mirror and the hall arm go in as one piece
    move = {
        "lid": 150 * up,
        "core_block": 44 * up, "collimator_lens": 44 * up, "objective_lens": 44 * up - 22 * x,
        "slit_disc": 84 * up, "slit_clamp": 102 * up,
        "long_pass_filter": 131 * up, "grating_cartridge_film": 74 * up,
        "mirror_clamp": head, "mirror": head, "magnet": head, "motor_plate": head, "stepper_motor": head,
        "hall_arm": head, "hall_sensor": head,
        "camera_plate": 24 * arm, "camera_board": 46 * arm, "camera_lens": 46 * arm,
        "port_plug": -16 * x,
    }
    moved = {}
    for name, m in meshes.items():
        m = m.copy()
        m.translate(move.get(name, 0 * up), inplace=True)
        moved[name] = m
    p = scene(moved, size=(2000, 1700))
    hall_drawn(p, wires="arm", move=head)
    side = {"L": ([], []), "R": ([], []), "B": ([], []), "C": ([], [])}
    for name, (text, where, dx, dz) in LABELS.items():
        if name not in moved:
            continue
        b = moved[name].bounds
        ym, zm = (b[2] + b[3]) / 2, (b[4] + b[5]) / 2
        # L and R: beside the part. B: under it. C: on its face toward the viewer, where there is no room beside it
        at = {"L": [b[0] - 4, ym, zm], "R": [b[1] + 4, ym, zm], "B": [(b[0] + b[1]) / 2, b[2], b[4] - 9],
              "C": [(b[0] + b[1]) / 2, b[2], zm]}[where]
        side[where][0].append([at[0] + dx, at[1], at[2] + dz])
        side[where][1].append(text)
        if name == "hall_arm":             # its name stands lower than the arm's middle, clear of the clamp: a line joins the two
            y = b[2] - 8.0
            side[where][0][-1][1] = y
            p.add_mesh(pv.lines_from_points(np.array([[at[0] + dx + 1.5, y, at[2] + dz], [b[0] + 9.5, y, at[2] + dz]])),
                       color="#222222", line_width=1.5)
    for where, just in (("L", "right"), ("R", "left"), ("B", "center"), ("C", "center")):
        pts, txt = side[where]
        if pts:
            p.add_point_labels(np.array(pts), txt, font_size=24, text_color="black", shape=None,
                               show_points=False, always_visible=True, justification_horizontal=just,
                               justification_vertical="center")
    return p


def shot(p, name, direction, up=(0, 0, 1), zoom=1.3):
    p.view_vector(direction, viewup=up)
    p.camera.zoom(zoom)
    p.screenshot(os.path.join(OUT, name + SUFFIX + ".png"))
    p.close()


def frame(p, middle, seen_from, up, half_height):
    """Set the camera by hand, for the pictures that carry names: what is in
    the middle of the picture, the direction it is seen from, and half the
    height of the picture in mm."""
    middle, seen_from = np.array(middle, float), np.array(seen_from, float)
    p.camera.focal_point = middle
    p.camera.position = middle + 500 * seen_from / np.linalg.norm(seen_from)
    p.camera.up = up
    p.enable_parallel_projection()
    p.camera.parallel_scale = half_height
    p.camera.clipping_range = (1.0, 2000.0)


def callouts(p, items, place, font=22, gap=1.5, colour="black"):
    """Names beside a flat view, each with a thin line to the thing it names.
    items: (text, point on the part or None for no line, where the text goes, 'left' or 'right':
    the side of the text that the line arrives at). The points are pairs in the plane of the
    picture, and place() turns a pair into a point in space in front of everything else.
    A line to a thing on the far side of its own text would run through the words, so it starts
    under or over the near end of the text instead. That needs the height of a line of text in
    the picture's own units, which is known when place() belongs to a View."""
    view, line = getattr(place, "__self__", None), None
    if isinstance(view, View):
        _, y0, _, y1 = p.renderer.GetViewport()
        line = font * 2.0 * view.half_height / (p.window_size[1] * (y1 - y0))
    for just in ("left", "right"):
        sel = [it for it in items if it[3] == just]
        if sel:
            p.add_point_labels(np.array([place(*it[2]) for it in sel]), [it[0] for it in sel], font_size=font,
                               text_color=colour, shape=None, show_points=False, always_visible=True,
                               justification_horizontal=just, justification_vertical="center")
    for text, at, text_at, just in items:
        if at is None:
            continue
        sign = -1.0 if just == "left" else 1.0
        end = (text_at[0] + sign * gap, text_at[1])
        if line and (at[0] - text_at[0]) * sign < 0:          # the thing lies on the far side of the text
            half = (text.count("\n") + 1) * line / 2 + 0.35 * line
            end = (text_at[0] - sign * 1.5 * line, text_at[1] + (half if at[1] > text_at[1] else -half))
        p.add_mesh(pv.lines_from_points(np.array([place(*at), place(*end)])), color="#222222", line_width=1.5)
        p.add_mesh(pv.PolyData(np.array([place(*at)])), color="#222222", point_size=7, render_points_as_spheres=True)


def section_top(meshes):
    """Cut at the optical axis, seen from above, with the light path and the names of the parts and walls."""
    p = scene(meshes, hide=("lid",), clip=("z", 0.0, "-"), rays=True, size=(1800, 1280))
    hall_drawn(p, ties=False)
    ax = P.arm_point                                   # a point on the camera arm: (along it, sideways)
    lens = ax(P.CAM_LENS_STANDOFF + 6.0, 4.5)
    sensor = ax(P.ARM_TO_SENSOR, 0.0)
    cam_wall = ax((P.U_WALL + P.U_PLATE) / 2, 16.0)
    rest = ax(sum(P.REST_U) / 2, -P.REST_OD / 2 + 1.0)
    top, low = 30.0, -38.0                             # the two rows the names stand in, above and below the base
    items = [
        ("light from the scene", (P.X_MIRROR + 1.0, 46.0), (P.X_MIRROR + 12.0, 52.0), "left"),
        ("scan window", (P.X_MIRROR + 10.0, P.Y_FENCE + 1.5), (P.X_MIRROR + 12.0, 42.0), "left"),
        ("scan mirror", (P.X_MIRROR - 3.5, 3.0), (P.X_MIRROR - 22.0, 34.0), "right"),
        ("scan chamber", (P.X_CHAMBER + 13.0, 15.4), (P.X_CHAMBER - 6.5, 44.0), "right"),
        ("end wall", (P.X_CHAMBER - 1.5, 13.5), (P.X_CHAMBER - 6.5, 20.0), "right"),
        ("port, closed\nby its plug", (P.X_CHAMBER - 2.5, -8.5), (P.X_CHAMBER - 6.5, -34.0), "right"),
        ("hall sensor,\non its arm", (P.SENSOR_X - 1.0, P.SENSOR_Y), (P.X_CHAMBER - 6.5, -15.0), "right"),
        ("hall arm, and\nthe three wires", (P.HALL_ARM_X - 3.5, P.Y_BACK + P.HALL_ARM_BACK_GAP + 3.2),
         (P.X_CHAMBER - 6.5, -44.0), "right"),
        ("partition", (P.X_PARTITION + 1.5, 12.0), (P.X_PARTITION - 2.4, top), "left"),
        ("front wall", (-6.0, P.Y_FENCE + 1.5), (-10.0, top), "left"),
        ("slit", (P.X_DATUM, 8.0), (4.0, top + 9.0), "left"),
        ("25 mm lens\n(collimator)", (22.0, 6.0), (16.0, top), "left"),
        ("filter", (P.X_FILTER_SLOT + 1.8, 5.5), (33.0, top + 9.0), "left"),
        ("grating", (P.X_GRATING - 1.5, 9.0), (43.0, top), "left"),
        ("16 mm lens", lens, (lens[0] + 6.0, top + 9.0), "left"),
        ("sensor", sensor, (sensor[0] + 9.0, sensor[1] + 26.0), "left"),
        ("camera wall", cam_wall, (cam_wall[0] + 9.0, cam_wall[1] + 14.0), "left"),
        ("12 mm lens\n(objective)", (P.X_OBJ_FRONT + 6.0, -5.0), (P.X_PARTITION + 1.9, low + 4.0), "right"),
        ("core block", (8.0, -13.0), (2.0, low - 7.0), "left"),
        ("back wall", (24.0, P.Y_BACK - 1.5), (20.0, low), "left"),
        ("grating wall", ((P.X_GWALL_FRONT + P.X_GWALL_REAR) / 2, -19.0), (36.0, low - 7.0), "left"),
        ("lens rest", rest, (rest[0] + 6.0, low - 4.0), "left"),
    ]
    callouts(p, items, lambda a, b: (a, b, 60.0))
    frame(p, (9.0, 7.5, 0.0), (0, 0, 1), (0, 1, 0), 63.0)
    p.screenshot(os.path.join(OUT, "section_top" + SUFFIX + ".png"))
    p.close()


def _solid_at(mesh, points):
    """True for each point that lies inside the closed mesh."""
    found = pv.PolyData(np.array(points, float)).select_interior_points(mesh)
    return [bool(v) for v in found["selected_points"]]


def fit_coupon():
    """The fit coupon as it lies on the bed, seen from above, with its notches and holes named.
    The numbers are those of fit_coupon() in parts/extras.py. The script stops if the STL file
    does not have a notch, a thread or a hole where this picture says it has one."""
    mesh = pv.read(os.path.join(HERE, "stl", "fit_coupon.stl"))
    length, height, thick = 54.0, 28.0, 8.0                 # along the row of threads, across it, through it
    threads = [9.5 + 17.5 * k for k in range(3)]            # along the coupon, from the end with one notch
    thread_h, hole_h = 18.0, 5.0                            # across the coupon, from the edge without notches
    blocks = ("core_block_tight.stl", "core_block.stl", "core_block_loose.stl")
    count = ("one notch", "two notches", "three notches")
    fit = ("the tight thread, 0.2 mm", "the middle thread, 0.3 mm", "the loose thread, 0.4 mm")
    holes = ("M3 insert,\nto practise", "M2 insert,\nto practise", "M3 screw:\ngoes through")

    # the STL lies flat and centred: its x runs across the coupon from the notched edge, its y along it
    def place(a, b, lift=20.0):
        """a along the coupon and b across it, both from the coupon's corner, to a point over the bed."""
        return (height / 2 - b, a - length / 2, lift)

    notches = [(y - 2.0 + 2.0 * n, height - 0.5) for k, y in enumerate(threads) for n in range(k + 1)]
    lands = [(y + 2.0 * k + 1.0, height - 0.5) for k, y in enumerate(threads)]      # just past the last notch
    empty = notches + [(y, thread_h) for y in threads] + [(y, hole_h) for y in threads]
    mid = thick / 2
    if any(_solid_at(mesh, [place(a, b, mid) for a, b in empty])) or \
            not all(_solid_at(mesh, [place(a, b, mid) for a, b in lands])):
        sys.exit("STOP: cad/stl/fit_coupon.stl no longer matches the picture of it in cad/render.py (fit_coupon). "
                 "Bring the numbers there in step with parts/extras.py.")

    p = scene({"fit_coupon": mesh}, size=(2200, 1250))
    red, font = "#c0392b", 30
    for k, y in enumerate(threads):
        a = y - 2.0 + 1.0 * k                               # the middle of this thread's group of notches
        tail, tip = height + 6.5, height + 0.9
        arrow = pv.Arrow(start=place(a, tail), direction=(1.0, 0.0, 0.0), scale=tail - tip, tip_length=0.3,
                         tip_radius=0.11, shaft_radius=0.04)
        p.add_mesh(arrow, color=red)
    for texts, b, colour, just in ((count, height + 12.6, red, "bottom"), (holes, -1.5, "black", "top")):
        p.add_point_labels(np.array([place(y, b) for y in threads]), list(texts), font_size=font, text_color=colour,
                           shape=None, show_points=False, always_visible=True, justification_horizontal="center",
                           justification_vertical=just)
    p.add_point_labels(np.array([place(y, height + 12.0) for y in threads]),
                       ["%s\n%s" % pair for pair in zip(fit, blocks)], font_size=font - 4, text_color="black",
                       shape=None, show_points=False, always_visible=True, justification_horizontal="center",
                       justification_vertical="top")
    side = [("lens thread,\nM12 x 0.5", (threads[0] - 3.0, thread_h + 3.0), (-3.0, thread_h + 3.0), "right"),
            ("small holes", (threads[0] - 1.3, hole_h), (-3.0, hole_h), "right"),
            ("the edge with\nthe notches", (length - 0.3, height - 0.3), (length + 3.0, height - 0.3), "left"),
            ("this edge\nhas none", (length - 0.3, 0.3), (length + 3.0, 0.3), "left")]
    callouts(p, side, place, font=font - 4, gap=0.7)
    frame(p, place(length / 2, height / 2 + 5.0), (0, 0, 1), (-1, 0, 0), 26.5)
    p.screenshot(os.path.join(OUT, "fit_coupon.png"))
    p.close()


# --------------------------------------------------------------------------
# The hall sensor: a bare A3144 with three wires, on its arm
# --------------------------------------------------------------------------
HALL_WIRE_COLOURS = ("#d62828", "#2b2b2b", "#f2c200")     # 5 V, ground, output: legs 1 to 3, counted from the side of the arm's screw
HALL_WIRE_R = 0.65                                        # one wire with its insulation, as drawn. The legs and the heat-shrink
                                                          # are drawn as parameters.py gives them (HALL_LEG_CUT, HALL_JOINT)
SLEEVE_COLOUR = "#3d3d3d"
TIE = "#f3f3f3"
TAPE = "#d08a1e"


def hall_numbers():
    """What the pictures need of the hall arm, worked out from parameters.py the way parts/scan_head.py
    does it, in the frame of the finished instrument."""
    n = types.SimpleNamespace()
    n.xc = P.HALL_ARM_X                                             # the arm's middle line: the sensor and the groove lie on it
    n.xl = n.xc + P.HALL_ARM_SHIFT                                  # middle line of the web below the plate, the tray and the trough
    n.yb = P.Y_BACK + P.HALL_ARM_BACK_GAP                           # its back face
    n.yf = P.Y_BACK + P.MOTOR_PLATE_FIT + P.NOTCH[2]                # the front face of the web
    n.x0, n.x1 = P.HALL_X + P.NOTCH[0] + P.HALL_ARM_FIT, P.HALL_X + P.NOTCH[1]      # the web in the notch, and the tower
    n.hw = P.HALL_ARM_WEB_W / 2
    n.zp = P.PLATE_SEAT_Z + P.MOTOR_PLATE_T                         # top of the motor plate = underside of the flange
    n.zt = P.TRAY_TOP_Z
    n.zfl = n.zt - P.HALL_ARM_TROUGH[1]                             # floor of the trough
    n.y_open, n.y_end = P.SENSOR_Y - P.HALL[1] / 2, P.SENSOR_Y + P.HALL[1] / 2      # the pocket: its open and its closed end
    n.zl = P.SENSOR_FACE_Z - P.HALL[2] / 2                          # the legs leave the body at half its thickness
    n.z_tie = P.WALL_TOP + P.HALL_ARM_TIE[0]                        # the cable tie sits from here ...
    n.z_cap = n.z_tie + P.HALL_ARM_TIE[1]                           # ... to here
    n.z_top = n.z_cap + P.HALL_ARM_CAP[0]
    n.screw = (n.xc + P.HALL_ARM_SCREW[0], n.yb + P.HALL_ARM_SCREW[1])
    return n


def _check_hall(meshes):
    """Stops the script if the hall arm of the last build has no pocket, trough, opening, groove or screw hole
    where the pictures draw them, or if the sensor of the build is not where they draw it."""
    n = hall_numbers()
    gw, gd = P.HALL_ARM_GROOVE
    tw = P.HALL_ARM_TROUGH[0]
    waist = gd - P.HALL_ARM_TIE[2]                                                  # the tower's back is set forward this far under the tie
    solid = [(n.xc, P.SENSOR_Y, n.zt - P.HALL_POCKET_DEPTH - 1.0),                  # the tray under the pocket
             (n.xc, n.y_end + 0.75, n.zt - 0.5),                                    # the closed end of the pocket
             (n.xc, n.yb + gd + 1.0, 0.0), (n.xc - gw / 2 - 0.6, n.yb + 1.0, 0.0),  # the web in front of the groove and beside it
             (n.xl - tw / 2 - 0.5, n.yf + 2.0, n.zfl + 0.5), (n.xl + tw / 2 + 0.5, n.yf + 2.0, n.zfl + 0.5),   # the trough's two walls
             (n.x0 + 0.6, n.yb + waist + 0.4, n.z_tie + 1.0),                       # the tower under the cable tie, beside the groove
             (n.screw[0] - 3.0, n.screw[1], n.zp + 1.5)]                            # the flange
    empty = [(n.xc, P.SENSOR_Y, n.zt - 0.5),                                        # the pocket
             (n.xl, n.yf + 2.0, n.zfl + 0.5), (n.xl + tw / 2 - 0.3, n.yf + 2.0, n.zfl + 0.5),
             (n.xl - tw / 2 + 0.3, n.yf + 2.0, n.zfl + 0.5),                        # the trough, from wall to wall
             (n.xl, (n.yb + n.yf) / 2, n.zfl + 1.0),                                # the opening at the foot of the web
             (n.xc, n.yb + 1.0, -10.0), (n.xc, n.yb + 1.0, 15.0),                   # the groove
             (n.xc, n.yb + 1.0, n.z_tie + 1.0),                                     # which keeps its depth under the cable tie
             (n.x0 + 0.6, n.yb + waist - 0.4, n.z_tie + 1.0),                       # the tower's back, set forward there
             (n.screw[0], n.screw[1], n.zp + 1.5)]                                  # the screw hole
    b = meshes["hall_sensor"].bounds
    want = (P.SENSOR_X - P.HALL[0] / 2, P.SENSOR_X + P.HALL[0] / 2, n.y_open, n.y_end, P.SENSOR_FACE_Z - P.HALL[2],
            P.SENSOR_FACE_Z)
    arm = meshes["hall_arm"]
    if not all(_solid_at(arm, solid)) or any(_solid_at(arm, empty)) or max(abs(u - v) for u, v in zip(b, want)) > 0.05:
        sys.exit("STOP: the hall arm or the hall sensor of the last build no longer matches the pictures of them in "
                 "cad/render.py (hall_numbers, _check_hall). Bring them in step with parts/scan_head.py.")


def _tube(p, points, colour, radius, smooth=True):
    pts = np.array(points, float)
    line = pv.Spline(pts, 160) if smooth else pv.lines_from_points(pts)
    p.add_mesh(line.tube(radius=radius, n_sides=18), color=colour, smooth_shading=True, specular=0.2, ambient=0.3)


def _rounded(points, radius, n=10):
    """A line through the points with its corners rounded: one radius for all, or one for each corner."""
    pts = [np.array(q, float) for q in points]
    radii = [radius] * (len(pts) - 2) if np.isscalar(radius) else list(radius)
    out = [pts[0]]
    for a, b, c, r in zip(pts, pts[1:], pts[2:], radii):
        u, w = a - b, c - b
        lu, lw = float(np.linalg.norm(u)), float(np.linalg.norm(w))
        u, w = u / lu, w / lw
        ang = float(np.arccos(np.clip(u @ w, -1.0, 1.0)))             # the angle between the two runs that meet at b
        if ang > np.pi - 1e-3 or r <= 0:
            out.append(b)
            continue
        d = min(r / np.tan(ang / 2), 0.45 * lu, 0.45 * lw)            # from the corner to where the arc begins
        r = d * np.tan(ang / 2)
        mid = (u + w) / np.linalg.norm(u + w)
        centre = b + mid * (r / np.sin(ang / 2))
        v0, v1 = b + u * d - centre, b + w * d - centre
        for t in np.linspace(0.0, 1.0, n + 1):
            v = (1 - t) * v0 + t * v1
            out.append(centre + v / np.linalg.norm(v) * r)
    out.append(pts[-1])
    return np.array(out)


def _block(p, lo, hi, colour, opacity=1.0, edges=True):
    """A box between two corners."""
    lo, hi = np.array(lo, float), np.array(hi, float)
    m = pv.Cube(center=(lo + hi) / 2, x_length=hi[0] - lo[0], y_length=hi[1] - lo[1], z_length=hi[2] - lo[2]).triangulate()
    p.add_mesh(m, color=colour, opacity=opacity, smooth_shading=False, ambient=0.4)
    if edges:
        p.add_mesh(m.extract_feature_edges(feature_angle=35), color="#222222", line_width=1)


def _band(p, x, y, z, t, colour, opacity=1.0, edges=True):
    """A band of thickness t round the box x, y, z: (from, to) each. It stands outside the box."""
    for lo, hi in (((x[0] - t, y[0] - t, z[0]), (x[1] + t, y[0], z[1])), ((x[0] - t, y[1], z[0]), (x[1] + t, y[1] + t, z[1])),
                   ((x[0] - t, y[0], z[0]), (x[0], y[1], z[1])), ((x[1], y[0], z[0]), (x[1] + t, y[1], z[1]))):
        _block(p, lo, hi, colour, opacity, edges)


def hall_drawn(p, wires="all", ties=True, tape=False, move=(0.0, 0.0, 0.0)):
    """The hand-made part of the hall sensor, drawn into a picture: the three straight legs, the heat-shrink
    over the three soldered joints in the trough of the arm, the three wires through the opening at the foot
    of the web and up the groove in its back, and the cable tie under the cap. wires: "all" for the finished
    instrument, where they go on over the back wall and down to the table, or "arm" for an arm that is not in
    the base, where they end a little above the tower. tape: the turn of tape that keeps the wires in the
    groove. move: where the arm is drawn, away from its place in the instrument."""
    n = hall_numbers()
    move = np.array(move, float)
    legs = P.HALL_LEG_CUT
    start, length, across = P.HALL_JOINT
    rs = across / 2
    r = HALL_WIRE_R
    ys0, ys1 = n.y_open - start, n.y_open - start - length          # the sleeves: from and to
    zs = n.zfl + rs                                                 # they lie on the floor of the trough, side by side
    zw = n.zfl + r + 0.1
    y_in = n.yb + P.HALL_ARM_GROOVE[1] - r - 0.1                    # the wires lie against the floor of the groove
    y_down = P.Y_BACK - P.WALL_T - 3.0                              # where they come down outside the back wall
    table = P.Z_BED + 0.75
    for k, colour in zip((-1, 0, 1), HALL_WIRE_COLOURS):
        x0, x1, x2 = n.xc + k * P.HALL_LEG_PITCH, n.xl + k * across, n.xc + k * 2.2 * r
        leg = [(x0, n.y_open, n.zl), (x0, n.y_open - 0.4, n.zl), (x1, ys0 - 0.1, zs), (x1, n.y_open - legs, zs)]
        _tube(p, np.array(leg) + move, "#d0d3d8", 0.22, smooth=False)
        sleeve = pv.Cylinder(center=np.array((x1, (ys0 + ys1) / 2, zs)) + move, direction=(0, 1, 0), radius=rs,
                             height=length, resolution=28).triangulate()
        p.add_mesh(sleeve, color=SLEEVE_COLOUR, smooth_shading=False, specular=0.1, ambient=0.35)
        p.add_mesh(sleeve.extract_feature_edges(feature_angle=35), color="#111111", line_width=1)
        # out of its sleeve, through the opening while it turns toward the middle and upward, then up the groove
        path = [(x1, ys1 + 1.5, zs), (x1, ys1 - 0.1, zs), (x2, y_in, zw + 0.4)]
        radii = [0.6, 1.6]
        if wires == "all":
            over = n.z_top + 3.0
            path += [(x2, y_in, over), (x2, y_down, over), (x2, y_down, table), (x2, y_down - 26.0, table)]
            radii += [2.6, 2.6, 3.5]
        else:
            path += [(x2, y_in, n.z_top + 5.0), (x2, y_in - 2.5, n.z_top + 13.0)]
            radii += [6.0]
        _tube(p, _rounded(path, radii) + move, colour, r, smooth=False)
    z0, z1 = n.z_tie + 0.25, n.z_cap - 0.25
    if ties:
        t = 0.7
        x, y = (n.x0, n.x1), (y_in - r, n.yf)                       # round the tower and over the three wires
        for lo, hi in (((x[0] - t, y[0] - t, z0), (x[1] + t, y[0], z1)), ((x[0] - t, y[1], z0), (x[1] + t, y[1] + t, z1)),
                       ((x[0] - t, y[0], z0), (x[0], y[1], z1)), ((x[1], y[0], z0), (x[1] + t, y[1], z1)),
                       ((x[1] + t, n.yb + 0.2, z0 - 0.5), (x[1] + t + 3.2, n.yf - 0.2, z1 + 0.5))):      # and its head
            _block(p, np.array(lo) + move, np.array(hi) + move, TIE)
    if tape:
        zt0 = n.zt + 5.0
        _band(p, (n.xl - n.hw + move[0], n.xl + n.hw + move[0]), (n.yb + move[1], n.yf + move[1]),
              (zt0 + move[2], zt0 + 6.0 + move[2]), 0.15, TAPE, edges=False)


def hall_sensor(meshes):
    """Section 3 of docs/assembly.md: the hall sensor on its arm, as it is made on the bench."""
    _check_hall(meshes)
    n = hall_numbers()
    font = 26
    p = pv.Plotter(off_screen=True, window_size=(2400, 1400), shape="1|2", splitting_position=0.6, border=False)
    arm = {"hall_arm": meshes["hall_arm"], "hall_sensor": meshes["hall_sensor"]}
    start, length, across = P.HALL_JOINT
    rs = across / 2
    zs = n.zfl + rs

    # 1. the tray, close up, seen from the front and from above. From the front, the side of the flange's
    #    screw hole is on the right
    p.subplot(0)
    scene(arm, plotter=p)
    hall_drawn(p, wires="arm")
    v = View((n.xc, P.SENSOR_Y - 3.5, n.zt - 1.0), (-0.42, 1.0, 0.95), (0, 0, 1), 14.5)
    side = across
    callouts(p, [
        ("the opening: the wires go\nthrough it to the back", v.at((n.xc + 1.5, n.yf, n.zfl + 2.9)), (-6.6, 11.0), "right"),
        ("yellow: the output, leg 3", v.at((n.xl + 0.85 * side, n.y_open - start - length - 0.5, zs + 0.2)), (-6.6, 6.0), "right"),
        ("the three legs, straight,\ntheir ends spread a little", v.at((n.xc + P.HALL_LEG_PITCH, n.y_open - 0.7, n.zl)),
         (-6.6, 1.0), "right"),
        ("the sensor in its pocket,\nprinted face up", v.at((P.SENSOR_X + 1.0, P.SENSOR_Y, P.SENSOR_FACE_Z)), (-6.6, -4.5), "right"),
        ("the closed end of the pocket,\nat the tip of the tray: push\nthe sensor against it",
         v.at((n.xc, n.y_end + 0.1, n.zt - 0.6)), (-6.6, -10.5), "right"),
    ], v.place, font=font, gap=0.5)
    callouts(p, [
        ("web", v.at((n.xc - 2.5, n.yf, n.zt + 8.0)), (7.0, 12.0), "left"),
        ("red: 5 V, leg 1. On the side\nof the flange's screw hole", v.at((n.xl - 0.85 * side, n.y_open - start - length - 0.5, zs + 0.2)),
         (7.0, 6.5), "left"),
        ("heat-shrink over each joint,\npressed down into the trough", v.at((n.xl - side, n.y_open - start - 1.5, zs + rs)),
         (7.0, 0.5), "left"),
        ("tray: nothing may stand\nhigher than its top", v.at((n.xl - n.hw + 0.7, P.SENSOR_Y - 0.5, n.zt)), (7.0, -5.5), "left"),
    ], v.place, font=font, gap=0.5)
    v.apply(p)

    # 2. the whole arm from the same side
    p.subplot(1)
    scene(arm, plotter=p)
    hall_drawn(p, wires="arm")
    v = View((n.xc - 2.0, -16.0, 6.0), (-0.42, 1.0, 0.5), (0, 0, 1), 33.0)
    callouts(p, [
        ("seen from the front", None, (-44.0, 28.0), "left"),
        ("tower: the cable tie\ngoes round it", v.at((n.x1 - 1.0, n.yf, n.z_tie - 2.5)), (-14.0, 17.0), "right"),
        ("this part of the web\nsits in the notch of\nthe motor plate", v.at((n.x1 - 1.0, n.yf, n.zp - 2.0)), (-14.0, 3.0), "right"),
        ("opening", v.at((n.xc + 1.5, n.yf, n.zfl + 2.9)), (-14.0, -14.0), "right"),
    ], v.place, font=font, gap=1.0)
    callouts(p, [
        ("cap", v.at((n.x0 + 1.0, n.yf, n.z_top)), (14.0, 26.0), "left"),
        ("flange, with\nthe screw hole", v.at((n.screw[0], n.screw[1], n.zp + P.HALL_ARM_FLANGE[0])), (14.0, 16.0), "left"),
        ("web", v.at((n.xc - 2.5, n.yf, -2.0)), (14.0, 2.0), "left"),
        ("tray, with the pocket at\nits tip and the trough\nbehind the pocket", v.at((n.xl - n.hw + 0.7, P.SENSOR_Y - 0.5, n.zt)),
         (14.0, -14.0), "left"),
    ], v.place, font=font, gap=1.0)
    v.apply(p)

    # 3. and from the back, where the screw hole is on the left
    p.subplot(2)
    scene(arm, plotter=p)
    hall_drawn(p, wires="arm", tape=True)
    v = View((n.xc - 2.0, -16.0, 6.0), (0.42, -1.0, 0.5), (0, 0, 1), 33.0)
    tie_z = (n.z_tie + n.z_cap) / 2
    callouts(p, [
        ("seen from the back", None, (-44.0, 28.0), "left"),
        ("cable tie under the cap,\nover the three wires", v.at((n.x0 + 1.0, n.yb - 2.0, tie_z)), (-14.0, 18.0), "right"),
        ("flange", v.at((n.xc + P.HALL_ARM_FLANGE[2] + 2.0, n.yb, n.zp + 1.5)), (-14.0, 8.0), "right"),
        ("the back: the face with\nthe groove. It lay on\nthe print bed", v.at((n.x0 + 0.5, n.yb, 2.0)), (-14.0, -3.0), "right"),
        ("one turn of tape", v.at((n.xl - n.hw, n.yb, n.zt + 8.0)), (-14.0, -15.0), "right"),
    ], v.place, font=font, gap=1.0)
    callouts(p, [
        ("the tie's head: on the\nside away from the\nscrew hole", v.at((n.x1 + 2.5, n.yb, tie_z)), (13.0, 20.0), "left"),
        ("the three wires side by\nside in the groove", v.at((n.xc + 1.4, n.yb, 6.0)), (13.0, 3.0), "left"),
        ("opening", v.at((n.xc + 2.0, n.yb, n.zfl + 1.8)), (13.0, -16.0), "left"),
    ], v.place, font=font, gap=1.0)
    v.apply(p)
    p.screenshot(os.path.join(OUT, "hall_sensor.png"))
    p.close()


# --------------------------------------------------------------------------
# One picture for each step of docs/assembly.md
# --------------------------------------------------------------------------
RED = "#c0392b"
STEEL = "#dfe2e6"
GROUPS = {"pad": "#c0392b", "plate": "#1f6fb4", "lid": "#2a9d4b", "wall": "#8e44ad", "block": "#c0392b",
          "camera": "#c0392b"}


class View:
    """A camera set by hand, with the picture's own coordinates: a to the right and b up, in mm
    from the middle of the picture."""

    def __init__(self, middle, seen_from, up, half_height):
        self.middle = np.array(middle, float)
        self.toward = np.array(seen_from, float) / np.linalg.norm(seen_from)
        right = np.cross(np.array(up, float), self.toward)
        self.right = right / np.linalg.norm(right)
        self.up = np.cross(self.toward, self.right)
        self.half_height, self._up = half_height, up

    def at(self, point):
        """Where a point in space lies in the picture."""
        q = np.array(point, float) - self.middle
        return (float(q @ self.right), float(q @ self.up))

    def place(self, a, b):
        """The point of the picture at (a, b), in front of everything else."""
        return tuple(self.middle + a * self.right + b * self.up + 300.0 * self.toward)

    def apply(self, p):
        frame(p, self.middle, self.toward, self._up, self.half_height)


def arrow(p, tail, tip, width=1.0, colour=RED):
    """An arrow from tail to tip, two points in space. width is the radius of its head in mm."""
    tail, tip = np.array(tail, float), np.array(tip, float)
    n = float(np.linalg.norm(tip - tail))
    p.add_mesh(pv.Arrow(start=tail, direction=tip - tail, scale=n, tip_length=min(0.45, 3.2 * width / n),
                        tip_radius=width / n, shaft_radius=0.36 * width / n, tip_resolution=24,
                        shaft_resolution=24), color=colour)


def screw(p, tip, axis=(0.0, 0.0, -1.0), d=3.0, length=8.0, head=(5.5, 3.0)):
    """A socket-head screw in steel. tip is the end of its thread, and axis the way it points."""
    axis, tip = np.array(axis, float) / np.linalg.norm(axis), np.array(tip, float)
    for centre, r, h in ((tip - axis * length / 2, d / 2, length),
                         (tip - axis * (length + head[1] / 2), head[0] / 2, head[1])):
        m = pv.Cylinder(center=centre, direction=axis, radius=r, height=h, resolution=32).triangulate()
        p.add_mesh(m, color=STEEL, smooth_shading=False, specular=0.3, ambient=0.35, diffuse=0.7)
        p.add_mesh(m.extract_feature_edges(feature_angle=35), color="#222222", line_width=1)


def ring(p, centre, normal, r, colour=RED, lift=0.4):
    """A flat ring round a hole of radius r, lifted off the surface the hole is in."""
    centre, normal = np.array(centre, float), np.array(normal, float)
    p.add_mesh(pv.Disc(center=centre + lift * normal, inner=r + 0.6, outer=r + 2.1, normal=normal, c_res=60),
               color=colour, lighting=False)


def insert_holes():
    """Where the fifteen heat-set inserts go: for each group a list of (mouth of the hole, the way
    the insert goes in, radius of the hole), and the part the group is in. The positions follow
    the rules of parts/base.py, parts/core_block.py and parts/camera_plate.py."""
    h = P.PILASTER / 2
    free = P.INSERT_M3_HOLE / 2 + P.PILASTER_WALL
    d, _ = P.arm_vectors()
    down, into_wall = (0.0, 0.0, -1.0), (-d[0], -d[1], 0.0)
    m3, m2 = P.INSERT_M3_HOLE / 2, P.INSERT_M2_HOLE / 2
    posts = [(P.X_CHAMBER + h, P.Y_BACK + h), (P.X_PARTITION - h, P.Y_BACK + h), (P.X_CHAMBER + h, P.Y_FENCE - h)]
    rim = [(P.X_BLOCK_FRONT + h, -P.BLOCK_HALF - P.BLOCK_SIDE_GAP - free), (P.X_GWALL_REAR + 3.0 + h, P.Y_FENCE - h),
           P.arm_point(P.U_WALL - 3.5, P.V_WALL_NEG + 3.25)]
    hp = P.CAM_HOLE_PITCH / 2
    return {
        "pad": ("base", [((x, y, P.BLOCK_BOTTOM), down, m3) for x, y in P.BLOCK_SCREWS]),
        "plate": ("base", [((x, y, P.PLATE_SEAT_Z), down, m3) for x, y in posts]),
        "lid": ("base", [((x, y, P.WALL_TOP), down, m3) for x, y in rim]),
        "wall": ("base", [((*P.arm_point(P.U_PLATE, s * P.CAM_CLAMP_V), 0.0), into_wall, m3) for s in (1, -1)]),
        "block": ("core_block", [((P.X_CLAMP_SCREW, 0.0, P.BLOCK_TOP), down, m3)]),
        "camera": ("camera_plate", [((*P.arm_point(P.ARM_TO_PCB, sv * hp), sw * hp), into_wall, m2)
                                    for sv in (-1, 1) for sw in (-1, 1)]),
    }


def _check_holes(meshes, holes):
    """Stops the script if a part has no hole where insert_holes() says it has one."""
    for group, (part, items) in holes.items():
        for mouth, way, r in items:
            mouth, way = np.array(mouth, float), np.array(way, float)
            side = np.cross(way, (0.0, 0.0, 1.0) if abs(way[2]) < 0.9 else (1.0, 0.0, 0.0))
            side /= np.linalg.norm(side)
            other = np.cross(way, side)
            round_it = [mouth + 1.0 * way + (r + 0.5) * (c * side + s * other) for c, s in ((1, 0), (-1, 0), (0, 1), (0, -1))]
            if _solid_at(meshes[part], [mouth + 2.0 * way])[0] or not all(_solid_at(meshes[part], round_it)):
                sys.exit("STOP: the %s has no insert hole at %s, where cad/render.py (insert_holes) draws one. "
                         "Bring that function in step with the parts." % (part.replace("_", " "), np.round(mouth, 2)))


def step_inserts(meshes):
    """Section 2: where the fifteen inserts go."""
    holes = insert_holes()
    _check_holes(meshes, holes)
    d, _ = P.arm_vectors()
    out = np.array([d[0], d[1], 0.0])
    font = 26
    p = pv.Plotter(off_screen=True, window_size=(2300, 1500), shape="1|3", splitting_position=0.66, border=False)

    def named(v, items):
        """Names in the colour of their group: (group, text, hole of the group the line goes to or None, where, side)."""
        for group, text, at, text_at, just in items:
            callouts(p, [(text, None if at is None else v.at(holes[group][1][at][0]), text_at, just)], v.place,
                     font=font, gap=1.5, colour=GROUPS[group])

    # the base from above
    p.subplot(0)
    scene({"base": meshes["base"]}, plotter=p)
    for group in ("pad", "plate", "lid"):
        for mouth, way, r in holes[group][1]:
            ring(p, mouth, -np.array(way), r, GROUPS[group])
    for mouth, way, r in holes["wall"][1]:                    # these two go in from the side
        arrow(p, np.array(mouth) + 13.0 * out + (0, 0, 60.0), np.array(mouth) + 1.5 * out + (0, 0, 60.0), width=1.7,
              colour=GROUPS["wall"])
    v = View((12.0, -10.0, 0.0), (0, 0, 1), (0, 1, 0), 80.0)
    named(v, [
        ("plate", "blue: the three short posts in\nthe scan chamber, 3 x M3", 2, (-78.0, 47.0), "left"),
        ("pad", "red: the two round holes in the pad, 2 x M3.\nThese end 0.2 to 0.5 mm below the surface", 1,
         (-22.0, 47.0), "left"),
        ("lid", "green: the three posts that\nreach the rim, 3 x M3", 0, (-60.0, -46.0), "left"),
        ("wall", "purple arrows: the two holes in the outside\nface of the camera wall, 2 x M3", None,
         (2.0, -46.0), "left"),
    ])
    v.apply(p)

    def small(part, group, text, seen_from, half, lift=0.4, clip=None, shift=0.0):
        """One part on its own, with its holes ringed and a line of text above it. shift moves the
        part to the right in its picture."""
        scene({part: meshes[part]}, clip=clip, plotter=p)
        mouths = np.array([m for m, _, _ in holes[group][1]])
        for mouth, way, r in holes[group][1]:
            ring(p, mouth, -np.array(way), r, GROUPS[group], lift)
        b = meshes[part].bounds if clip is None else _cut(meshes[part], clip)[0].bounds
        centre = np.array([(b[0] + b[1]) / 2, (b[2] + b[3]) / 2, (b[4] + b[5]) / 2])
        v = View(centre, seen_from, (0, 0, 1), half)
        v = View(centre + 0.14 * half * v.up - shift * v.right, seen_from, (0, 0, 1), half)
        callouts(p, [(text, None, (-0.74 * half * 782.0 / 500.0, 0.82 * half), "left")], v.place, font=font,
                 colour=GROUPS[group])
        return v, mouths

    p.subplot(1)
    v, _ = small("base", "wall", "camera wall, seen from outside: 2 x M3", out, 36.0, clip=("x", P.X_GWALL_REAR + 2.0, "+"))
    v.apply(p)
    p.subplot(2)
    v, _ = small("core_block", "block", "core block: 1 x M3 in the small hole in its top", (0.25, -1.0, 1.3), 36.0,
                 shift=16.0)                                  # the block to the right, a note to its left
    callouts(p, [("the two larger holes\nare for screw heads", v.at((P.BLOCK_SCREWS[0][0], P.BLOCK_SCREWS[0][1], P.BLOCK_TOP)),
                  (-53.0, -14.0), "left")], v.place, font=font, gap=1.5)
    v.apply(p)
    p.subplot(3)
    v, _ = small("camera_plate", "camera", "camera plate: 4 x M2 in the four standoffs", out, 36.0, lift=4.0)
    v.apply(p)
    p.screenshot(os.path.join(OUT, "step_inserts.png"))
    p.close()


def _moved(meshes, new):
    return {k: meshes[k].translate(np.array(vec, float), inplace=False) for k, vec in new.items()}


def step_core_block(meshes):
    """Section 4: what goes into the core block on the bench, and in which order."""
    up, x = np.array([0.0, 0.0, 1.0]), np.array([1.0, 0.0, 0.0])
    out_c, out_o = 30.0, 27.0                                   # how far the two lenses are drawn out of the block
    new = {"collimator_lens": out_c * x, "objective_lens": -out_o * x, "slit_disc": 38.0 * up, "slit_clamp": 52.0 * up}
    p = scene({"core_block": meshes["core_block"]}, size=(2300, 1500))
    scene(_moved(meshes, new), plotter=p)
    top = meshes["slit_clamp"].bounds[5]
    lens, obj = meshes["collimator_lens"].bounds, meshes["objective_lens"].bounds
    screw(p, (P.X_CLAMP_SCREW, 0.0, top - 8.0 + 68.0))
    arrow(p, (lens[0] + out_c - 1.5, 0.0, 0.0), (P.X_BLOCK_REAR + 2.5, 0.0, 0.0))
    arrow(p, (obj[1] - out_o + 1.5, 0.0, 0.0), (P.X_BLOCK_FRONT - 2.5, 0.0, 0.0))
    arrow(p, (0.65, 0.0, 24.5), (0.65, 0.0, 16.0))
    arrow(p, (7.8, 0.0, 62.5), (7.8, 0.0, 52.5))
    v = View((6.0, 0.0, 30.0), (0.3, -1.0, 0.45), (0, 0, 1), 62.0)
    items = [
        ("1  The 25 mm lens (collimator): one turn of\nPTFE tape, then its threaded end into the\nrear of the block",
         v.at((lens[1] + out_c - 6.0, 0.0, -8.5)), (30.0, -52.0), "left"),
        ("2  The 12 mm lens (objective): one turn of\nPTFE tape, then its thread into the front of the\nblock until its head stops. Then back it out\nthree and a half turns",
         v.at((obj[0] - out_o + 4.0, 0.0, -7.5)), (-90.0, -50.0), "left"),
        ("3  The slit: the face nearer the foil\ntoward the front of the block,\nthe slit standing upright",
         v.at((0.65, 5.0, 38.0)), (10.0, 12.0), "left"),
        ("4  The clamp: its nose hangs into the\nslot behind the disc. One M3 x 8,\ntightened gently",
         v.at((12.0, 0.0, top + 52.0 - 2.0)), (19.0, 35.0), "left"),
        ("front of the block: this end,\nthe face that lay on the print bed", v.at((P.X_BLOCK_FRONT, 0.0, P.BLOCK_TOP)),
         (-16.0, 30.0), "right"),
        ("rear of the block: the end\nnearer the small insert hole", v.at((P.X_BLOCK_REAR, -10.0, 8.0)), (24.0, -12.0),
         "left"),
    ]
    callouts(p, items, v.place, font=26, gap=1.5)
    v.apply(p)
    p.screenshot(os.path.join(OUT, "step_core_block.png"))
    p.close()


BLOCK_PARTS = ("core_block", "collimator_lens", "objective_lens", "slit_disc", "slit_clamp")
HALL_PARTS = ("hall_arm", "hall_sensor")
HEAD_PARTS = ("stepper_motor", "motor_plate", "mirror_clamp", "mirror", "magnet")
CAMERA_PARTS = ("camera_plate", "camera_board", "camera_lens")


def _keep(meshes, *groups):
    return {k: meshes[k] for g in groups for k in ((g,) if isinstance(g, str) else g)}


def step_block_in(meshes):
    """Section 5: the core block, with both lenses in it, goes onto the pad and into its corner."""
    font = 26
    p = pv.Plotter(off_screen=True, window_size=(2300, 1150), shape=(1, 2), border=False)
    # lowered in
    p.subplot(0, 0)
    high = 55.0
    lift = np.array([0.0, 0.0, high])
    scene(_keep(meshes, "base"), plotter=p)
    scene(_moved(meshes, {k: lift for k in BLOCK_PARTS}), plotter=p)
    arrow(p, (0.0, 0.0, P.BLOCK_BOTTOM + 53.0), (0.0, 0.0, P.BLOCK_BOTTOM + 22.0), width=1.6)
    v = View((2.0, -6.0, 22.0), (0.3, -1.0, 0.95), (0, 0, 1), 74.0)
    obj = meshes["objective_lens"].bounds
    callouts(p, [
        ("2  Lower the block onto the pad, with both\nlenses in it. Keep it against the front wall\non the way down",
         None, (-71.0, 62.0), "left"),
        ("the objective comes\ndown this slot", v.at((P.X_PARTITION + 1.5, 0.0, P.WALL_TOP - 6.0)), (-71.0, 35.0), "left"),
        ("objective", v.at((obj[0] + 2.0, 0.0, high + 7.0)), (-38.0, 45.0), "right"),
        ("the collimator toward\nthe grating wall", v.at((27.0, 0.0, high + 8.0)), (30.0, 62.0), "left"),
        ("back wall", v.at((12.0, P.Y_BACK - P.WALL_T, -6.0)), (-16.0, -68.0), "left"),
        ("partition", v.at((P.X_PARTITION + 1.5, -14.0, P.WALL_TOP)), (-71.0, -60.0), "left"),
        ("front wall", v.at((36.0, P.Y_FENCE + 1.5, P.WALL_TOP)), (40.0, 42.0), "left"),
        ("grating wall", v.at((P.X_GWALL_FRONT + 4.0, -22.0, P.GWALL_TOP)), (30.0, -70.0), "left"),
    ], v.place, font=font, gap=1.5)
    v.apply(p)
    # pushed into its corner, seen from above
    p.subplot(0, 1)
    scene(_keep(meshes, "base", BLOCK_PARTS), plotter=p)
    over = 60.0
    arrow(p, (12.0, -4.0, over), (-12.0, -4.0, over), width=1.6)
    arrow(p, (1.0, -13.0, over), (1.0, 11.0, over), width=1.6)
    for x, y in P.BLOCK_SCREWS:
        ring(p, (x, y, over), (0, 0, 1), P.M3_HEAD_D / 2, RED, lift=0.0)
    v = View((-6.0, -4.0, 0.0), (0, 0, 1), (0, 1, 0), 50.0)
    callouts(p, [
        ("3  Push it against the partition\nand against the front wall (arrows).\nHold it there", None, (-46.0, 40.0), "left"),
        ("4  One M3 x 8 down each of\nthe two deep holes (rings)", v.at((P.BLOCK_SCREWS[0][0], P.BLOCK_SCREWS[0][1] - 4.2, over)),
         (-26.0, -45.5), "left"),
    ], v.place, font=font, gap=1.5, colour=RED)
    callouts(p, [
        ("partition", v.at((P.X_PARTITION + 1.5, 12.0, over)), (-46.0, 26.0), "left"),
        ("front wall", v.at((24.0, P.Y_FENCE + 1.5, over)), (18.0, 40.0), "left"),
        ("the objective, in\nthe scan chamber", v.at((obj[0] + 2.5, 3.0, over)), (-21.0, 5.0), "right"),
    ], v.place, font=font, gap=1.5)
    v.apply(p)
    p.screenshot(os.path.join(OUT, "step_block_in.png"))
    p.close()


def step_filter_grating(meshes):
    """Section 6: the filter and the grating cartridge drop into the two slots of the grating wall."""
    up = np.array([0.0, 0.0, 1.0])
    p = scene(_keep(meshes, "base", BLOCK_PARTS), size=(1900, 1300))
    scene(_moved(meshes, {"long_pass_filter": 32.0 * up, "grating_cartridge_film": 50.0 * up}), plotter=p)
    f, g = meshes["long_pass_filter"].bounds, meshes["grating_cartridge_film"].bounds
    xf, xg = (f[0] + f[1]) / 2, (g[0] + g[1]) / 2
    arrow(p, (xf, 0.0, f[4] + 31.0), (xf, 0.0, P.GWALL_TOP + 1.0), width=1.1)
    arrow(p, (xg, -9.0, g[4] + 49.0), (xg, -9.0, P.GWALL_TOP + 1.0), width=1.1)
    v = View((36.0, -2.0, 24.0), (-0.35, -0.7, 1.0), (0, 0, 1), 48.0)
    callouts(p, [
        ("1  The yellow filter: into the narrow slot,\nthe one nearer the collimator.\nEither face forward",
         v.at((xf, -5.0, 32.0)), (-64.0, 16.0), "left"),
        ("4  The grating cartridge: into the wide slot,\nchamfered end down, the film facing\nthe camera wall",
         v.at((g[1], 10.0, 50.0 + 8.0)), (16.0, 38.0), "left"),
        ("collimator", v.at((27.0, -3.0, 8.0)), (-64.0, -10.0), "left"),
        ("grating wall", v.at((P.X_GWALL_FRONT + 3.0, -19.0, P.GWALL_TOP)), (-30.0, -40.0), "left"),
        ("camera wall", v.at((*P.arm_point(P.U_WALL - 1.5, -18.0), P.WALL_TOP)), (34.0, -34.0), "left"),
    ], v.place, font=26, gap=1.5)
    v.apply(p)
    p.screenshot(os.path.join(OUT, "step_filter_grating.png"))
    p.close()


def step_camera(meshes):
    """Section 7: the camera board goes onto its plate, and the plate onto the camera wall."""
    d, _ = P.arm_vectors()
    out = np.array([d[0], d[1], 0.0])
    plate_out, board_out = 26.0, 56.0
    placed = _keep(meshes, "base", BLOCK_PARTS, "long_pass_filter", "grating_cartridge_film")
    p = scene(placed, size=(2000, 1400))
    scene(_moved(meshes, {"camera_plate": plate_out * out, "camera_board": board_out * out, "camera_lens": board_out * out}),
          plotter=p)
    hp = P.CAM_HOLE_PITCH / 2
    for sv in (-1, 1):
        for sw in (-1, 1):                                    # four M2 x 5 through the board into the standoffs
            tip = np.array([*P.arm_point(P.ARM_TO_PCB + P.CAM_PCB_T + board_out + 4.0, sv * hp), sw * hp])
            screw(p, tip, -out, d=2.0, length=5.0, head=(3.8, 2.0))
        tip = np.array([*P.arm_point(P.U_PLATE + P.CAM_PLATE_T + plate_out + 3.0, sv * P.CAM_CLAMP_V), 0.0])
        screw(p, tip, -out)                                   # two M3 x 8 through the curved slots, each with a washer
        washer = pv.Cylinder(center=tip + 9.6 * out, direction=out, radius=3.5, height=0.6, resolution=40).triangulate()
        p.add_mesh(washer, color=STEEL)
        p.add_mesh(washer.extract_feature_edges(feature_angle=35), color="#222222", line_width=1)
    centre = np.array([*P.arm_point(P.U_PLATE, 0.0), 0.0])
    arrow(p, centre + (plate_out - 2.0) * out + (0, 0, -37.0), centre + 2.0 * out + (0, 0, -37.0), width=1.5)
    v = View(centre + 30.0 * out + (0, 0, 2.0), (0.42, -1.0, 0.42), (0, 0, 1), 58.0)
    notch = np.array([*P.arm_point(P.U_PLATE + P.CAM_PLATE_T / 2 + plate_out, 0.0), P.CAM_PLATE[1] / 2])
    board = np.array([*P.arm_point(P.ARM_TO_PCB + board_out + 1.0, -10.0), 12.0])
    callouts(p, [
        ("the plate's notch: up", v.at(notch), (-18.0, 46.0), "left"),
        ("2  USB camera with the 16 mm lens:\nonto the plate's four standoffs,\nfour M2 x 5", v.at(board),
         (22.0, 40.0), "left"),
        ("3  The plate onto the camera wall: the lens\ngoes through the teardrop opening into\nthe ring inside. Two M3 x 8, each with\na washer, through the curved slots",
         v.at(centre + (plate_out + 1.5) * out + np.array([0.0, 0.0, -18.0])), (-18.0, -44.0), "left"),
        ("camera wall, with the\nteardrop opening", v.at(centre + (0, 0, -15.0)), (-70.0, -46.0), "left"),
    ], v.place, font=26, gap=1.5)
    v.apply(p)
    p.screenshot(os.path.join(OUT, "step_camera.png"))
    p.close()


def _nut(p, centre, across=5.5, t=2.4):
    """An M3 nut in steel, lying flat."""
    for r, h, colour, n in ((across / 2 / np.cos(np.pi / 6), t, STEEL, 6), (1.3, t + 0.1, "#555555", 24)):
        m = pv.Cylinder(center=centre, direction=(0, 0, 1), radius=r, height=h, resolution=n).triangulate()
        p.add_mesh(m, color=colour, smooth_shading=False, specular=0.3, ambient=0.35, diffuse=0.7)
        p.add_mesh(m.extract_feature_edges(feature_angle=35), color="#222222", line_width=1)


def foot_away_deg():
    """How far, in degrees counter-clockwise seen from above, the rotor is turned from its working angle
    for the foot of the clamp to point away from the middle of the notch, as step 5 of section 10 asks.
    At the working angle the magnet lies 135 degrees clockwise of the +X axis, seen from the shaft."""
    nx = P.HALL_X + (P.NOTCH[0] + P.NOTCH[1]) / 2
    ny = P.Y_BACK + P.MOTOR_PLATE_FIT + P.NOTCH[2] / 2
    notch = np.degrees(np.arctan2(ny - P.SHAFT_Y, nx - P.SHAFT_X))
    return float((notch + 180.0 + 135.0) % 360.0)


# the numbers the steps of section 10 have in docs/assembly.md
HEAD_STEPS = {"nut": 2, "motor": 3, "clamp": 4, "arm": 5, "screw": 6, "lower": 9, "fix": 10, "plug": 13}


def step_scan_head(meshes):
    """Section 10, on the bench: the motor, its plate and the mirror clamp become one piece, and the
    hall arm slides onto it from the back."""
    font = 26
    up = np.array([0.0, 0.0, 1.0])
    n = hall_numbers()
    k = HEAD_STEPS
    p = pv.Plotter(off_screen=True, window_size=(2300, 1300), shape=(1, 2), border=False)
    sx, sy = P.SHAFT_X, P.SHAFT_Y
    plate = meshes["motor_plate"].bounds
    # the nut, the motor and the mirror clamp
    p.subplot(0, 0)
    rotor = ("mirror_clamp", "mirror", "magnet")
    scene({"motor_plate": meshes["motor_plate"]}, plotter=p)
    scene(_moved(meshes, {"stepper_motor": 26.0 * up, **{key: -34.0 * up for key in rotor}}), plotter=p)
    hp = P.MOTOR_HOLE_PITCH / 2
    for ax in (-1, 1):
        for ay in (-1, 1):                                    # four M2 x 5 from below, heads in the pockets
            screw(p, (sx + ax * hp, sy + ay * hp, plate[4] - 5.0), up, d=2.0, length=5.0, head=(3.8, 2.0))
    nut = (n.screw[0], n.screw[1], plate[4] - 11.0)
    _nut(p, nut)
    arrow(p, (nut[0], nut[1], nut[2] + 2.0), (nut[0], nut[1], plate[4] - 0.5), width=0.9)
    arrow(p, (sx - 19.0, sy - 14.0, plate[5] + 24.0), (sx - 19.0, sy - 14.0, plate[5] + 4.0), width=1.2)
    arrow(p, (sx - 19.0, sy - 14.0, plate[4] - 30.0), (sx - 19.0, sy - 14.0, plate[4] - 6.0), width=1.2)
    v = View((sx + 18.0, sy, plate[5] - 5.0), (0.35, -1.0, 0.4), (0, 0, 1), 70.0)
    notch = (P.HALL_X + 7.0, plate[2] + 2.0, plate[5])
    callouts(p, [
        ("%d  The motor: on the plate's smooth top\nside, its shaft down through the big hole" % k["motor"],
         v.at((sx + 10.0, sy - 10.0, plate[5] + 26.0 + 22.0)), (6.0, 52.0), "left"),
        ("the notch: it marks the edge\nthat goes to the back wall", v.at(notch), (12.0, 24.0), "left"),
        ("motor plate", v.at((plate[1] - 3.0, plate[2], plate[5] - 2.0)), (12.0, 9.0), "left"),
        ("four M2 x 5 from below, their\nheads in the pockets", v.at((sx + hp, sy - hp, plate[4] - 8.0)), (8.0, -10.0), "left"),
        ("%d  An M3 nut: into the pocket in\nthe underside of the plate" % k["nut"],
         v.at((nut[0] + 2.0, nut[1], nut[2])), (4.0, -27.0), "left"),
        ("%d  The mirror clamp, with the mirror and\nthe magnet: onto the shaft. Its top ends\nup 0.5 mm below the plate" % k["clamp"],
         v.at((sx + 7.0, sy - 6.0, -34.0 + 4.0)), (4.0, -48.0), "left"),
    ], v.place, font=font, gap=1.5)
    v.apply(p)
    # the hall arm slides on
    p.subplot(0, 1)
    back = np.array([0.0, -26.0, 0.0])
    turned = {key: meshes[key].rotate_z(foot_away_deg(), point=(sx, sy, 0.0), inplace=False) for key in rotor}
    scene(_keep({**meshes, **turned}, HEAD_PARTS), plotter=p)
    scene(_moved(meshes, {key: back for key in HALL_PARTS}), plotter=p)
    hall_drawn(p, wires="arm", move=back)
    top = n.zp + P.HALL_ARM_FLANGE[0]
    screw(p, (n.screw[0], n.screw[1], top + 10.0))
    arrow(p, (n.xc - 11.0, n.yb - 27.0, n.zp - 14.0), (n.xc - 11.0, n.yb - 7.0, n.zp - 14.0), width=1.6)
    v = View((sx + 3.0, sy - 16.0, 8.0), (-0.9, -1.0, 0.5), (0, 0, 1), 54.0)
    foot = turned["magnet"].center
    callouts(p, [
        ("the notch", v.at((n.x0 - 0.2, n.yf - 2.0, n.zp)), (-30.0, -8.0), "right"),
    ], v.place, font=font, gap=1.5)
    callouts(p, [
        ("%d  One M3 x 8 through\nthe flange into the nut,\nwhen the arm is on" % k["screw"],
         v.at((n.screw[0], n.screw[1], top + 10.0 + 9.5)), (18.0, 46.0), "left"),
        ("the three wires", v.at((n.xc, n.yb + back[1], n.z_top + 9.0)), (28.0, 33.0), "left"),
        ("tray, with\nthe sensor", v.at((n.xc + 2.0, P.SENSOR_Y + back[1] - 3.0, n.zt)), (30.0, -28.0), "left"),
        ("the foot of the clamp, with the\nmagnet, turned away from the\nnotch while the arm goes on", v.at((foot[0], foot[1], P.ROTOR_BOTTOM + 1.0)),
         (-46.0, -30.0), "left"),
        ("%d  The hall arm: slide it on from the back,\nstraight forward. Its flange goes over the top\nof the plate, its web into the notch, its tray\nunder the clamp" % k["arm"],
         v.at((n.xc, n.yb + back[1], n.zt - P.HALL_ARM_TRAY[1])), (-4.0, -46.0), "left"),
    ], v.place, font=font, gap=1.5)
    v.apply(p)
    p.screenshot(os.path.join(OUT, "step_scan_head.png"))
    p.close()


def step_head_in(meshes):
    """Section 10, at the base: the finished scan head, with the hall arm on it, goes into the scan chamber."""
    font = 26
    up = np.array([0.0, 0.0, 1.0])
    n = hall_numbers()
    k = HEAD_STEPS
    plate = meshes["motor_plate"].bounds
    sy = P.SHAFT_Y
    high = 62.0
    lift = high * up
    placed = _keep(meshes, "base", BLOCK_PARTS, "long_pass_filter", "grating_cartridge_film", CAMERA_PARTS)
    p = scene(placed, size=(1800, 1300))
    scene(_moved(meshes, {**{key: lift for key in HEAD_PARTS + HALL_PARTS}, "port_plug": (-18.0, 0.0, 0.0)}), plotter=p)
    hall_drawn(p, wires="arm", move=lift)
    screw(p, (n.screw[0], n.screw[1], n.zp + P.HALL_ARM_FLANGE[0] - 8.0 + high))     # the arm's M3 x 8, in since step 6
    hole = (P.HALL_X + P.HALL_CABLE_HOLE[0], P.Y_BACK - P.WALL_T, P.Z_FLOOR + P.HALL_CABLE_HOLE[1])
    for (x, y, z), _, _ in insert_holes()["plate"][1]:
        screw(p, (x, y, plate[5] + high + 4.0))
    arrow(p, (P.X_CHAMBER - 9.0, sy, plate[4] + high - 6.0), (P.X_CHAMBER - 9.0, sy, P.WALL_TOP + 3.0), width=1.6)
    arrow(p, (P.X_CHAMBER - 17.0, 0.0, -18.0), (P.X_CHAMBER - 6.0, 0.0, -18.0), width=1.3)
    v = View((-6.0, -4.0, 34.0), (-0.3, -1.0, 0.7), (0, 0, 1), 80.0)
    callouts(p, [
        ("%d  Lower the head straight down into\nthe scan chamber, the notched edge\nand the arm toward the back wall.\nThe plate rests on the three short posts" % k["lower"],
         v.at((plate[1] - 4.0, plate[2], plate[5] + high)), (16.0, 50.0), "left"),
        ("the three wires", v.at((n.xc + 1.5, n.yb, n.z_top + high + 9.0)), (16.0, 71.0), "left"),
        ("the hall arm goes down\nalong the back wall", v.at((n.x1, n.yb, n.zt + high + 14.0)), (16.0, 20.0), "left"),
        ("back wall", v.at((6.0, P.Y_BACK - P.WALL_T, -8.0)), (42.0, -52.0), "left"),
    ], v.place, font=font, gap=1.5)
    callouts(p, [
        ("%d  Three M3 x 8" % k["fix"], v.at((P.X_CHAMBER + P.PILASTER / 2, P.Y_BACK + P.PILASTER / 2, plate[5] + high + 12.0)),
         (-62.0, 66.0), "right"),
        ("%d  The port\nplug, last" % k["plug"], v.at((P.X_CHAMBER - 20.0, 0.0, 8.0)), (-64.0, -17.5), "right"),
        ("the small hole low in the back wall\nis not used any more: tape over it", v.at(hole), (-50.0, -60.0), "right"),
    ], v.place, font=font, gap=1.5)
    v.apply(p)
    p.screenshot(os.path.join(OUT, "step_head_in.png"))
    p.close()


def step_lid(meshes):
    """Section 11: the lid, and what is on its underside."""
    up = np.array([0.0, 0.0, 1.0])
    font = 26
    p = pv.Plotter(off_screen=True, window_size=(2400, 1250), shape=(1, 2), border=False)
    # the lid goes on
    p.subplot(0, 0)
    scene({k: m for k, m in meshes.items() if k != "lid"}, plotter=p)
    hall_drawn(p)
    scene(_moved(meshes, {"lid": 40.0 * up}), plotter=p)
    top = meshes["lid"].bounds[5]
    spots = [m for m, _, _ in insert_holes()["lid"][1]]
    for x, y, _ in spots:
        screw(p, (x, y, top + 40.0 + 3.0))
    arrow(p, (30.0, -34.0, top + 34.0), (30.0, -34.0, P.WALL_TOP + 4.0), width=1.5)
    v = View((10.0, -6.0, 22.0), (0.25, -1.0, 0.6), (0, 0, 1), 76.0)
    first = v.at((spots[0][0], spots[0][1], top + 40.0 + 12.0))
    callouts(p, [
        ("the lid: lower it straight down", v.at((30.0, -20.0, top + 40.0)), (20.0, 66.0), "left"),
        ("three M3 x 8", first, (first[0] - 10.0, first[1] + 8.0), "right"),
        ("the motor plate closes the scan chamber:\nit needs no cover", v.at((P.X_PARTITION - 5.0, P.SHAFT_Y - 4.0, 17.5)),
         (-70.0, -70.0), "left"),
    ], v.place, font=font, gap=1.5)
    v.apply(p)
    # the lid turned over, as it comes off the print bed
    p.subplot(0, 1)
    b = meshes["lid"].bounds
    mid = np.array([(b[0] + b[1]) / 2, (b[2] + b[3]) / 2, (b[4] + b[5]) / 2])
    scene({"lid": meshes["lid"].rotate_x(180.0, point=mid, inplace=False)}, plotter=p)

    def turned(x, y, z):
        return (x, 2 * mid[1] - y, 2 * mid[2] - z)

    f, g = meshes["long_pass_filter"].bounds, meshes["grating_cartridge_film"].bounds
    v = View(mid + (0.0, 0.0, 6.0), (0.25, -1.0, 0.75), (0, 0, 1), 62.0)
    key_x = (P.X_PARTITION + P.X_BLOCK_FRONT) / 2
    callouts(p, [
        ("the lid turned over", None, (-56.0, 52.0), "left"),
        ("key: goes into the slot in the partition,\nabove the objective", v.at(turned(key_x, 0.0, P.WALL_TOP - 8.0)),
         (-56.0, 39.0), "left"),
        ("tongue: goes into the filter slot", v.at(turned((f[0] + f[1]) / 2, 0.0, P.WALL_TOP - 3.0)), (-10.0, 50.0), "left"),
        ("pad: sits over the\ngrating cartridge", v.at(turned((g[0] + g[1]) / 2, 4.0, P.WALL_TOP - 0.5)), (22.0, 34.0), "left"),
        ("lip, all round: it sits\ninside the walls", v.at(turned(20.0, P.Y_BACK + 1.0, P.WALL_TOP - 1.5)), (-30.0, -46.0), "left"),
        ("curtain: comes down in front\nof the grating wall",
         v.at(turned(P.X_GWALL_FRONT - 1.4, 9.0, (P.GWALL_TOP - 2.0 + P.WALL_TOP) / 2)), (12.0, -46.0), "left"),
    ], v.place, font=font, gap=1.5)
    v.apply(p)
    p.screenshot(os.path.join(OUT, "step_lid.png"))
    p.close()


STEPS = {"fit_coupon": lambda m: fit_coupon(), "step_inserts": step_inserts, "hall_sensor": hall_sensor,
         "step_core_block": step_core_block, "step_block_in": step_block_in, "step_filter_grating": step_filter_grating,
         "step_camera": step_camera, "step_scan_head": step_scan_head, "step_head_in": step_head_in,
         "step_lid": step_lid}


def main():
    """Every picture, or only the ones named on the command line (the keys of STEPS)."""
    os.makedirs(OUT, exist_ok=True)
    m = load()
    if not SUFFIX and sys.argv[1:] and all(a in STEPS for a in sys.argv[1:]):
        for a in sys.argv[1:]:
            STEPS[a](m)
        return
    # 1. the whole instrument, closed, from the front (scan window side)
    p = scene(m)
    hall_drawn(p)
    shot(p, "assembly", (0.75, 1.0, 0.7))
    # 2. lid off, from the back
    p = scene(m, hide=("lid",))
    hall_drawn(p)
    shot(p, "assembly_open", (0.55, -1.0, 1.1))
    if not SUFFIX:
        shot(exploded(m), "exploded", (0.25, -1.0, 0.6), zoom=1.2)
    # 3. cut at the optical axis, seen from above, with the light path and the names
    section_top(m)
    if SUFFIX:
        return
    # 4. the core block cut along the axis
    keep = {k: m[k] for k in ("core_block", "slit_clamp", "slit_disc", "objective_lens", "collimator_lens") if k in m}
    shot(scene(keep, clip=("y", 0.0, "+")), "core_block_section", (0.25, -1.0, 0.3), zoom=1.2)
    # 5. scan chamber from above, motor and its plate removed
    keep = {k: v for k, v in m.items() if k not in ("lid", "stepper_motor", "motor_plate")}
    p = scene(keep, clip=("z", 12.0, "-"))
    hall_drawn(p, ties=False)
    shot(p, "scan_chamber_top", (0, 0, 1), up=(0, 1, 0), zoom=1.45)
    # 6. side view cut along the axis
    shot(scene(m, clip=("y", 0.0, "+")), "section_side", (0, -1, 0), zoom=1.45)
    # 7. the fit coupon, the hall sensor, and one picture for each step of docs/assembly.md
    for draw in STEPS.values():
        draw(m)


if __name__ == "__main__":
    main()
