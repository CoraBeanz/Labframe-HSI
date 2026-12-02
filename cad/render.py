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
    """Cut a closed mesh with a plane and cap the cut. clip = (axis, value, keep)."""
    axis, val, keep = clip
    i = "xyz".index(axis)
    b = mesh.bounds
    lo, hi = b[2 * i], b[2 * i + 1]
    if (keep == "-" and hi <= val) or (keep == "+" and lo >= val):
        return mesh, None                      # wholly on the kept side
    if (keep == "-" and lo >= val) or (keep == "+" and hi <= val):
        return None, None                      # wholly cut away
    normal = [0.0, 0.0, 0.0]
    normal[i] = 1.0 if keep == "+" else -1.0   # clip_closed_surface keeps the side the normal points to
    origin = [0.0, 0.0, 0.0]
    origin[i] = val
    plane = vtk.vtkPlane()
    plane.SetNormal(normal)
    plane.SetOrigin(origin)
    planes = vtk.vtkPlaneCollection()
    planes.AddItem(plane)
    f = vtk.vtkClipClosedSurface()
    f.SetInputData(mesh.clean())
    f.SetClippingPlanes(planes)
    f.Update()
    return pv.wrap(f.GetOutput()), mesh.slice(normal=normal, origin=origin)


def scene(meshes, hide=(), clip=None, opacity=None, rays=False, size=(1800, 1200)):
    """clip = (axis, value, keep) with keep '+' or '-'."""
    p = pv.Plotter(off_screen=True, window_size=size)
    p.set_background("white")
    opacity = opacity or {}
    for name, m in meshes.items():
        if name in hide:
            continue
        outline = None
        if clip:
            m, outline = _cut(m, clip)
            if m is None or m.n_points == 0:
                continue
        col = COLOURS.get(name, "#bbbbbb")
        p.add_mesh(m, color=col, opacity=opacity.get(name, 1.0), smooth_shading=False,
                   specular=0.15, ambient=0.3, diffuse=0.75)
        if opacity.get(name, 1.0) > 0.6:
            e = m.extract_feature_edges(feature_angle=35)
            if e.n_points:
                p.add_mesh(e, color="#222222", line_width=1)
            if outline is not None and outline.n_points:
                p.add_mesh(outline, color="#000000", line_width=2)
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


def main():
    os.makedirs(OUT, exist_ok=True)
    m = load()
    # 1. the whole instrument, closed, from the front (scan window side)
    shot(scene(m), "assembly", (0.75, 1.0, 0.7))
    # 2. lid off, from the back
    shot(scene(m, hide=("lid",)), "assembly_open", (0.55, -1.0, 1.1))
    if not SUFFIX:
        shot(exploded(m), "exploded", (0.25, -1.0, 0.6), zoom=1.2)
    # 3. cut at the optical axis, seen from above, with the light path
    shot(scene(m, hide=("lid",), clip=("z", 0.0, "-"), rays=True), "section_top", (0, 0, 1), up=(0, 1, 0), zoom=1.45)
    if SUFFIX:
        return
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
