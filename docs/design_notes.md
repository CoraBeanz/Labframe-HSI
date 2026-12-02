# Design notes

Why the instrument is the way it is. [how_it_works.md](how_it_works.md) explains what each part does. This page records the choices, the reasons, the tolerances, and what is still uncertain.

## What was asked for

- Very simple and reliable, 3D-printable, easy to assemble.
- Well-defined mating surfaces. The previous build's tolerances were shaky.
- Sits on the bench (lab frame) and views the SO-101 arm and its surroundings. It does not ride on the arm.
- Reuse the previous build's parts. Buying a cheap part is fine where it clearly helps.
- Runs from a Windows PC over USB. No Jetson.

## The main choices

| Choice | Reason | What was considered instead |
|---|---|---|
| Push-broom spectrograph: slit, collimator, transmission grating, camera lens | It is the simplest layout that gives a full spectrum per pixel, and every optical part for it is already owned. | Nothing else fits the owned parts. |
| A bought 50 µm slit (Thorlabs S50LK) | A slit of even width is the single biggest step up in quality: the spectral resolution and the brightness become the same all along the line. It also comes as a 1 inch disc, which is easy to seat. | Razor blades, as in the previous build. A printed disc for two blade pieces is still included for a first look while the slit ships. |
| 12 mm lens as the objective | Its light leaves within 6° of the axis, so it all gets through the spectrograph without a field lens. See the throughput figures in [optics/README.md](../optics/README.md). | The 16 mm lens loses 19 to 28% at the ends of the line. |
| 16 mm lens as the camera lens, in the camera board's own holder | The holder already sets the lens squarely over the sensor. Nothing printed sits between lens and sensor. | A printed M12 holder for the sensor: one more thread to get right. |
| The camera lens is the aperture stop | No extra stop part is needed. The spectrograph accepts f/3.2 from the slit, and the f/2 objective fills that with room to spare, so small pupil mismatches cost nothing. | A printed stop washer on the objective, as in the previous build. |
| 500 lines/mm film grating | Owned. Puts 507 to 961 nm on the sensor at 0.36 nm per pixel. | A 300 lines/mm glass grating is an optional upgrade, see below. |
| GG-495 long-pass filter | Owned. Keeps second-order light off the sensor over the whole range. | |
| Stepper-driven scan mirror, reused whole | Motor, clamp, mirror, magnet, hall sensor, controller board and firmware all exist and work from a PC. | The galvo kit: it needs a ±15 V supply and an analog drive signal, and its mirrors are small. It can come later if speed matters. |
| Arducam B0332 (OV9281) as the sensor | Mono, global shutter, shows up on a PC as an ordinary USB camera. | The previous camera needed the Jetson. |

## Numbers

From [`optics/results/summary_500.json`](../optics/results/summary_500.json) and [`summary_300.json`](../optics/results/summary_300.json).

| | 500 lines/mm film (default) | 300 lines/mm glass (option) |
|---|---|---|
| Camera arm angle | 21.72° | 13.00° |
| Wavelengths on the sensor | 507 to 961 nm | 380 to 1141 nm |
| Usable without order overlap | 507 to 961 nm | 495 to 990 nm |
| nm per pixel | 0.357 | 0.625 |
| Spectral resolution (slit image) | 4.05 nm, 11 pixels | 6.75 nm, 11 pixels |
| Smile at the ends of the slit | 4.3 to 8.6 pixels | 1.9 to 5.8 pixels |
| Keystone | 2.9 pixels | 3.0 pixels |
| Zero order lands | 6.2 mm from the sensor centre | 3.6 mm from the sensor centre |
| Field along the slit | 18.2° | 18.2° |
| Line thickness | 4.2 mrad (0.24°) | 4.2 mrad |
| f-number accepted at the slit | 3.2 | 3.2 |

## Mechanical principles

These are the rules the printed parts follow. They are the answer to "shaky tolerances".

