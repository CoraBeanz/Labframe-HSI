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
| A bought 50 µm slit (Thorlabs S50LK) | A slit of even width is the single biggest step up in quality: the spectral resolution and the brightness become the same all along the line. It also comes as a 1 inch disc, which is easy to seat. | Two pieces of snap-off knife blade, as in the previous build. A printed disc for two blade pieces is still included for a first look while the slit ships. |
| 12 mm lens as the objective | Its light leaves within 6° of the axis, so it all gets through the spectrograph without a field lens. See the throughput figures in [optics/README.md](../optics/README.md). | The 16 mm lens loses 18 to 27% at the ends of the line. |
| 16 mm lens as the camera lens, in the camera board's own holder | The holder already sets the lens squarely over the sensor. Nothing printed sits between lens and sensor. | A printed M12 holder for the sensor: one more thread to get right. |
| The camera lens is the aperture stop | No extra stop part is needed. The spectrograph accepts f/3.2 from the slit and the f/2 objective fills that. There is plenty of room along the slit. Across it there is about 5% to spare at the red end of the spectrum, where the accepted cone leans off the axis. So a small pupil mismatch costs little. | A printed stop washer on the objective, as in the previous build. |
| 500 lines/mm film grating | Owned. Puts 507 to 961 nm on the sensor at 0.36 nm per pixel. | A 300 lines/mm glass grating is an optional upgrade, see [glass_grating.md](glass_grating.md). |
| GG-495 long-pass filter | Owned. As designed, it keeps second-order light off the sensor over the whole range. How much is in hand is in the tolerance section below. | |
| Stepper-driven scan mirror, reused whole | Motor, clamp, mirror, magnet, hall sensor, the controller's parts and its firmware all exist. The firmware talks plain text over USB, so a PC can drive it. | The galvo kit: it needs a ±15 V supply and an analog drive signal, and its mirrors are small. It can come later if speed matters. |
| Arducam B0332 (OV9281) as the sensor | Mono, global shutter, shows up on a PC as an ordinary USB camera. | The previous camera needed the Jetson. |

## Numbers

From [`optics/results/summary_500.json`](../optics/results/summary_500.json) and [`summary_300.json`](../optics/results/summary_300.json).

| | 500 lines/mm film (default) | 300 lines/mm glass (option) |
|---|---|---|
| Camera arm angle | 21.72° | 13.00° |
| Wavelengths on the sensor | 507 to 961 nm | 348 to 1141 nm |
| Usable without order overlap, with a filter whose edge is at exactly 495 nm | 507 to 961 nm | 495 to 970 nm |
| Red limit to keep to with any filter | 958 nm | 958 nm |
| nm per pixel | 0.357 | 0.625 |
| Spectral resolution (slit image) | 4.0 nm, 11 pixels | 6.7 nm, 11 pixels |
| Smile at the ends of the slit | 4.1 to 8.6 pixels | 2.3 to 4.7 pixels |
| Keystone at the ends of the slit | 3.1 pixels | 1.2 pixels |
| Zero order lands | 6.2 mm from the sensor centre | 3.6 mm from the sensor centre |
| Field along the slit | 18.2° | 18.2° |
| Line thickness | 4.2 mrad (0.24°) | 4.2 mrad |
| f-number accepted at the slit | 3.2 | 3.2 |

