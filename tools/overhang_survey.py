"""Will these STL files print without supports? A survey by voxels.

    python tools/overhang_survey.py cad/stl/*.stl              # 0.2 mm cells
    python tools/overhang_survey.py --cell 0.1 cad/stl/core_block.stl
    python tools/overhang_survey.py --json report.json cad/stl/base.stl

Each STL is taken as it lies in the file: Z up, bed at Z = 0, which is how
cad/build.py writes them. The part is cut into cubes (voxels) of the given
size. In every layer, a cell with no plastic under it or under one of its
eight neighbours is unsupported: that is anything steeper than 45 degrees.
The unsupported cells of a layer are gathered into patches, and each patch
is named by how the plastic of its own layer carries it:

    bridge       straight lines in one direction (any direction, not only X
                 or Y) cross the whole patch and end on supported plastic at
                 both ends: a printer can lay its threads along them
    cantilever   it hangs from one side only
    partial      neither: for example a corner held on two adjacent sides

A patch is listed with the height of its underside above the bed, its area,
how far its farthest point is from the plastic that carries it, for a bridge
its longest span, and the direction it spans or reaches along, as an angle
from the X axis of the STL.

How to read the list. A round hole printed on its side shows as a run of
short "cantilever" lines, one per layer, with a reach that stays under about
1.5 mm, and ends in a small "bridge": that is its stepped roof, which prints.
What needs a second look is a long reach, or a bridge with a long span.

Single-layer patches under 1 mm2 that reach less than 0.6 mm are left out,
because the staircase of an ordinary chamfer makes thousands of them. That
also hides an overhang that is steeper than 45 degrees but narrow (under
about 5 mm wide), however tall it is. Run with --all to list those too.

The script also says whether each mesh is one closed body, as a slicer needs.
It does not replace a slicer preview. It finds the places worth looking at.

Needs numpy, scipy and trimesh (pip install trimesh scipy).
"""
import argparse
import glob
import json
import os

import numpy as np
import trimesh
from scipy import ndimage as ndi


def voxelise(mesh, cell):
    """Solid voxels, found by sending a vertical ray up every grid column and
    counting the surfaces it crosses."""
    lo, hi = mesh.bounds
    off = np.array([0.37e-3, 0.73e-3])                       # keeps the rays off the edges of triangles
    nx, ny, nz = [int(np.ceil((hi[i] - lo[i]) / cell)) + 2 for i in range(3)]
    # (the same for Z: a flat face that lies exactly at the middle height of a layer of cells would
    # fall on either side of it by rounding, and scatter single cells over the result)
    x0, y0, z0 = lo[0] - cell / 2 + off[0], lo[1] - cell / 2 + off[1], lo[2] - cell / 2 + 1.1e-4
    crossings = np.zeros((nx * ny, nz + 1), np.uint8)
    for (ax, ay, az), (bx, by, bz), (cx, cy, cz) in mesh.triangles:
        den = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
        if abs(den) < 1e-12:
            continue                                         # a vertical triangle: no ray crosses it
        i0 = max(int(np.ceil((min(ax, bx, cx) - x0) / cell)), 0)
        i1 = min(int(np.floor((max(ax, bx, cx) - x0) / cell)), nx - 1)
        j0 = max(int(np.ceil((min(ay, by, cy) - y0) / cell)), 0)
        j1 = min(int(np.floor((max(ay, by, cy) - y0) / cell)), ny - 1)
        if i1 < i0 or j1 < j0:
            continue
        gx, gy = np.meshgrid(x0 + np.arange(i0, i1 + 1) * cell, y0 + np.arange(j0, j1 + 1) * cell, indexing="ij")
        l1 = ((by - cy) * (gx - cx) + (cx - bx) * (gy - cy)) / den
        l2 = ((cy - ay) * (gx - cx) + (ax - cx) * (gy - cy)) / den
        l3 = 1 - l1 - l2
        inside = (l1 >= 0) & (l2 >= 0) & (l3 >= 0)
        if not inside.any():
            continue
        z = (l1 * az + l2 * bz + l3 * cz)[inside]
        ii, jj = np.where(inside)
        column = (ii + i0) * ny + (jj + j0)
        k = np.clip(np.ceil((z - z0) / cell).astype(int), 0, nz)
        np.add.at(crossings, (column, k), 1)
    solid = (np.cumsum(crossings, axis=1, dtype=np.uint8) % 2 == 1)[:, :nz].reshape(nx, ny, nz)
    return solid, np.array([x0, y0, z0])