1. **The parts that must line up share one bore.** The objective, the slit and the collimator all sit in the core block. The printer draws that bore as a stack of circles, so the three are concentric however the rest of the instrument comes out.
2. **Every part seats on named faces.** The core block sits on a pad (bottom), against the front wall (side) and against the partition (front): three, two and one points of contact, so it has exactly one position. Screws only hold it there.
3. **The slit seats on a printed top surface.** The face the slit disc presses against is the top of a solid layer in the print, which is the flattest, cleanest surface a printer makes. Two 45° ramps and the 45° nose of the clamp push the disc onto that face and centre it at the same time.
4. **Edges are chamfered where a face is a datum.** The first layers of a print bulge outward a little. A 0.8 mm chamfer on every edge of the core block keeps that bulge off the faces it seats on.
5. **Printed-to-printed joints are only in parallel light.** Between the collimator and the camera lens a small sideways error moves nothing and blurs nothing. The block-to-base joint and the camera mount are both there.
6. **The grating angle is printed in.** The camera arm leaves at 21.7°, set by the shape of the base. Being off by 0.5° only shifts the spectrum by 16 nm, which the wavelength calibration absorbs.
7. **The camera plate floats, the lens rest locates.** The camera lens slides into a ring inside the base. The plate that carries the camera board has slots, so it settles wherever the lens puts it and is then clamped.
8. **Nothing needs supports**, and each part prints in the orientation that makes its important surfaces accurate. Both lens threads print standing upright.
9. **A fit coupon comes first.** Printers differ in how tight they make a fine thread. The coupon has three thread clearances to try, and the core block is provided in all three.
10. **Screws that get undone go into brass inserts**, not into plastic.
11. **The checks are automatic.** `cad/build.py` fails if any two parts overlap, if the mirror cannot make a full turn, or if an STL is not one closed surface. `optics/scan_geometry.py` fails if the beam is clipped at any scan angle.

## Adjustments

There are five. Each is made once and then locked, except the objective focus.

| Adjustment | How it is made | How it is held |
|---|---|---|
| Camera lens focus, at infinity | Turn the 16 mm lens in the camera's holder while looking at something far away | PTFE tape on the thread, or the holder's own lock |
| Collimator focus | Turn the 25 mm lens in the core block until spectral lines are sharpest | PTFE tape on the thread |
| Camera clocking | Loosen two screws and turn the camera plate until the spectrum runs along the pixel rows | The two screws |
| Slit clocking | Loosen the clamp and turn the disc until spectral lines stand upright | The clamp |
| Objective focus | Turn the 12 mm lens until the scene is sharp along the slit | PTFE tape on the thread |

## How far things can be off

| If this is off by | The effect is | Taken up by |
|---|---|---|
| Camera arm angle, 0.5° | Spectrum shifts 16 nm | Wavelength calibration |
| Sensor off the camera lens axis, 0.2 mm | Spectrum shifts 24 nm | Wavelength calibration |
| Collimator sideways, 0.1 mm | Spectrum shifts 7 nm | Wavelength calibration |
| Grating turned in its plane, 1° | Spectrum band tilts 22 pixels end to end | Camera clocking |
| Slit turned in its plane, 1° | Spectral lines lean 14 pixels top to bottom | Slit clocking |
| Objective focus | ±80 µm before the line blurs | A sixth of a turn of the lens |
| Camera lens and collimator focus | ±20 µm at the sensor, ±50 µm at the collimator | A tenth of a turn of the collimator |
| 25 mm lens back focus different from 9 mm | Works from 7 to 12 mm | Collimator focus travel |
| Slit foil depth in its disc | Any depth works if the face nearer the foil points at the objective | Objective and collimator focus |
| Scan mirror height on the shaft, 1 mm | Nothing: 4 mm of spare mirror above and below the beam | |

## Light level

[`optics/light_budget.py`](../optics/light_budget.py) estimates the signal. With its default assumptions (bare 50 W halogen bulb 0.5 m from a matte surface of 50% reflectance, 30 ms exposure, film grating at 20% efficiency, 10% of the light surviving the whole path):

| Wavelength | Electrons per pixel | Per resolved element (11 × 10 pixels) | Signal to noise per element |
|---|---|---|---|
| 500 nm | 9 | 1000 | 32 |
| 600 nm | 24 | 2900 | 53 |
| 700 nm | 32 | 3800 | 61 |
| 800 nm | 25 | 3000 | 55 |
| 900 nm | 13 | 1500 | 39 |
| 950 nm | 8 | 960 | 31 |