Smile is how far a spectral line has curved sideways by the end of the slit. Keystone is how much longer the picture of the slit is at the two ends of the spectrum than in its middle, at one end of the line. Both are given for the very ends of the usable range: 507 to 961 nm, and 495 to 970 nm for 300 lines/mm.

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
10. **Screws that get undone go into brass inserts**, not into plastic. One goes into a nut: the screw of the hall arm, whose nut sits in a pocket under the motor plate.
11. **The checks are automatic.** `cad/build.py` fails if any two parts overlap, if the mirror cannot make a full turn, if the hall arm cannot be slid onto the motor plate, if the scan head or the core block with its two lenses cannot be lowered into place, or if an STL is not one closed surface. It writes no part file unless every check passes. `optics/scan_geometry.py` fails if the beam is clipped at any scan angle.
12. **The core block goes in whole.** Both lenses, the slit and its clamp are put into the block on the bench, where they are easy to reach, and the block is then lowered onto its pad. The head of the objective comes down a slot in the partition, and a key on the lid closes the slot above it. With the lid and the scan head off, the block comes out again the same way, and its lenses keep their focus.
13. **Nothing is sent out to be made.** The hall sensor is a bare part with three hand-soldered wires, glued into a pocket in a printed arm, and the controller is built on a breadboard.
14. **Nothing is glued or soldered inside the base.** The hall sensor is glued to its arm and tried on the bench, the arm is screwed to the motor plate, and the scan head goes into the base as one piece. An earlier version had the sensor glued onto a post at the bottom of the scan chamber, where no hand can work.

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
| Collimator sideways, 0.1 mm | Spectrum shifts 8 nm | Wavelength calibration |
| Grating turned in its plane, 1° | Spectrum band tilts 21 pixels end to end, and moves 34 pixels along the slit | Camera clocking. The move along the slit does no harm: the picture of the slit is longer than the sensor is tall |
| Slit turned in its plane, 1° | Spectral lines lean 15 pixels top to bottom | Slit clocking |
| Objective focus | ±80 µm before the line blurs | A sixth of a turn of the lens |
| Camera lens and collimator focus | ±20 µm at the sensor, ±50 µm at the collimator | A tenth of a turn of the collimator |
| 25 mm lens back focus different from 9 mm | Works from about 8 to 11 mm. At 7 mm the lens reaches the end of the thread and its shoulder meets the block, and at 12 mm its front meets the grating wall. A thread on the lens shorter than 9.0 mm takes as much off the inward travel | Collimator focus travel: 2 mm inward, 3 mm outward |
| Slit foil depth in its disc | Any depth from 0 to 1.25 mm works, which is every depth it can have if the face nearer the foil points at the objective | Objective and collimator focus |
| Scan mirror height on the shaft, 1 mm | Nothing: 4 mm of spare mirror above and below the beam | |

The first three rows add up if they happen to push the same way. That matters at one place only. The yellow filter's edge is a slope, not a wall: a filter whose edge sits at exactly 495 nm passes about half the light there, 20% at 490 nm, about 5% at 485 nm and 0.4% at 481 nm. Second-order light of 485 nm lands where 970 nm lands, and by design that is 9 nm (0.08 mm) beyond the red edge of the sensor. Either of the first two rows alone can use that up, and the third nearly (8 nm). So can a camera lens whose focal length is 4% short, or a film that is 1% coarser than 500 lines/mm. If the built spectrum comes out shifted toward the red, the last columns see 970 nm and beyond, with some second-order blue-green light on top: about 1.5% of the signal at 970 nm, about 9% at 980 nm, more beyond. Those columns are lost, about 3 for every nm of shift beyond the first 9, and nothing is gained at the blue end in exchange.

The filter itself moves the limit as well. The edge of an individual filter may sit 6 nm either side of 495 nm, and the limit moves by twice that: it lies anywhere from 958 to 982 nm. With a filter at the low end, even a build that comes out exactly as drawn has about 2% second-order light in its last 10 columns. So the rule is: wavelength calibration shows where 958 nm falls, and the columns beyond it are not used. [`optics/margins.py`](../optics/margins.py) works these figures out. The strengths are rough, good to a factor of a few.

The back focus and the foil depth share the collimator's travel. The collimator has to move by (back focus − 9 mm) + (foil depth − 0.6 mm), and that sum has to stay between −1.7 and +2.7 mm to leave a little room for finding focus. The objective follows the foil depth alone. At the deepest foil it still has 0.95 mm of travel in hand, more than the 0.6 mm that the tolerances on its own drawing can add up to.

## Light level

[`optics/light_budget.py`](../optics/light_budget.py) estimates the signal. With its default assumptions (bare 50 W halogen bulb 0.5 m from a matte surface of 50% reflectance, 30 ms exposure, film grating at 20% efficiency, 10% of the light surviving the whole path):

| Wavelength | Electrons per pixel | Per resolved element (11 × 10 pixels) | Best possible signal to noise per element |
|---|---|---|---|
| 520 nm | 11 | 1300 | 36 |
| 600 nm | 24 | 2800 | 53 |
| 700 nm | 32 | 3700 | 61 |
| 800 nm | 25 | 2900 | 54 |
| 900 nm | 12 | 1400 | 38 |
| 950 nm | 8 | 940 | 31 |

This is an estimate, good to a factor of two or three. The sensor's sensitivity curve and the film's efficiency are guesses. The last column is the square root of the electron count, the limit set by the light itself. The camera's read noise and its 8-bit output are not in it, so the real figure is lower, most of all where the signal is small. What it says for practice:

- A work light with a reflector, pointed at the scene, gives about four times more than a bare bulb.
- The camera sends 8-bit video, so single pixels at these levels are only a few counts. Use the camera's gain, longer exposures (100 to 200 ms per line is fine for a still scene), and add pixels together. Adding the 11 × 10 pixels of one resolved element costs no detail.
- A full 179-line scan at 100 ms per line takes about 40 seconds, because the camera runs freely and the frame that was being exposed while the mirror stepped has to be thrown away ([first_light.md](first_light.md), item E6).
- A blazed glass grating gives three to six times more signal in each pixel than the film, by the same estimate: [glass_grating.md](glass_grating.md).

