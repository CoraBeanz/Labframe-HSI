"""How much signal to expect: electrons per pixel for a given lamp and exposure.

Run it from the repo root:

    python optics/light_budget.py

This is a back-of-envelope estimate, good to a factor of two or three. Every
assumption is a named number at the top of this file, so change them to match
your lamp and scene and run it again. It writes optics/results/light_budget.json.

With HSI_GRATING=300 set it is the estimate for the glass grating of
docs/glass_grating.md: the grating's efficiency is then taken wavelength by
wavelength from T_GRATING_GLASS, and the result goes to light_budget_300.json.

The chain: lamp -> scene (a matte surface) -> scan mirror -> objective -> slit
-> collimator -> filter -> grating -> camera lens -> sensor.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import parameters as P  # noqa: E402

RESULTS = Path(__file__).resolve().parent / "results"

# ---- assumptions (all estimates) -------------------------------------------
LAMP_W = 50.0            # electrical power of a halogen lamp
LAMP_RADIANT = 0.8       # fraction of that power that leaves as light and heat radiation
LAMP_TEMP_K = 2900.0     # filament temperature: sets how the light is spread over wavelength
LAMP_DIST_M = 0.5        # lamp to scene
LAMP_BEAM_GAIN = 1.0     # 1 = bare bulb shining in all directions; about 4 for a work light with a reflector
SCENE_REFLECTANCE = 0.5  # matte surface
EXPOSURE_S = 0.030
T_MIRROR = 0.90          # first-surface aluminium mirror
T_LENS = 0.85            # each of the three M12 lenses
T_FILTER = 0.90          # GG-495 above its cut-on
T_GRATING = 0.20         # first-order efficiency of the film grating: a guess
# first-order efficiency of the Thorlabs GT25-03 glass grating (300 lines/mm, blazed for the visible),
# read off the plot on Thorlabs' page on 2026-12-19, to about 0.03. For the GTI25-03, blazed for the
# near infrared, the same plot read: 520: 0.40, 600: 0.58, 700: 0.64, 800: 0.62, 900: 0.56, 950: 0.52
T_GRATING_GLASS = {520: 0.74, 600: 0.70, 700: 0.60, 800: 0.50, 900: 0.39, 950: 0.36}
GLASS = P.GRATING_LPMM == 300    # the 300 lines/mm build is the one for the glass grating
# quantum efficiency of the OV9281: typical for this kind of sensor, not from a datasheet
QE = {520: 0.56, 600: 0.60, 700: 0.45, 800: 0.25, 900: 0.10, 950: 0.06}

H, C, KB, SIGMA = 6.626e-34, 2.998e8, 1.381e-23, 5.670e-8


def blackbody_fraction_per_nm(wl_nm, temp_k):
    """Fraction of a blackbody's total power that falls in 1 nm at wl_nm."""
    wl = wl_nm * 1e-9
    b = 2 * H * C ** 2 / wl ** 5 / (math.exp(H * C / (wl * KB * temp_k)) - 1)   # W / m^3 / sr
    return math.pi * b * 1e-9 / (SIGMA * temp_k ** 4)


def summary_numbers():
    """Read the optical results the estimate needs (run optics/model.py first)."""
    f = RESULTS / f"summary_{P.GRATING_LPMM}.json"
    if not f.exists():
        sys.exit(f"{f} is missing: run optics/model.py first")
    s = json.loads(f.read_text())
    fwhm = sorted(v["fwhm_nm"] for v in s["resolution"].values())[len(s["resolution"]) // 2]
    px_wide = sorted(v["slit_image_px"] for v in s["resolution"].values())[len(s["resolution"]) // 2]
    return fwhm, px_wide, s["f_number_at_sensor"], s["scene"]["ifov_across_mrad"] / s["scene"]["ifov_along_per_px_mrad"]


def estimate():
    fwhm_nm, px_wide, fnum, px_tall = summary_numbers()
    irradiance = LAMP_W * LAMP_RADIANT * LAMP_BEAM_GAIN / (4 * math.pi * LAMP_DIST_M ** 2)   # W/m^2 on the scene
    before_grating = T_MIRROR * T_LENS ** 3 * T_FILTER
    transmission = before_grating * T_GRATING
    pixel_area = (P.PIXEL * 1e-3) ** 2
    rows = {}
    for wl, qe in QE.items():
        e_scene = irradiance * blackbody_fraction_per_nm(wl, LAMP_TEMP_K)       # W/m^2/nm on the scene
        radiance = SCENE_REFLECTANCE * e_scene / math.pi                        # W/m^2/sr/nm leaving it
        if GLASS:
            transmission = before_grating * T_GRATING_GLASS[wl]
        e_pixel = radiance * transmission * math.pi / (4 * fnum ** 2)           # W/m^2/nm on the sensor
        watts = e_pixel * pixel_area * fwhm_nm       # each pixel collects the band the slit lets onto it
        photons = watts * EXPOSURE_S * (wl * 1e-9) / (H * C)
        electrons = photons * qe
        element = electrons * px_wide * px_tall      # one resolution element: slit image wide, one line thick
        rows[wl] = dict(electrons_per_pixel=round(electrons, 1),
                        electrons_per_resolution_element=round(element),
                        shot_noise_snr_per_element=round(math.sqrt(element), 1))
    path = (dict(transmission_before_the_grating=round(before_grating, 3), grating_efficiency=T_GRATING_GLASS)
            if GLASS else dict(transmission=round(transmission, 3)))
    return dict(
        assumptions=dict(lamp_w=LAMP_W, lamp_radiant_fraction=LAMP_RADIANT, lamp_temp_k=LAMP_TEMP_K,
                         lamp_dist_m=LAMP_DIST_M, lamp_beam_gain=LAMP_BEAM_GAIN,
                         scene_reflectance=SCENE_REFLECTANCE, exposure_s=EXPOSURE_S, **path, qe=QE),
        irradiance_on_scene_w_m2=round(irradiance, 1),
        band_per_pixel_nm=round(fwhm_nm, 2),
        resolution_element_px=[round(px_wide, 1), round(px_tall, 1)],
        by_wavelength_nm=rows,
        note="electrons_per_pixel is for one 3 um pixel in one exposure. A resolution element is the block "
             "of pixels that one point of the scene and one wavelength spreads over, so summing over it "
             "costs no resolution.",
    )


def main():
    RESULTS.mkdir(exist_ok=True)
    out = estimate()
    (RESULTS / ("light_budget_300.json" if GLASS else "light_budget.json")).write_text(json.dumps(out, indent=2))
    a = out["assumptions"]
    path = (f"glass grating, {a['transmission_before_the_grating']} of the light reaching it" if GLASS
            else f"transmission {a['transmission']}")
    print(f"{a['lamp_w']:.0f} W halogen at {a['lamp_dist_m']} m (beam gain {a['lamp_beam_gain']}), "
          f"reflectance {a['scene_reflectance']}, exposure {a['exposure_s'] * 1e3:.0f} ms, {path}")
    print(f"resolution element: {out['resolution_element_px'][0]} x {out['resolution_element_px'][1]} pixels")
    print(f"{'nm':>5} {'e-/pixel':>10} {'e-/element':>12} {'SNR':>6}")
    for wl, r in out["by_wavelength_nm"].items():
        print(f"{wl:>5} {r['electrons_per_pixel']:>10} {r['electrons_per_resolution_element']:>12} "
              f"{r['shot_noise_snr_per_element']:>6}")


if __name__ == "__main__":
    main()