def _carried_from(cells, nearest):
    """Where the plastic that carries a patch lies, seen from the patch.

    For every cell of the patch take the direction to the nearest supported
    cell. If all point the same way the patch hangs from one side (the mean
    of the unit vectors is near 1); if they point opposite ways, or all
    round, it is held on both sides (mean near 0). The second number is the
    angle of the line the directions lie along, 0 to 180 degrees from X."""
    ii, jj = np.where(cells)
    dx = (nearest[0][cells] - ii).astype(float)
    dy = (nearest[1][cells] - jj).astype(float)
    n = np.hypot(dx, dy)
    n[n == 0] = 1.0
    ux, uy = dx / n, dy / n
    one_sided = float(np.hypot(ux.mean(), uy.mean()))
    a = np.arctan2(uy, ux)
    axis = 0.5 * np.degrees(np.arctan2(np.sin(2 * a).mean(), np.cos(2 * a).mean())) % 180.0
    return one_sided, float(axis)


def _spanned(cells, supported, deg):
    """Share of a patch whose cells lie on a straight line at this angle that
    leaves the patch onto supported plastic at both ends, and the longest
    such line in cells (the two cells it ends on included)."""
    ii, jj = np.where(cells)
    nx, ny = cells.shape
    far = int(np.hypot(ii.max() - ii.min(), jj.max() - jj.min())) + 3
    c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg))
    # a slanted line is a staircase of cells: let it run one cell beside the patch, and end
    # one cell beside the supported plastic, or every edge that it runs along would count as open
    around = np.ones((3, 3), bool)
    cells = ndi.binary_dilation(cells, structure=around) & ~supported
    supported = ndi.binary_dilation(supported, structure=around)
    ok = np.ones(len(ii), bool)
    length = np.full(len(ii), 3.0)
    for sign in (1, -1):
        alive = np.ones(len(ii), bool)
        held = np.zeros(len(ii), bool)
        for t in range(1, far + 1):
            x = np.rint(ii + sign * t * c).astype(int)
            y = np.rint(jj + sign * t * s).astype(int)
            inside = (x >= 0) & (x < nx) & (y >= 0) & (y < ny)
            x, y = np.clip(x, 0, nx - 1), np.clip(y, 0, ny - 1)
            on = alive & inside & cells[x, y]
            held |= alive & ~on & inside & supported[x, y]
            length += on
            alive = on
            if not alive.any():
                break
        ok &= held
    return float(ok.mean()), float(length[ok].max()) if ok.any() else 0.0


