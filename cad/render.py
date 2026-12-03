"""Pictures of the assembly, drawn from the meshes that cad/build.py leaves in
cad/renders/_meshes/. Needs pyvista, and a display: on a headless machine run

    xvfb-run -a python cad/render.py
"""
import json
import os
import sys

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
    "stepper_motor": "#55595e", "hall_sensor": "#111111", "hall_board": "#1f6b3a", "mirror_clamp": "#d9534f",
    "mirror": "#bfe3f2", "magnet": "#888888",
}


def load():
    meshes = {}
    for f in sorted(os.listdir(MESHES)):
        name = f[:-4]
        key = name[:-len(SUFFIX)] if SUFFIX and name.endswith(SUFFIX) else name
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
    "camera_plate": ("camera plate", "B", 0, 0), "camera_board": ("USB camera with\nthe 16 mm lens", "R", 5, 0),
    "base": ("base", "B", 0, 0),
}


def exploded(meshes):
    """Every part lifted out the way it goes in, with its name beside it."""
    d, _ = P.arm_vectors()
    up, arm, x = np.array([0, 0, 1.0]), np.array([d[0], d[1], 0.0]), np.array([1.0, 0, 0])
    head = 78 * up                         # motor, its plate and the mirror go in as one piece
    move = {
        "lid": 150 * up,
        "core_block": 44 * up, "collimator_lens": 44 * up, "objective_lens": 44 * up - 22 * x,
        "slit_disc": 84 * up, "slit_clamp": 102 * up,
        "long_pass_filter": 131 * up, "grating_cartridge_film": 74 * up,
        "mirror_clamp": head, "mirror": head, "magnet": head, "motor_plate": head, "stepper_motor": head,
        "camera_plate": 24 * arm, "camera_board": 46 * arm, "camera_lens": 46 * arm,
        "port_plug": -16 * x,
    }
    moved = {}
    for name, m in meshes.items():
        m = m.copy()
        m.translate(move.get(name, 0 * up), inplace=True)
        moved[name] = m
    p = scene(moved, size=(2000, 1700))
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
    picture, and place() turns a pair into a point in space in front of everything else."""
    for just in ("left", "right"):
        sel = [it for it in items if it[3] == just]
        if sel:
            p.add_point_labels(np.array([place(*it[2]) for it in sel]), [it[0] for it in sel], font_size=font,
                               text_color=colour, shape=None, show_points=False, always_visible=True,
                               justification_horizontal=just, justification_vertical="center")
    for _, at, text_at, just in items:
        if at is None:
            continue
        end = (text_at[0] + (-gap if just == "left" else gap), text_at[1])
        p.add_mesh(pv.lines_from_points(np.array([place(*at), place(*end)])), color="#222222", line_width=1.5)
        p.add_mesh(pv.PolyData(np.array([place(*at)])), color="#222222", point_size=7, render_points_as_spheres=True)


def section_top(meshes):
    """Cut at the optical axis, seen from above, with the light path and the names of the parts and walls."""
    p = scene(meshes, hide=("lid",), clip=("z", 0.0, "-"), rays=True, size=(1800, 1280))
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
        ("port, closed\nby its plug", (P.X_CHAMBER - 2.5, -8.5), (P.X_CHAMBER - 6.5, -34.0), "right"),
        ("hall sensor\non its board", (P.HALL_X + 4.5, P.HALL_Y - 4.5), (P.X_CHAMBER - 6.5, -21.0), "right"),
        ("front wall", (-6.0, P.Y_FENCE + 1.5), (-10.0, top), "left"),
        ("slit", (P.X_DATUM, 8.0), (4.0, top + 9.0), "left"),
        ("25 mm lens\n(collimator)", (22.0, 6.0), (16.0, top), "left"),
        ("filter", (P.X_FILTER_SLOT + 1.8, 5.5), (33.0, top + 9.0), "left"),
        ("grating", (P.X_GRATING - 1.5, 9.0), (43.0, top), "left"),
        ("16 mm lens", lens, (lens[0] + 6.0, top + 9.0), "left"),
        ("sensor", sensor, (sensor[0] + 9.0, sensor[1] + 26.0), "left"),
        ("camera wall", cam_wall, (cam_wall[0] + 9.0, cam_wall[1] + 14.0), "left"),
        ("partition", (P.X_PARTITION + 1.5, -12.0), (P.X_PARTITION - 3.0, low - 7.0), "right"),
        ("12 mm lens\n(objective)", (P.X_OBJ_FRONT + 6.0, -5.0), (P.X_PARTITION + 1.0, low), "left"),
        ("core block", (8.0, -13.0), (2.0, low - 7.0), "left"),
        ("back wall", (24.0, P.Y_BACK - 1.5), (20.0, low), "left"),
        ("grating wall", ((P.X_GWALL_FRONT + P.X_GWALL_REAR) / 2, -19.0), (36.0, low - 7.0), "left"),
        ("lens rest", rest, (rest[0] + 6.0, low - 4.0), "left"),
    ]
    callouts(p, items, lambda a, b: (a, b, 60.0))
    frame(p, (9.0, 7.5, 0.0), (0, 0, 1), (0, 1, 0), 63.0)
    p.screenshot(os.path.join(OUT, "section_top" + SUFFIX + ".png"))
    p.close()


def hall_shelf(meshes):
    """How the old hall sensor goes on, in two views: the empty scan chamber from above, and a
    cut through the middle of the sensor seen from the back wall. The pale copy of the sensor and
    board is where the piece is lowered to, before it slides onto the shelf."""
    post_x = P.X_PARTITION - P.PILASTER / 2 - P.INSERT_M3_HOLE / 2 - P.PILASTER_WALL    # face of the corner post
    # the edge of the shelf, by the same rule as hall_table() in parts/base.py: it ends earlier for a
    # board longer than the old one, so that the board still drops in with 0.65 mm to spare (HALL_DROP_CLEAR there)
    edge = min(P.HALL_X + P.HALL[1] / 2 - P.HALL_SHELF_SHORT, post_x - P.HALL_BOARD[0] - 0.65)
    start = np.array([edge - (P.HALL_X - P.HALL_BOARD_LEAD) + 0.3, 0.0, -0.15])
    piece = {k: meshes[k] for k in ("hall_sensor", "hall_board")}
    ghost = {k: m.translate(start, inplace=False) for k, m in piece.items()}
    post_y = P.Y_BACK + P.PILASTER / 2 + P.INSERT_M3_HOLE / 2 + P.PILASTER_WALL
    font = 28
    p = pv.Plotter(off_screen=True, window_size=(2200, 1000), shape=(1, 2), border=False)

    # the scan chamber from above, cut off just past the partition
    p.subplot(0, 0)
    x_end = P.X_PARTITION + P.WALL_T + 1.5
    scene({"base": meshes["base"], **piece}, clip=[("z", 12.0, "-"), ("x", x_end, "-")], plotter=p)
    for k, m in ghost.items():
        p.add_mesh(m, color=COLOURS[k], opacity=0.3)
    left, right = P.X_CHAMBER - P.WALL_T - 2.0, x_end + 2.0        # where the names start, either side
    items = [
        ("front wall, with\nthe scan window", (P.X_MIRROR - 12.0, P.Y_FENCE + 1.5), (P.X_MIRROR - 9.0, P.Y_FENCE + 8.0),
         "left"),
        ("partition", (P.X_PARTITION + 1.5, 8.0), (right, 8.0), "left"),
        ("end wall", (P.X_CHAMBER - 1.5, 6.0), (left, 6.0), "right"),
        ("shelf", (P.HALL_X - 3.8, P.HALL_Y + 5.0), (left, P.HALL_Y + 7.0), "right"),
        ("sensor in\nits pocket", (P.HALL_X - 0.6, P.HALL_Y), (left, P.HALL_Y - 2.0), "right"),
        ("board", (P.HALL_X + 5.5, P.HALL_Y + 4.0), (right, P.HALL_Y + 8.0), "left"),
        ("piece lowered\nin here (pale)", (P.HALL_X + start[0] + 8.3, P.HALL_Y - 1.0), (right, P.HALL_Y - 0.5), "left"),
        ("corner post", (post_x + 1.3, post_y - 1.3), (right, P.Y_BACK + 2.5), "left"),
        ("the cable goes up\nthe back wall here", (edge + 6.5, P.Y_BACK + 0.6), (edge + 8.5, P.Y_BACK - 9.0), "left"),
        ("back wall", (P.X_CHAMBER + 4.0, P.Y_BACK - 1.5), (left, P.Y_BACK - 1.5), "right"),
    ]
    callouts(p, items, lambda a, b: (a, b, 60.0), font=font, gap=1.0)
    frame(p, ((left + right) / 2 + 1.6, -3.5, 0.0), (0, 0, 1), (0, 1, 0), 33.0)

    # cut through the middle of the sensor, seen from the back wall
    p.subplot(0, 1)
    cut = ("y", P.HALL_Y, "+")
    scene({"base": meshes["base"], **piece}, clip=cut, plotter=p)
    for k, m in ghost.items():
        p.add_mesh(_cut(m, cut)[0], color=COLOURS[k], opacity=0.3)
    # the magnet where it stands when the mirror is at its home position. It comes later, with the scan head
    magnet = meshes["magnet"].rotate_z(P.HOME_DEG, point=(P.SHAFT_X, P.SHAFT_Y, 0.0), inplace=False)
    magnet = _cut(magnet, cut)[0]
    p.add_mesh(magnet, color=COLOURS["mirror_clamp"], opacity=0.55)
    p.add_mesh(magnet.extract_feature_edges(feature_angle=35), color="#222222", line_width=1)
    zs, zb = P.HALL_Z, P.HALL_Z - P.HALL_SHELF_T
    front = P.HALL_Y - 30.0                              # in front of the cut, toward the viewer
    # the corner post is nearer the viewer than the cut: only its outline
    corners = np.array([[post_x, front + 5, P.Z_FLOOR], [P.X_PARTITION, front + 5, P.Z_FLOOR],
                        [P.X_PARTITION, front + 5, 10.0], [post_x, front + 5, 10.0]])
    p.add_mesh(pv.PolyData(corners, faces=[4, 0, 1, 2, 3]), color=COLOURS["base"], opacity=0.45)
    p.add_mesh(pv.lines_from_points(corners[[1, 0, 3]]), color="#222222", line_width=1.5)
    for tail, tip in (((edge + 7.3, zs + 7.5), (edge + 7.3, zs + 2.0)), ((edge + 11.3, zb - 3.6), (edge + 6.3, zb - 3.6))):
        a = pv.Arrow(start=(tail[0], front, tail[1]), direction=(tip[0] - tail[0], 0.0, tip[1] - tail[1]),
                     scale=float(np.hypot(tip[0] - tail[0], tip[1] - tail[1])), tip_length=0.3, tip_radius=0.09,
                     shaft_radius=0.03)
        p.add_mesh(a, color="#c0392b")
    callouts(p, [("1  lower it", None, (edge + 8.1, zs + 5.0), "left"),
                 ("2  slide it on", None, (edge + 6.3, zb - 5.2), "left")],
             lambda a, b: (a, front, b), font=font, colour="#c0392b")
    items = [
        ("magnet\n(fitted later,\nwith the mirror)", (P.HALL_X - 2.1, P.ROTOR_BOTTOM + 0.8), (P.HALL_X - 5.1, zs + 4.0), "right"),
        ("shelf", (P.HALL_X - 4.3, zs - 1.1), (P.HALL_X - 7.6, zs + 0.1), "right"),
        ("floor of\nthe pocket", (P.HALL_X - 0.5, zb + 0.3), (P.HALL_X - 6.6, zb - 4.5), "right"),
        ("sensor", (P.HALL_X + 1.0, P.HALL_FACE_Z - 0.4), (P.HALL_X + 3.7, zs + 5.2), "left"),
        ("board", (P.HALL_X + 4.4, zb - 0.4), (P.HALL_X + 2.7, zb - 6.0), "right"),
        ("corner post (nearer\nyou than the cut)", (post_x + 1.2, zs + 6.5), (post_x - 0.8, zs + 9.3), "right"),
        ("<  end wall", None, (P.HALL_X - 12.7, zs + 11.6), "left"),
        ("partition  >", None, (post_x + 2.4, zs + 11.6), "right"),
    ]
    callouts(p, items, lambda a, b: (a, front, b), font=font, gap=0.5)
    frame(p, (P.HALL_X + 1.7, P.HALL_Y, zs - 1.0), (0, -1, 0), (0, 0, 1), 13.5)
    p.screenshot(os.path.join(OUT, "hall_shelf.png"))
    p.close()


def main():
    os.makedirs(OUT, exist_ok=True)
    m = load()
    # 1. the whole instrument, closed, from the front (scan window side)
    shot(scene(m), "assembly", (0.75, 1.0, 0.7))
    # 2. lid off, from the back
    shot(scene(m, hide=("lid",)), "assembly_open", (0.55, -1.0, 1.1))
    if not SUFFIX:
        shot(exploded(m), "exploded", (0.25, -1.0, 0.6), zoom=1.2)
    # 3. cut at the optical axis, seen from above, with the light path and the names
    section_top(m)
    if SUFFIX:
        return
    # 3b. how the hall sensor goes on
    hall_shelf(m)
    # 4. the core block cut along the axis
    keep = {k: m[k] for k in ("core_block", "slit_clamp", "slit_disc", "objective_lens", "collimator_lens") if k in m}
    shot(scene(keep, clip=("y", 0.0, "+")), "core_block_section", (0.25, -1.0, 0.3), zoom=1.2)
    # 5. scan chamber from above, motor and its plate removed
    keep = {k: v for k, v in m.items() if k not in ("lid", "stepper_motor", "motor_plate")}
    shot(scene(keep, clip=("z", 12.0, "-")), "scan_chamber_top", (0, 0, 1), up=(0, 1, 0), zoom=1.45)
    # 6. side view cut along the axis
    shot(scene(m, clip=("y", 0.0, "+")), "section_side", (0, -1, 0), zoom=1.45)


if __name__ == "__main__":
    main()