## Stray light

- The zero order (light the grating does not bend) enters the camera lens 21.7° off axis and lands 6.2 mm from the sensor centre, on the inside of the camera's lens holder. It misses the sensor, but some of it will scatter. If the dark parts of the spectrum look grey, that is the first suspect. A strip of black flocking or matte black paint inside the holder helps, and so does black tape over the back of the camera board.
- Print everything in black, matte if you have it.
- The filter and the grating sit in slots in one wall that closes off the camera compartment, and the lid has a curtain that overlaps the top of that wall.
- A field mask in front of the slit and a narrow bore behind it keep the objective's unused light out.
- The slot in the partition, which lets the core block go in with its objective, is closed by the block's own front face and by a key on the lid. A straight channel 0.4 mm wide and 0.6 mm high stays open beside each edge of the key. A ray trace by an independent reader puts the light that reaches the grating wall this way at less than a millionth of what the slit passes, and at one part in 70 000 with the lid at the worst end of its play ([design_report.md](design_report.md#105-the-ninth-revision), section 10.5).

## What is reused from the previous build

| Part | Used here as |
|---|---|
| Commonlands CIL122, 12 mm f/2 | Objective |
| Arducam LN016, 25 mm f/2 | Collimator |
| Commonlands CIL161, 16 mm f/2 | Camera lens |
| Edmund 54-652 GG-495 filter, 12.5 mm | Order-sorting filter |
| 500 lines/mm grating film | Grating |
| NEMA 8 stepper, printed mirror clamp, 20 × 20 × 3 mm mirror, 5 mm magnet | Scan mirror, unchanged |
| A3144 hall sensor, a bare one from the pack | Mirror homing, with three wires soldered to its legs and no board |
| ESP32 board, TMC2209 driver module, 12 V supply, and the firmware | Scan controller: the same circuit on a breadboard, firmware unchanged |
| M3 and M2 heat-set inserts and screws | Fasteners |

Not used: the galvo kit, the two uxcell M12 holders, the Jetson and its camera.

## What is still uncertain

1. **Printed M12 × 0.5 threads.** They work on a well-tuned printer at 0.1 mm layers, and the fit coupon finds the right clearance. If your printer cannot make them, an M12 × 0.5 tap run through a slightly tight thread fixes it.
2. **Estimated dimensions.** Six numbers in `parameters.py` are marked `[estimate]`: the depth of the slit foil in its disc, the height of the sensor above its board, the thickness of the camera board, where the pupils sit inside the objective and the camera lens, and the image height at which the objective's ray angle is quoted. The focus adjustments cover the foil depth, the sensor height and the board thickness. The pupil positions change how evenly the line is lit: from 1% to 14% lost at its ends in the cases tried, see the table at the end of [optics/README.md](../optics/README.md). The largest of these is where the aperture of the collimator sits, which is not in `parameters.py` at all: the model puts it 5 mm behind the front of the lens. The objective's pupil position also sets how much spare height the scan window has: 1.9 mm with the estimated 7 mm, and still 1.1 mm if it were 12 mm. The one number that could matter before printing is the back focus of the 25 mm lens, see [measure_first.md](measure_first.md).
3. **Lens blur is not modelled.** The lenses have no published prescriptions, so the model treats each as a perfect lens with the right focal length and pupil. The slit image is 11 pixels wide, so a pixel or two of blur changes little. How well the lenses hold focus from 507 to 961 nm at once is unknown: if the two ends of the spectrum cannot both be sharp, focus the collimator for the middle.
4. **Stray light from the zero order**, as above.
5. **The film grating's efficiency and flatness.** Film is not flat like glass, which can soften the spectrum slightly.

## Options for later

- **300 lines/mm glass grating** (Thorlabs GT25-03). Three to six times more signal per pixel, at 6.7 nm resolution instead of 4 nm. It needs `base_300.stl`, `lid_300.stl` and `grating_cartridge_glass25.stl`. A blazed grating sends most of its light to one side, so it has a right way round. [glass_grating.md](glass_grating.md) has the whole change.
- **A narrower slit** (25 µm) halves the line thickness and doubles the spectral sharpness, for half the light. It is the same disc, so nothing printed changes.
- **A galvo instead of the stepper** for fast scanning. Only one axis is needed. It needs its own supply and a DAC, and the mirror size has to be checked against the 6 mm beam.
- **A wider view** needs a shorter objective that still sends its light out near the axis, or a field lens at the slit.
