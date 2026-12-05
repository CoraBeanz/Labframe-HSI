# Optics

The optical design of the spectrograph as five small Python scripts. They read every dimension from [`parameters.py`](../parameters.py) and write their answers to [`results/`](results/).

| Script | Question it answers | Writes |
|---|---|---|
| [`model.py`](model.py) | Which wavelengths land where on the sensor? How sharp is the spectrum? How curved are the lines? Does all the light get through? | `summary_<pitch>.json`, `layout_<pitch>.png`, `spectrum_map_<pitch>.png`, `throughput_<pitch>.png`, `rays_<pitch>.json` |
| [`scan_geometry.py`](scan_geometry.py) | Do the scan mirror and its window pass the whole beam at every scan angle? | `scan_geometry.json`, `scan_geometry.png` |
| [`light_budget.py`](light_budget.py) | How many electrons per pixel for a given lamp and exposure? | `light_budget.json` |
| [`pupil_sensitivity.py`](pupil_sensitivity.py) | How much light is lost at the ends of the line if the estimated pupil positions of the lenses are wrong? | `pupil_sensitivity.json` |
| [`margins.py`](margins.py) | How much room is left where the other scripts do not look: before second-order light starts at the red edge, at three openings that are not in the model, in the depth of field and in the focus travel of the two lens threads? | `margins_<pitch>.json` |

`<pitch>` is the grating's lines per mm: 500 for the film (the default), 300 for the optional glass grating.

The formulas behind these results are derived in [docs/optics_math/](../docs/optics_math/README.md). Its script `derivations.py` works the same numbers out in closed form and checks them against the files in `results/`.

