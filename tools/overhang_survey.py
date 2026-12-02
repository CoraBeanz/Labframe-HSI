"""Will these STL files print without supports? A survey by voxels.

    python tools/overhang_survey.py cad/stl/*.stl              # 0.2 mm cells
    python tools/overhang_survey.py --cell 0.1 cad/stl/core_block.stl
    python tools/overhang_survey.py --json report.json cad/stl/base.stl

Each STL is taken as it lies in the file: Z up, bed at Z = 0, which is how
cad/build.py writes them. The part is cut into cubes (voxels) of the given
size. In every layer, a cell with no plastic under it or under one of its
eight neighbours is unsupported: that is anything steeper than 45 degrees.
Unsupported cells are gathered into patches and each patch is named:

    bridge       held at both ends by supported plastic in the same layer
    partial      more than half of it is held at both ends
    cantilever   held at one side only

and listed with its height above the bed, its area, how far it reaches from
supported plastic, and the longest span. Patches under 1 mm2 that reach less
than 0.6 mm are left out: that is the staircase of an ordinary chamfer.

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


def _held_at_both_ends(cells, supported, axis, rows, cell):
    """Share of a patch whose runs along one axis end on supported plastic at
    both ends, and the longest such run."""
    patch = cells if axis == 0 else cells.T
    sup = supported if axis == 0 else supported.T
    good = total = longest = 0
    for j in np.unique(rows):
        line = patch[:, j]
        idx = np.where(line)[0]
        breaks = np.where(np.diff(idx) > 1)[0]
        starts = np.r_[idx[0], idx[breaks + 1]]
        ends = np.r_[idx[breaks], idx[-1]]
        for a, b in zip(starts, ends):
            total += b - a + 1
            if a > 0 and b < len(line) - 1 and sup[a - 1, j] and sup[b + 1, j]:
                good += b - a + 1
                longest = max(longest, b - a + 1)
    return good / max(total, 1), longest * cell


def survey(path, cell):
    mesh = trimesh.load(path)
    info = dict(file=os.path.basename(path), closed=bool(mesh.is_watertight),
                bodies=len(mesh.split(only_watertight=False)),
                size_mm=[round(float(v), 2) for v in mesh.extents], lowest_z_mm=round(float(mesh.bounds[0][2]), 3),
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
        reach_map = ndi.distance_transform_edt(~supported) * cell
        for c in range(1, count + 1):
            cells = labels == c
            area = cells.sum() * cell * cell
            reach = float(reach_map[cells].max())
            if area < 1.0 and reach < 0.6:
                continue
            ii, jj = np.where(cells)
            fx, sx = _held_at_both_ends(cells, supported, 0, jj, cell)
            fy, sy = _held_at_both_ends(cells, supported, 1, ii, cell)
            best = max(fx, fy)
            kind = "bridge" if best > 0.9 else ("partial" if best > 0.5 else "cantilever")
            patches.append(dict(
                z_mm=round(float(origin[2] + k * cell), 2), kind=kind, area_mm2=round(float(area), 1),
                reach_mm=round(reach, 2), span_mm=round(float(sx if fx >= fy else sy), 1),
                along="x" if fx >= fy else "y",
                x_mm=[round(float(origin[0] + ii.min() * cell), 1), round(float(origin[0] + ii.max() * cell), 1)],
                y_mm=[round(float(origin[1] + jj.min() * cell), 1), round(float(origin[1] + jj.max() * cell), 1)]))
    info["patches"] = patches
    return info


def main():
    ap = argparse.ArgumentParser(description="Overhang survey of print-oriented STL files.")
    ap.add_argument("files", nargs="+", help="STL files, bed at Z = 0")
    ap.add_argument("--cell", type=float, default=0.2, help="voxel size in mm (default 0.2, the layer height)")
    ap.add_argument("--top", type=int, default=12, help="how many patches to print per file, largest first")
    ap.add_argument("--json", help="also write everything found to this file")
    args = ap.parse_args()
    results = []
    # the Windows command prompt and PowerShell hand "*.stl" over as it is, so expand it here
    files = [f for pattern in args.files for f in (sorted(glob.glob(pattern)) or [pattern])]
    for path in files:
        r = survey(path, args.cell)
        results.append(r)
        print("%s  size %s mm, %.2f cm3, %s, lowest point Z = %.3f" % (
            r["file"], " x ".join("%g" % v for v in r["size_mm"]), r["volume_cm3"],
            "one closed body" if r["closed"] and r["bodies"] == 1 else "NOT ONE CLOSED BODY", r["lowest_z_mm"]))
        for g in sorted(r["patches"], key=lambda g: -g["area_mm2"])[:args.top]:
            print("    z %6.2f  %-10s  %7.1f mm2  reach %5.2f  span %5.1f along %s  x %s  y %s" % (
                g["z_mm"], g["kind"], g["area_mm2"], g["reach_mm"], g["span_mm"], g["along"], g["x_mm"], g["y_mm"]))
        kinds = [g["kind"] for g in r["patches"]]
        print("    %d patches: %d bridges, %d partial, %d cantilevers" % (
            len(kinds), kinds.count("bridge"), kinds.count("partial"), kinds.count("cantilever")))
    if args.json:
        with open(args.json, "w") as f:
            json.dump(results, f, indent=1)


if __name__ == "__main__":
    main()
