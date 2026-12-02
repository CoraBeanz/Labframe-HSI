"""How much do the estimated pupil positions matter?

The three lenses have no published prescriptions, so where their apertures
sit along the axis is an estimate (the values marked [estimate] in
parameters.py). Those positions do not move the spectrum. They only change
how much light is lost toward the two ends of the line. This script re-runs
the ray trace with each estimate pushed to other plausible values and prints
the light lost at the end of the line, compared with its middle, at three
wavelengths.

Run:  python optics/pupil_sensitivity.py
Writes: optics/results/pupil_sensitivity.json
"""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import parameters as P  # noqa: E402
import model as M  # noqa: E402

RESULTS = Path(__file__).resolve().parent / "results"
RAYS = 400       # rays across the beam in each direction. With fewer than about 200 the small losses
                 # come out too low: the grid is too coarse to see a thin sliver cut off the edge of the beam


def lost_at_end(wavelengths, **build_args):
    """Percent of light lost at the end of the line, relative to its middle."""
    o, info = M.build(**build_args)
    row = {}
    for w in wavelengths:
        centre = M.throughput(o, info, 0.0, w * 1e-3, n=RAYS)
        end = M.throughput(o, info, 1.0, w * 1e-3, n=RAYS)
        row[int(round(w))] = round(100.0 * (1.0 - end / centre), 1)
    return row


def main():
    summary = json.loads((RESULTS / f"summary_{P.GRATING_LPMM}.json").read_text())
    lo, hi = summary["usable_band_nm"]
    wavelengths = (lo + 10, P.CENTER_WAVELENGTH_NM, hi - 10)
    cases = {"as designed": lost_at_end(wavelengths)}

    # the objective: the angle its light leaves at, at the end of the slit (listed as 6 degrees)
    keep = P.OBJ_EXIT_PUPIL_DIST
    for cra in (9.0, 12.0, 15.0):
        P.OBJ_EXIT_PUPIL_DIST = P.OBJ_IMAGE_HALF_HEIGHT / math.tan(math.radians(cra))
        cases[f"objective chief ray angle {cra:.0f} deg instead of {P.OBJ_CRA_DEG:.0f}"] = lost_at_end(wavelengths)
    P.OBJ_EXIT_PUPIL_DIST = keep

    # the camera lens: how far behind its front its pupil sits
    keep = P.CAM_EP_DEPTH
    for depth in (3.5, 6.5, 8.0):
        P.CAM_EP_DEPTH = depth
        cases[f"camera lens pupil {depth:.1f} mm behind its front instead of {keep:.1f}"] = lost_at_end(wavelengths)
    P.CAM_EP_DEPTH = keep

    # the collimator: where its 12.5 mm aperture sits, as seen from the grating.
    # The model puts it in the lens plane, which is 5 mm behind the front of the lens
    front = P.X_COLL_FRONT
    for behind in (0.0, 10.0, 15.0):
        cases[f"collimator aperture {behind:.0f} mm behind its front instead of {front - P.COLL_F:.0f}"] = lost_at_end(
            wavelengths, coll_aperture_x=front - behind)

    out = dict(grating_lpmm=P.GRATING_LPMM,
               wavelengths_nm=[int(round(w)) for w in wavelengths],
               percent_lost_at_the_end_of_the_line=cases,
               note="Light at the end of the line compared with the middle of the line at the same "
                    "wavelength. A small negative number is sampling noise, not a gain.")
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "pupil_sensitivity.json").write_text(json.dumps(out, indent=2))
    width = max(len(k) for k in cases)
    print(f"{'light lost at the end of the line (%)':<{width}}  " + "  ".join(f"{w:>5} nm" for w in out["wavelengths_nm"]))
    for name, row in cases.items():
        print(f"{name:<{width}}  " + "  ".join(f"{v:>8.1f}" for v in row.values()))


if __name__ == "__main__":
    main()
