"""Small modelling helpers shared by every part. Runs in FreeCAD's Python.

Everything is built in the assembly frame (see parameters.py): X along the
main optical axis with X = 0 at the slit, Y toward the front, Z up.
"""
import math
import os
import sys

import FreeCAD as App  # noqa: F401
import Part
from FreeCAD import Vector as V

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import parameters as P  # noqa: E402

EPS = 0.01          # overlap used so cuts go cleanly through faces


# --------------------------------------------------------------------------
# Primitives
# --------------------------------------------------------------------------
def box(x0, x1, y0, y1, z0, z1):
    return Part.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))


def cyl_x(x0, x1, r, y=0.0, z=0.0):
    return Part.makeCylinder(r, x1 - x0, V(x0, y, z), V(1, 0, 0))


def cyl_y(y0, y1, r, x=0.0, z=0.0):
    return Part.makeCylinder(r, y1 - y0, V(x, y0, z), V(0, 1, 0))


def cyl_z(z0, z1, r, x=0.0, y=0.0):
    return Part.makeCylinder(r, z1 - z0, V(x, y, z0), V(0, 0, 1))


def cone_x(x0, x1, r0, r1, y=0.0, z=0.0):
    return Part.makeCone(r0, r1, x1 - x0, V(x0, y, z), V(1, 0, 0))


def _face(points):
    pts = [V(*p) for p in points]
    return Part.Face(Part.makePolygon(pts + [pts[0]]))


def prism_xy(points, z0, z1):
    """Polygon given as (x, y) pairs, extruded from z0 to z1."""
    return _face([(x, y, z0) for x, y in points]).extrude(V(0, 0, z1 - z0))


def prism_xz(points, y0, y1):
    """Polygon given as (x, z) pairs, extruded from y0 to y1."""
    return _face([(x, y0, z) for x, z in points]).extrude(V(0, y1 - y0, 0))


def prism_yz(points, x0, x1):
    """Polygon given as (y, z) pairs, extruded from x0 to x1."""
    return _face([(x0, y, z) for y, z in points]).extrude(V(x1 - x0, 0, 0))


def hexagon_z(z0, z1, across_flats, x=0.0, y=0.0, rot_deg=0.0):
    r = across_flats / 2 / math.cos(math.radians(30))
    pts = [(x + r * math.cos(math.radians(rot_deg + 60 * k)),
            y + r * math.sin(math.radians(rot_deg + 60 * k))) for k in range(6)]
    return prism_xy(pts, z0, z1)


def teardrop_x(x0, x1, r, y=0.0, z=0.0):
    """Horizontal hole along X with a 45 degree peak on top, so its roof prints
    without sagging into the hole."""
    c = cyl_x(x0, x1, r, y, z)
    s = r * math.sqrt(0.5)
    peak = prism_yz([(y - s, z + s), (y + s, z + s), (y, z + r * math.sqrt(2))], x0, x1)
    return c.fuse(peak)


# --------------------------------------------------------------------------
# Booleans
# --------------------------------------------------------------------------
def fuse(shapes):
    shapes = [s for s in shapes if s is not None]
    out = shapes[0]
    if len(shapes) > 1:
        out = out.fuse(shapes[1:])
    return out.removeSplitter()


def cut(shape, cutters):
    cutters = [c for c in cutters if c is not None]
    if not cutters:
        return shape
    return shape.cut(cutters).removeSplitter()


def check(name, shape):
    """Fail loudly if a part did not come out as one valid solid."""
    solids = shape.Solids
    if not shape.isValid() or len(solids) != 1:
        raise RuntimeError("%s: valid=%s, solids=%d" % (name, shape.isValid(), len(solids)))
    return solids[0]


# --------------------------------------------------------------------------
# Camera-arm frame
# --------------------------------------------------------------------------
def to_arm(shape):
    """Move a shape drawn in arm coordinates (x = u along the arm from the
    grating, y = v sideways, z = w up) into the assembly frame."""
    s = shape.copy()
    s.rotate(V(0, 0, 0), V(0, 0, 1), -P.ARM_ANGLE_DEG)
    s.translate(V(P.X_GRATING, 0, 0))
    return s


def arm_xy(u, v):
    return P.arm_point(u, v)


def line_hit_y(u, y):
    """v at which the line u = const (in arm coordinates) crosses Y = y."""
    d, p = P.arm_vectors()
    return (y - u * d[1]) / p[1]


# --------------------------------------------------------------------------
# M12 x 0.5 internal thread
# --------------------------------------------------------------------------
def internal_thread_cutter(d_major, pitch, turns, clearance=0.3, x0=0.0):
    """Solid to cut from a part to leave an internal ISO thread along +X,
    starting at x0 and `turns` whole pitches long. `clearance` is added to the
    diameter (FDM holes print small). About 6 s per thread.

    The length has to be a whole number of pitches: trimming the helical sweep
    anywhere else makes the boolean come back empty."""
    length = turns * pitch
    d_major = d_major + clearance
    d_minor = d_major - 1.0825 * pitch
    r_min, r_maj = d_minor / 2, d_major / 2
    w_min = 0.75 * pitch / 2
    w_maj = 0.125 * pitch / 2
    eps = 0.05
    w_in = w_min + eps * math.tan(math.radians(30))
    pts = [V(r_min - eps, 0, -w_in), V(r_maj, 0, -w_maj), V(r_maj, 0, w_maj), V(r_min - eps, 0, w_in)]
    prof = Part.makePolygon(pts + [pts[0]])
    helix = Part.makeHelix(pitch, length + 2 * pitch, r_min - eps)
    sweep = Part.Wire(helix).makePipeShell([prof], True, True)
    sweep.translate(V(0, 0, -pitch))
    core = Part.makeCylinder(r_min, length, V(0, 0, 0), V(0, 0, 1))
    trim = Part.makeCylinder(r_maj + 1, length, V(0, 0, 0), V(0, 0, 1))
    cutter = core.fuse(sweep.common(trim))
    groove = cutter.Volume - core.Volume
    expected = math.pi * (r_maj ** 2 - r_min ** 2) * length * 0.45
    if not cutter.isValid() or groove < 0.8 * expected:
        raise RuntimeError("thread cutter failed: groove volume %.1f, expected about %.1f" % (groove, expected))
    cutter.rotate(V(0, 0, 0), V(0, 1, 0), 90)   # Z axis -> X axis
    cutter.translate(V(x0, 0, 0))
    return cutter


def m12_thread(x0, x1, open_end, clearance=None):
    """M12 x 0.5 thread cutter from x0 to x1. `open_end` is "start" or "end":
    the end that opens to the outside of the part. The cutter is lengthened
    past that end, into free air, to make it a whole number of pitches."""
    c = P.THREAD_CLEARANCE if clearance is None else clearance
    turns = int(math.ceil((x1 - x0) / P.M12_PITCH - 1e-9))
    extra = turns * P.M12_PITCH - (x1 - x0)
    start = x0 - extra if open_end == "start" else x0
    return internal_thread_cutter(P.M12_MAJOR, P.M12_PITCH, turns, c, start)


def m12_major_r(clearance=None):
    c = P.THREAD_CLEARANCE if clearance is None else clearance
    return (P.M12_MAJOR + c) / 2