This is an estimate, good to a factor of two or three. The sensor's sensitivity curve and the film's efficiency are guesses. What it says for practice:

- A work light with a reflector, pointed at the scene, gives about four times more than a bare bulb.
- The camera sends 8-bit video, so single pixels at these levels are only a few counts. Use the camera's gain, longer exposures (100 to 200 ms per line is fine for a still scene), and add pixels together. Adding the 11 × 10 pixels of one resolved element costs no detail.
- A full 178-line scan at 100 ms per line takes about 20 seconds.
- A blazed glass grating would give two to three times more light than the film.

## Stray light

- The zero order (light the grating does not bend) enters the camera lens 21.7° off axis and lands 6.2 mm from the sensor centre, on the inside of the camera's lens holder. It misses the sensor, but some of it will scatter. If the dark parts of the spectrum look grey, that is the first suspect. A strip of black flocking or matte black paint inside the holder helps, and so does black tape over the back of the camera board.
- Print everything in black, matte if you have it.
- The filter and the grating sit in slots in one wall that closes off the camera compartment, and the lid has a curtain that overlaps the top of that wall.
- A field mask in front of the slit and a narrow bore behind it keep the objective's unused light out.

## What is reused from the previous build

| Part | Used here as |
|---|---|
| Commonlands CIL122, 12 mm f/2 | Objective |
| Arducam LN016, 25 mm f/2 | Collimator |
| Commonlands CIL161, 16 mm f/2 | Camera lens |
| Edmund 54-652 GG-495 filter, 12.5 mm | Order-sorting filter |
| 500 lines/mm grating film | Grating |
| NEMA 8 stepper, printed mirror clamp, 20 × 20 × 3 mm mirror, 5 mm magnet, A3144 hall sensor and its breakout | Scan mirror, unchanged |
| Scan controller board (ESP32, TMC2209, 12 V supply) and its firmware | Scan controller, unchanged |
| M3 and M2 heat-set inserts and screws | Fasteners |

Not used: the galvo kit, the two uxcell M12 holders, the Jetson and its camera.

## What is still uncertain

1. **Printed M12 × 0.5 threads.** They work on a well-tuned printer at 0.1 mm layers, and the fit coupon finds the right clearance. If your printer cannot make them, an M12 × 0.5 tap run through a slightly tight thread fixes it.
2. **Estimated dimensions.** A few numbers in `parameters.py` are marked `[estimate]`: the depth of the slit foil in its disc, where the pupils sit inside the lenses, and the height of the sensor above its board. The focus adjustments cover the foil depth and the sensor height. The pupil positions only change how evenly the line is lit: a few percent at its ends, see the table at the end of [optics/README.md](../optics/README.md). The one number that could matter before printing is the back focus of the 25 mm lens, see [measure_first.md](measure_first.md).
3. **Lens blur is not modelled.** The lenses have no published prescriptions, so the model treats each as a perfect lens with the right focal length and pupil. The slit image is 11 pixels wide, so a pixel or two of blur changes little. How well the lenses hold focus from 507 to 961 nm at once is unknown: if the two ends of the spectrum cannot both be sharp, focus the collimator for the middle.
4. **Stray light from the zero order**, as above.
5. **The film grating's efficiency and flatness.** Film is not flat like glass, which can soften the spectrum slightly.

## Options for later

- **300 lines/mm glass grating** (Thorlabs GT13-03 or GTI25-03). More light, at 6.75 nm resolution instead of 4 nm. It needs `base_300.stl` and `lid_300.stl`, which are already built, and one of the glass cartridges. A blazed grating sends most of its light to one side, so if the spectrum is dim, turn the cartridge around.
- **A narrower slit** (25 µm) halves the line thickness and doubles the spectral sharpness, for half the light. It is the same disc, so nothing printed changes.
- **A galvo instead of the stepper** for fast scanning. Only one axis is needed. It needs its own supply and a DAC, and the mirror size has to be checked against the 6 mm beam.
- **A wider view** needs a shorter objective that still sends its light out near the axis, or a field lens at the slit.
