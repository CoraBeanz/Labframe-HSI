# Optics

The optical design of the spectrograph as three small Python scripts. They read every dimension from [`parameters.py`](../parameters.py) and write their answers to [`results/`](results/).

| Script | Question it answers | Writes |
|---|---|---|
| [`model.py`](model.py) | Which wavelengths land where on the sensor? How sharp is the spectrum? How curved are the lines? Does all the light get through? | `summary_<pitch>.json`, `layout_<pitch>.png`, `spectrum_map_<pitch>.png`, `throughput_<pitch>.png`, `rays_<pitch>.json` |
| [`scan_geometry.py`](scan_geometry.py) | Do the scan mirror and its window pass the whole beam at every scan angle? | `scan_geometry.json`, `scan_geometry.png` |
| [`light_budget.py`](light_budget.py) | How many electrons per pixel for a given lamp and exposure? | `light_budget.json` |

`<pitch>` is the grating's lines per mm: 500 for the film (the default), 300 for the optional glass grating.

## Running them

From the repository root:

```
python optics/model.py
python optics/scan_geometry.py
python optics/light_budget.py
```

For the 300 lines/mm grating set `HSI_GRATING=300` first (see [tools/README.md](../tools/README.md) for how on Windows). `model.py` needs [Optiland](https://github.com/HarrisonKramer/optiland). `scan_geometry.py` needs only NumPy and Matplotlib, and `light_budget.py` needs nothing beyond Python. Run `model.py` first: the light budget reads its summary file.

## The layout

![Top view of the light path](results/layout_500.png)

Scene, scan mirror, 12 mm objective, 50 µm slit, 25 mm collimator, 495 nm long-pass filter, 500 lines/mm grating, 16 mm camera lens, sensor. [docs/how_it_works.md](../docs/how_it_works.md) explains each part.

## Results

| | 500 lines/mm | 300 lines/mm |
|---|---|---|
| Camera arm angle | 21.72° | 13.00° |
| Wavelengths on the sensor | 507 to 961 nm | 380 to 1141 nm |
| nm per pixel | 0.357 | 0.625 |
| Slit image on the sensor | 34 µm, 11 pixels | 34 µm, 11 pixels |
| Spectral resolution | 4.05 nm | 6.75 nm |
| Smile at the ends of the slit | 4.3 to 8.6 pixels | 1.9 to 5.8 pixels |
| Keystone | 2.9 pixels | 3.0 pixels |
| Field along the slit | 18.2° (320 mm at 1 m) | the same |
| Line thickness | 4.2 mrad (4.2 mm at 1 m) | the same |
| Slit length in use | 3.85 mm of the 10 mm | the same |
| Cone accepted at the slit | f/3.2 | the same |
| Second order stays off the sensor | over the whole range | below 990 nm |

### Wavelength scale and smile

![Wavelength against pixel column, and smile](results/spectrum_map_500.png)

Left: the wavelength scale is close to a straight line. `pixel_to_nm_cubic` in the summary file is a cubic fit to it, good to 0.02 nm. Right: how far a spectral line curves away from its middle, as a function of the row. Both are fixed properties of the layout and are calibrated out with a lamp.

### Light along the slit, and why the 12 mm lens is the objective

![Relative light along the slit for the two candidate objectives](results/throughput_500.png)

With the 12 mm CIL122 as the objective the light is even along the whole line. With the 16 mm CIL161 the ends of the line lose 20 to 27%, because its light leaves at a steeper angle and part of it misses the camera lens. This is what would normally call for a field lens at the slit. Choosing the 12 mm lens avoids it.

### Scan mirror and window

![Scan chamber from above with the beam at three scan angles](results/scan_geometry.png)

The mirror's face is 7.1 mm from the motor shaft, so the beam walks 1.4 mm across it as it turns. Over the whole ±20° scan the beam stays at least 3.4 mm inside the mirror's edge and 1.4 mm inside the window. The script exits with an error if either margin goes negative.

### How big the beam is on each part

From `beam_radius_on_parts_mm` in the summary. These sized the openings in the CAD.

| Part | Beam radius | Opening |
|---|---|---|
| Objective pupil | 2.8 mm | lens |
| Collimator | 6.2 mm | 12.5 mm lens aperture |
| Filter | 5.8 mm | 12.5 mm disc |
| Grating | 5.7 mm | 11.6 mm hole in the cartridge |
| Camera lens | 3.9 mm | 7.8 mm pupil, the stop |

### Light level

`light_budget.py` prints a small table of electrons per pixel. Its assumptions (lamp power and distance, reflectance, transmission of each part, sensor sensitivity) are named numbers at the top of the file. The defaults give 10 to 30 electrons per pixel per 30 ms, or 1000 to 4000 per resolved element. See [docs/design_notes.md](../docs/design_notes.md#light-level).

## What the model is and is not

The three lenses are commercial M12 lenses with no published prescriptions. Each one is modelled as a perfect thin lens with the right focal length and with its pupil in the right place. That is enough to answer everything this design depends on: where each wavelength lands, smile and keystone, vignetting, and beam sizes.

It does not predict lens blur. The slit's image is 11 pixels wide, so a pixel or two of blur changes the resolution very little.

The pupil positions of the lenses are estimates (marked `[estimate]` in `parameters.py`). They affect only the throughput curves, and those are flat with room to spare for the 12 mm objective.