**To learn how the design works by running it, start with the notebook [`walkthrough.ipynb`](walkthrough.ipynb).** It follows the light one part at a time with a few lines of Python for each, builds the instrument in Optiland step by step, and tests the result. See [The walkthrough notebook](#the-walkthrough-notebook) below.

## Running them

From the repository root:

```
python optics/model.py
python optics/scan_geometry.py
python optics/light_budget.py
python optics/pupil_sensitivity.py
python optics/margins.py
```

For the 300 lines/mm grating set `HSI_GRATING=300` first (see [tools/README.md](../tools/README.md) for how on Windows). `model.py` needs [Optiland](https://github.com/HarrisonKramer/optiland), version 0.6 or newer. `scan_geometry.py` needs only NumPy and Matplotlib, and `light_budget.py` needs nothing beyond Python. Run `model.py` first: the light budget, the pupil check and the margins read its summary file. `pupil_sensitivity.py` and `margins.py` need Optiland too. `pupil_sensitivity.py` is the slow one, a minute or two, because it traces a grid of 400 by 400 rays for each of its cases.

## The walkthrough notebook

[`walkthrough.ipynb`](walkthrough.ipynb) is a Jupyter notebook in four parts. GitHub shows it with all its plots, so it can be read without running anything.

| Part | What it does |
|---|---|
| 1. The design | Scan mirror, objective and slit, collimator, grating, camera lens and sensor: one small function for each, then all of them in a chain. Scale, smile, keystone and spectral resolution come out of that chain |
| 2. Testing the math | The same instrument built in Optiland from eight surfaces and compared with the functions of part 1, then the full model of `model.py` for the light along the line, and the automatic checks of `derivations.py` |
| 3. Testing the design | What a small error in the build does, where second-order light begins, and how much light there is |
| 4. What the sensor should show | Simulated frames for a fluorescent lamp and a halogen lamp, and six things to check on the first real frames |

To run it, from the repository root:

```
pip install numpy matplotlib optiland jupyterlab
jupyter lab optics/walkthrough.ipynb
```

It takes about half a minute from top to bottom and writes no files. It reads `parameters.py`, `model.py`, `light_budget.py`, `docs/optics_math/derivations.py` and the files in `results/`, and it stops with an error if its own numbers and those disagree. It is written for the 500 lines/mm film.

The plots stored in the notebook are those of the design as it stands. After a change to an optical value in `parameters.py`, run the scripts above first and then run the notebook again in place:

```
jupyter nbconvert --to notebook --execute --inplace optics/walkthrough.ipynb
```

Sentences in the notebook that quote a number (for example "4 to 9 pixels") are written by hand, so read them against the new output after such a change.

## The layout

![Top view of the light path](results/layout_500.png)

Scene, scan mirror, 12 mm objective, 50 µm slit, 25 mm collimator, 495 nm long-pass filter, 500 lines/mm grating, 16 mm camera lens, sensor. [docs/how_it_works.md](../docs/how_it_works.md) explains each part.

## Results

| | 500 lines/mm | 300 lines/mm |
|---|---|---|
| Camera arm angle | 21.72° | 13.00° |
| Wavelengths on the sensor | 507 to 961 nm | 348 to 1141 nm |
| Wavelengths that can be used, with a filter whose edge is at exactly 495 nm | 507 to 961 nm | 495 to 970 nm |
| Red limit to keep to with any filter | 958 nm | 958 nm |
| nm per pixel | 0.357 | 0.625 |
| Slit image on the sensor | 34 µm, 11 pixels | 32 µm, 11 pixels |
| Spectral resolution | 4.0 nm | 6.7 nm |
| Smile at the ends of the slit | 4.1 to 8.6 pixels | 2.3 to 4.7 pixels |
| Keystone at the ends of the slit | 3.1 pixels | 1.2 pixels |
| Field along the slit | 18.2° (320 mm at 1 m) | the same |
| Line thickness | 4.2 mrad (4.2 mm at 1 m) | the same |
| Slit length in use | 3.85 mm of the 10 mm | the same |
| Cone accepted at the slit | f/3.2 | the same |
| Free of second-order light, with a filter whose edge is at exactly 495 nm | over the whole range, with 9 nm in hand | below 970 nm |

The usable range starts at the filter's edge, 495 nm, where about half the light passes. It ends at 970 nm, where second-order light begins. The filter's edge is a slope, not a wall: a filter whose edge sits at exactly 495 nm still passes 20% at 490 nm and about 5% at 485 nm, and second-order light of 485 nm lands where first-order light of 970 nm lands. `model.py` therefore counts second-order light from twice 485 nm (`FILTER_LEAK_NM` in `parameters.py`). Those are the figures of a nominal filter. The edge of an individual one may sit 6 nm either side, which puts the limit anywhere from 958 to 982 nm. The 300 lines/mm sensor reaches beyond both ends, so its resolution, smile and keystone are given for 495 to 970 nm. For the 500 lines/mm film the sensor ends at 961 nm, 9 nm short of the nominal limit. See [Margins](#margins) below.

Smile is how far a spectral line has curved sideways by the end of the slit. Keystone is how much longer the picture of the slit is at the two ends of the spectrum than in its middle, counted at one end of the line. The whole 800 pixel line grows by twice that. Both are given for the very ends of the usable range (`smile_px_at_the_ends_of_the_usable_range` and `keystone_spread_px_over_the_whole_usable_range` in the summary file). The plot below and the per-wavelength entries of the summary stop 10 nm inside each end, where the smile is 4.2 to 8.4 pixels and the keystone 2.8 (2.4 to 4.6 and 1.1 for 300 lines/mm).

### Wavelength scale and smile

![Wavelength against pixel column, and smile](results/spectrum_map_500.png)

Left: the wavelength scale is close to a straight line. `pixel_to_nm_cubic` in the summary file is a cubic fit to it, good to 0.02 nm. Right: how far a spectral line curves away from its middle, as a function of the row. Both are fixed properties of the layout and are calibrated out with a lamp.

### Light along the slit, and why the 12 mm lens is the objective

![Relative light along the slit for the two candidate objectives](results/throughput_500.png)

With the 12 mm CIL122 as the objective the light is even along the line to within about 5%. The only drop is at the very ends of the line at the far-red end of the spectrum, where the beam just reaches the edge of the filter. With the 16 mm CIL161 the ends of the line lose 18 to 27%, because its light leaves at a steeper angle and part of it misses the camera lens. This is what would normally call for a field lens at the slit. Choosing the 12 mm lens avoids it.

The three curves in each plot sit at slightly different heights (0.95 at 517 nm, 1.04 at 951 nm) even in the middle of the line. That is the grating, not a fault: seen through the grating, the camera lens's opening looks wider to red light than to green.

### Scan mirror and window

![Scan chamber from above with the beam at three scan angles](results/scan_geometry.png)

The mirror's face is 7.1 mm from the motor shaft, so the beam walks across it as it turns: up to 1.4 mm from the middle, 2.6 mm from end to end. Over the whole ±20° scan the beam stays at least 3.4 mm inside the mirror's edge and 1.4 mm inside the window. The script exits with an error if either margin goes negative.

### How big the beam is on each part

From `beam_radius_on_parts_mm` in the summary. These sized the openings in the CAD.

| Part | Beam radius | Opening |
|---|---|---|
| Objective pupil | 2.8 mm | lens |
| Collimator | 6.2 mm | 12.5 mm lens aperture |
| Opening in the grating wall, ahead of the filter | 5.9 mm | 12.2 mm hole |
| Filter | 5.8 mm | 12.5 mm disc, 11.7 mm of it counted as clear |
| Hole between the filter and the grating | 5.8 mm | 11.6 mm hole |
| Grating | 5.7 mm | 11.6 mm hole in the cartridge |
| Camera lens | 3.9 mm | 7.8 mm pupil, the stop |

The beam is sized to just fill the 12.5 mm filter and collimator: these are the largest parts on hand.

The radii in the table are measured on the rays that reach the sensor, so they are radii after clipping and can never be larger than the openings. At the corners of the picture (the ends of the line at the ends of the spectrum) the full beam is up to 0.7 mm larger in radius than the collimator's aperture and about 0.5 mm larger than the holes in the grating wall. The light outside the openings is lost there. That loss is the 5% drop in the plot above, and it is all there is: in the middle of the line and in the middle of the spectrum nothing is clipped.

Three more openings exist in the CAD and are left out of the model because the beam clears them: the field mask in front of the slit (by 0.7 mm along the slit and 1.2 mm across it), the bore behind the slit (by 1.4 mm) and the hole in the grating wall behind the cartridge (by 1.0 mm). `margins.py` follows the beam through all three and writes these clearances.

### Margins

`margins.py` prints the room the design has in the places the other scripts do not look at, and writes it to `margins_<pitch>.json`. For the 500 lines/mm film:

| | |
|---|---|
| Second-order light is counted from | 970 nm for a filter whose edge is at exactly 495 nm. That is 9 nm (0.08 mm) beyond the red edge of the sensor |
| Second-order light as a share of the signal, for that filter | about 0.1% at the red edge, 1.5% at 970 nm, about 9% at 980 nm, about 27% at 990 nm |
| With the filter's edge 6 nm low, the end of its tolerance | The limit falls at 958 nm, 3.4 nm inside the red edge of the sensor: the last 10 columns carry about 2% second-order light |
| With the filter's edge 6 nm high | The limit falls at 982 nm, and the share at the red edge is 0.01% |
| Beam to the edge of the field mask | 0.7 mm along the slit, 1.2 mm across it |
| Beam to the bore behind the slit | 1.4 mm |
| Beam to the hole behind the cartridge | 1.0 mm |
| Full beam larger than the opening, in radius, at the corners of the picture | collimator 0.7 mm, wall opening 0.4 mm, filter 0.6 mm, hole behind the filter 0.5 mm, grating 0.4 mm |
| Sharp, with the objective focused at 1 m | from 0.65 m to 2.2 m |
| Collimator focus travel | 2.0 mm inward, where the lens reaches the end of the thread and its shoulder meets the block at the same moment, and 3.0 mm outward, to the grating wall. The inward figure assumes 9.0 mm of thread on the lens: each 0.1 mm less takes 0.1 mm off it |
| Back focus of the 25 mm lens that can be taken up | 7.9 to 11.05 mm, for a slit foil 0 to 1.25 mm deep in its disc and 9.0 mm of thread. A reading of 8.5 to 10.5 mm means print as it is |
| Objective focus travel left with the deepest foil | 0.95 mm |

The strengths of the second-order light are rough, good to a factor of a few. They rest on SCHOTT's data sheet for the filter glass (`FILTER_INTERNAL_T` in `parameters.py`), read between its points the way glass makers do it (on the double logarithm of the transmission, which keeps the shape of the edge), on a halogen lamp, on the light budget's sensor curve, and on the assumption that the film is half as efficient in second order as in first. Where the limit lies depends on the individual filter, as the table says. The rule that holds for any filter within its tolerance: do not use columns that the wavelength calibration places beyond 958 nm.

For the 300 lines/mm grating the 970 nm limit lies on the sensor, so the script reports a negative margin there.

### Light level

`light_budget.py` prints a small table of electrons per pixel. Its assumptions (lamp power and distance, reflectance, transmission of each part, sensor sensitivity) are named numbers at the top of the file. The defaults give 10 to 30 electrons per pixel per 30 ms, or 1000 to 4000 per resolved element. See [docs/design_notes.md](../docs/design_notes.md#light-level).

## What the model is and is not

The three lenses are commercial M12 lenses with no published prescriptions. Each one is modelled as a perfect thin lens with the right focal length and with its pupil in the right place. That is enough to answer everything this design depends on: where each wavelength lands, smile and keystone, vignetting, and beam sizes.

It does not predict lens blur. The slit's image is 11 pixels wide, so a pixel or two of blur changes the resolution very little.

The pupil positions of the lenses are estimates (marked `[estimate]` in `parameters.py`). For the collimator the model simply puts its 12.5 mm aperture in the lens plane, 5 mm behind the front of the lens. These positions affect only the throughput curves. `pupil_sensitivity.py` re-runs the model with other values to show how much:

| If the estimate is wrong like this | Light lost at the ends of the line |
|---|---|
| As designed | 1% at 517 nm, 5% at 951 nm |
| The objective's light leaves at up to 9° instead of the listed 6° | no change |
| The objective's light leaves at 12° | 2% at 517 nm, 7% at 951 nm |
| The objective's light leaves at 15° | 6% at 517 nm, 1% at 740 nm, 11% at 951 nm |
| The camera lens's pupil sits 8 mm behind its front instead of 5 mm | 6% at 517 nm, 1% at 740 nm, 9% at 951 nm |
| The camera lens's pupil sits 3.5 mm behind its front | none at 517 nm, 3% at 951 nm |
| The collimator's aperture sits 10 mm behind its front instead of 5 mm | 5% at 517 nm, 2% at 740 nm, 9% at 951 nm |
| The collimator's aperture sits 15 mm behind its front | 9% at 517 nm, 7% at 740 nm, 14% at 951 nm |
| The collimator's aperture sits at its front | none at 517 nm, 3% at 951 nm |

So the objective has room to spare up to about 12°. The camera lens's pupil and the collimator's aperture cost more light in the corners of the picture the deeper they sit in their lenses: up to 14% in the worst case tried. It is a smooth fall-off in every case, and dividing by a white reference removes it. The script traces a grid of 400 by 400 rays per case. With a coarser grid, the small losses come out too small.