def survey(path, cell, everything=False):
    mesh = trimesh.load(path)
    info = dict(file=os.path.basename(path), closed=bool(mesh.is_watertight),
                bodies=len(mesh.split(only_watertight=False)),
                size_mm=[round(float(v), 2) for v in mesh.extents],
                lowest_z_mm=round(float(mesh.bounds[0][2]), 3) + 0.0,      # (+ 0.0 turns a -0.0 into 0.0)
                volume_cm3=round(float(mesh.volume) / 1000, 2), cell_mm=cell)
    solid, origin = voxelise(mesh, cell)
    nz = solid.shape[2]
    around = np.ones((3, 3), bool)
    patches = []
    first = int(np.argmax(solid.any(axis=(0, 1))))           # the first solid layer lies on the bed
    for k in range(first + 1, nz):
        below = ndi.binary_dilation(solid[:, :, k - 1], structure=around)
        hanging = solid[:, :, k] & ~below
        if not hanging.any():
            continue
        supported = solid[:, :, k] & ~hanging
        labels, count = ndi.label(hanging, structure=around)
        dist, nearest = ndi.distance_transform_edt(~supported, return_indices=True)
        for c in range(1, count + 1):
            cells = labels == c
            area = cells.sum() * cell * cell
            # a cell next to supported plastic is one cell away from it, and that supported cell
            # itself stands one cell out from the plastic below: the overhang is one cell longer
            reach = float(dist[cells].max()) * cell
            if not everything and area < 1.0 and reach < 0.6:
                continue
            ii, jj = np.where(cells)
            one_sided, axis = _carried_from(cells, nearest)
            # can it be bridged? Try X, Y, and the line the carrying plastic lies along
            share, span, along = max((_spanned(cells, supported, d % 180.0) + (d % 180.0,))
                                     for d in (0.0, 90.0, axis - 4, axis - 2, axis, axis + 2, axis + 4))
            kind = "bridge" if share > 0.9 else ("cantilever" if one_sided >= 0.8 else "partial")
            reach += cell
            patches.append(dict(
                z_mm=round(float(origin[2] + (k - 0.5) * cell), 2), kind=kind, area_mm2=round(float(area), 1),
                reach_mm=round(reach, 2), span_mm=round(span * cell, 1) if kind == "bridge" else None,
                along_deg=round(along if kind == "bridge" else axis) % 180,
                x_mm=[round(float(origin[0] + ii.min() * cell), 1), round(float(origin[0] + ii.max() * cell), 1)],
                y_mm=[round(float(origin[1] + jj.min() * cell), 1), round(float(origin[1] + jj.max() * cell), 1)]))
    info["patches"] = patches
    return info


def main():
    ap = argparse.ArgumentParser(description="Overhang survey of print-oriented STL files.")
    ap.add_argument("files", nargs="+", help="STL files, bed at Z = 0")
    ap.add_argument("--cell", type=float, default=0.2, help="voxel size in mm (default 0.2, the layer height)")
    ap.add_argument("--top", type=int, default=12, help="how many patches to print per file, largest first")
    ap.add_argument("--all", action="store_true", help="also list the small patches that are left out by default")
    ap.add_argument("--json", help="also write everything found to this file")
    args = ap.parse_args()
    results = []
    # the Windows command prompt and PowerShell hand "*.stl" over as it is, so expand it here
    files = [f for pattern in args.files for f in (sorted(glob.glob(pattern)) or [pattern])]
    for path in files:
        r = survey(path, args.cell, args.all)
        results.append(r)
        print("%s  size %s mm, %.2f cm3, %s, lowest point Z = %.3f" % (
            r["file"], " x ".join("%g" % v for v in r["size_mm"]), r["volume_cm3"],
            "one closed body" if r["closed"] and r["bodies"] == 1 else "NOT ONE CLOSED BODY", r["lowest_z_mm"]))
        for g in sorted(r["patches"], key=lambda g: -g["area_mm2"])[:args.top]:
            span = "            " if g["span_mm"] is None else "span %5.1f mm" % g["span_mm"]
            along = "              " if g["kind"] == "partial" else "along %3d deg" % g["along_deg"]
            print("    underside at %6.2f  %-10s  %7.1f mm2  reach %5.2f mm  %s  %s  x %s  y %s" % (
                g["z_mm"], g["kind"], g["area_mm2"], g["reach_mm"], span, along, g["x_mm"], g["y_mm"]))
        kinds = [g["kind"] for g in r["patches"]]
        print("    %d patches: %d bridges, %d partial, %d cantilevers" % (
            len(kinds), kinds.count("bridge"), kinds.count("partial"), kinds.count("cantilever")))
    if args.json:
        with open(args.json, "w") as f:
            json.dump(results, f, indent=1)


if __name__ == "__main__":
    main()
