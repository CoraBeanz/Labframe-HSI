# Labframe-HSI design report

*Written on 2 December 2026, and revised the same day after an independent review (section 10.3). This report describes the design as it stands in this repository on that date: what was asked for, what was decided and why, how it was checked, and what is still open. Everything in it is designed and checked in software. Nothing has been printed or assembled yet.*

## 1. Summary

Labframe-HSI is a small hyperspectral camera for the bench. It looks at one thin vertical line of the scene at a time and spreads the light from every point of that line into a spectrum from 507 to 961 nm. A mirror on a small stepper motor sweeps the line sideways, so a full scan is a picture 40° wide and 18° tall with a spectrum at every point. At 1 m that is about 730 mm by 320 mm: an SO-101 arm and the things around it.

It is built from eight printed parts and the lenses, filter, grating film, mirror, motor and controller of the previous build, with a USB camera that was already on hand as the sensor. It runs from a Windows PC over two USB cables. One part has to be bought: a 50 µm slit, $130.24.

![The instrument cut open at the height of the optical axis, seen from above](../cad/renders/section_top.png)

*The instrument cut open at the height of the optical axis, seen from above. Light enters through the scan window (top left), turns at the scan mirror, passes the objective, the slit, the collimator, the yellow filter and the grating, and is focused by the camera lens onto the sensor (right). Green is 517 nm, red is 740 nm, dark red is 951 nm.*

| | |
|---|---|
| Type | push-broom imaging spectrograph with a scan mirror |
| Wavelengths | 507 to 961 nm on the sensor, 0.36 nm per pixel |
| Spectral resolution | about 4 nm, set by the 50 µm slit |
| One line of sight | 18.2° tall and 0.24° thick: 320 mm by 4.2 mm at 1 m |
| Full picture | 40° wide, 179 lines: about 730 mm by 320 mm at 1 m |
| Sensor | Arducam B0332 USB camera (OV9281, mono, global shutter, 1280 × 800) |
| Computer | a Windows PC, one USB cable to the camera and one to the mirror controller |
| Printed parts | eight, plus a small test coupon. About 174 cm³ if printed solid, so 220 g of filament at most |
| Size | 137 × 65 × 73 mm with the motor and camera on |
| Adjustments | five, each made once on the screen and then locked |
| To buy | one slit, Thorlabs S50LK, $130.24 |

### Where it stands

| Step | State |
|---|---|
| Optical design, modelled in Optiland, for the 500 lines/mm film and for an optional 300 lines/mm glass grating | done |
| Printable parts, scripted in FreeCAD, with automatic clearance and mesh checks | done |
| Order list, print list, assembly, alignment and first-light instructions | done |
| Independent review of the geometry, the printability and the optics, with its findings fixed | done (section 10.3) |
| Printing and assembly | not started |
| First light, calibration and scanning code | not started, and yours to write |

### What changed in this revision

The first version of this report was followed by an independent review. It found 33 things. None was rated a blocker, six were rated major, and all 33 are dealt with (section 10.3 and Appendix D). For someone who read the first version, these are the changes that matter:

- **Every printed part changed a little, except the camera plate and the stand-in slit disc.** Print only from the files as they are now.
- **One assembly step was wrong.** The hall sensor and its board do not come out of the old housing as one piece. The old wall has to be cut away, or the sensor unsoldered (section 7).
- **Two stated ranges got narrower.** The 25 mm lens's back focus has to be about 8 to 11 mm, not 7 to 12, and the depth of the slit's foil in its disc 0 to 1.25 mm, not up to 1.7. A caliper reading of the back focus between 8.5 and 10.5 mm means print as it is.
- **The picture is sharp from 0.65 m to 2.2 m** when the objective is focused at 1 m, not "from 0.5 m to the far wall".
- **The headline optical numbers hold.** 507 to 961 nm, 0.36 nm per pixel. The resolution is now exactly 4.0 nm and the smile 4.2 to 8.4 pixels, after a small error in the model was fixed.

### What to do next

1. **Measure the back focus of the 25 mm lens** with calipers, ten minutes ([measure_first.md](measure_first.md)). It is the one dimension that could force a reprint.
2. **Order the slit** ([bom.md](bom.md)). A printed stand-in made with two blade pieces lets you assemble and try everything while it ships.
3. **Print the fit coupon** and pick the lens thread that fits your printer ([PRINT_LIST.md](../cad/PRINT_LIST.md)).
4. **Print the rest, assemble, and go for first light** ([assembly.md](assembly.md), [first_light.md](first_light.md)).

### What to watch

Three things are more likely than the rest to need attention. All three have a fallback, described in section 12.

- **The printed lens threads.** M12 × 0.5 is a fine thread for a printer. The coupon and three versions of the core block are there for that reason.
- **The light level.** A spectrograph is dim by nature and this camera sends 8-bit video. Expect exposures of 30 to 200 ms per line with a halogen lamp close to the scene.
- **Anything only a real print can show.** The checks in section 10 are all on the computer.

## 2. What was asked for, and how the design answers it

| Asked for | How the design answers it |
|---|---|
| A very simple, reliable hyperspectral camera to get working in the most basic way | One fixed spectrograph with no moving part except the scan mirror. Three lenses and the slit in one printed block. No field lens and no separate aperture stop. Five adjustments in total |
| 3D-printable, easy to assemble, parts that fit together well, with well-defined mating surfaces | Eleven rules for the printed parts (section 6.1). Every part seats on named faces. The parts that must line up share one bore. Screws go into brass inserts. Nothing needs supports. A fit coupon comes first |
| It sits in the lab frame and views the robot and its surroundings. It does not ride on the arm | A bench instrument with slotted ears for a 25 mm or 1 inch hole grid and a pocket for a tripod nut. The scan mirror gives a 40° by 18° picture, sized for a scene about 1 m away |
| Look at the previous build's parts and reuse what fits. Buy cheap new parts if there is a good case | Every optical and electronic part is reused. One part is bought, the slit, and section 8 makes the case for it |
| Use Optiland and FreeCAD, or whatever is installed | The optics are an Optiland model and the parts are FreeCAD scripts. Both read one file of dimensions, `parameters.py` |
| Go step by step, understand it, and write the basic code yourself | There is no acquisition software in the repository. [how_it_works.md](how_it_works.md) explains each part with the few formulas behind it, and [first_light.md](first_light.md) lists the pieces of code to write, in order |
| Run it from the Windows PC over USB, without the Jetson | The sensor is a plain USB camera. The mirror controller is the ESP32 board of the previous build, which already talks plain text over USB |
| A very organized repository with good, up-to-date READMEs | One README per folder, one document per step, and a print list that the build script writes itself so it cannot go out of date |
| The long-term aim (finding objects and their materials in real time) is context only | Nothing is designed around it and nothing works toward it |

## 3. Where it started: the previous build

The [previous build](https://github.com/CoraBeanz/linescan-hyperspectral-splatting) was a spectrograph head carried by the SO-101 arm, with a Raspberry Pi camera sensor read by a Jetson Nano, and a large amount of software on top: calibration, ROS 2 nodes and a renderer. Its parts list, CAD notes, optical model and firmware were read first, to find out what is on hand and what can be kept.

Kept unchanged: the three M12 lenses, the long-pass filter, the grating film, the scan mirror with its motor, clamp, magnet and hall sensor, the controller board with its firmware, and the inserts and screws.

Changed, and why:

| Previous build | This design | Why |
|---|---|---|
| The objective, the slit and the grating each sat on their own plate, and each plate slid into its own slots in the housing | Objective, slit and collimator sit in one printed block, on one bore | Every sliding fit has play, and the parts that most need to line up were on different plates. This is the likely source of the "shaky tolerances" |
| Slit made of two razor blades set with a feeler gauge | A made 50 µm slit in a 1 inch disc | Even width along its whole length, and a disc is easy to seat |
| A field lens right behind the slit | No field lens | With the 12 mm lens as the objective the light already leaves near the axis (section 5.2) |
| A washer with a 4 mm hole in front of the objective as the aperture stop | The camera lens's own opening is the stop | One part less, and a small pupil mismatch costs little |
| Raspberry Pi camera sensor on a ribbon cable to a Jetson Nano | Mono, global-shutter USB camera on the PC | Your preference, and a mono sensor suits a spectrograph better than a colour one |
| The head rides on the arm's wrist | The instrument sits on the bench | Asked for. It also removes the weight limit, so walls can be thick and stiff |
| The scan mirror sits in the head's lid | The same mirror, clamp and motor sit in a chamber of the new base | Reused whole, so the firmware and its homing work as they are |

Not used: the galvo kit, the two bought M12 holders, the field lens, the Jetson and its camera.

## 4. Your answers along the way, and what each one changed

Several questions could only be answered by looking at the parts. Each answer changed the design.

| You said | What it changed |
|---|---|
| The grating sheets are 500 lines/mm | The camera arm is printed at 21.7° and the sensor sees 507 to 961 nm at 0.36 nm per pixel. The plan had assumed a glass grating would have to be bought. With this film and this sensor it does not, so that purchase became an optional upgrade |
| You have a galvo kit, and also the NEMA 8 motor with its mirror from the last build | The stepper mirror is used. The galvo set needs a ±15 V supply and an analog drive signal, and its mirrors are small. It can replace the stepper later if speed matters |
| You own an Arducam USB camera, and would rather use the Windows PC than the Jetson | The sensor became the OV9281 on that camera: mono, global shutter, no driver needed. The Jetson and its camera dropped out |
| The 16 mm lens came off the old camera and fits the new camera's holder | The 16 mm lens is the camera lens and stays in the camera board's own holder. No printed part sits between lens and sensor |
| The camera's lens holder is about 9 mm tall and 13 mm wide | The holder is short, so the 16 mm lens has only about 3 mm of thread in it at focus. A ring was added inside the base that cradles the front of that lens, so it cannot wobble |
| The 25 mm lens has about 9 mm of thread, and focuses about 9 mm behind its barrel | The first guess for that back focus was 5.5 mm. The collimator's seat moved back by 3.5 mm. Printed from the guess, the block would have been a reprint |

## 5. Optical design

### 5.1 The layout

![Top view of the light path from the optical model](../optics/results/layout_500.png)

*The light path from the optical model. Scene light comes from the left. Three colours are drawn from one point of the slit.*

A push-broom spectrograph was chosen because it is the simplest layout that gives a full spectrum for every point, and every optical part for it was already on hand. In the order the light meets them:

1. **Scan mirror**, at 45° in front of the first lens. Turning it swings the view by twice the angle.
2. **Objective**, the 12 mm lens. It forms an image of the scene on the slit.
3. **Slit**, 50 µm wide. It lets through one line of that image. Its width sets the thickness of the line of sight (0.24°) and the spectral resolution (4 nm).
4. **Collimator**, the 25 mm lens, one focal length behind the slit. Light from each point of the slit leaves it as a parallel beam.
5. **Long-pass filter**, 495 nm. It keeps the grating's second-order spectrum off the sensor.
6. **Grating**, 500 lines/mm film. It bends each colour by a different angle: 14.7° at 507 nm, 21.7° at 740 nm, 28.7° at 961 nm.
7. **Camera lens**, the 16 mm lens, looking back along the 21.7° direction. It brings each colour to its own column on the sensor.
8. **Sensor**, 1280 × 800 pixels of 3 µm. Columns are wavelength, rows are position along the line.

[how_it_works.md](how_it_works.md) goes through the same list with the formulas.

### 5.2 Which lens goes where

Three M12 lenses were on hand: 12 mm, 16 mm and 25 mm, all f/2. The roles follow from two facts.

**The 12 mm lens is the objective because of the angle its light leaves at.** Light from the ends of the line has to get through the collimator, the filter, the grating and the camera lens. That only works if it leaves the objective heading nearly along the axis. The 12 mm lens (Commonlands CIL122) sends its light out within 6° of the axis. The 16 mm lens sends it out at up to 17°. The model traces both cases:

![Relative light along the slit for the two candidate objectives](../optics/results/throughput_500.png)

*Light reaching the sensor along the slit, from its centre (left) to its end (right). Solid lines: the 12 mm lens as the objective. Dashed lines: the 16 mm lens.*

With the 12 mm lens the light is even along the line to within about 5%. With the 16 mm lens the ends of the line lose 18 to 27%. Spectrographs usually fix this with an extra "field lens" at the slit, and the previous build had one. Choosing the 12 mm lens as the objective makes that part unnecessary.

**The 16 mm lens is the camera lens because it fits the camera's own holder.** The holder already sets the lens squarely over the sensor, so nothing printed has to do that job. Its opening, 7.8 mm across, is also the narrowest point of the whole path, so it acts as the aperture stop and no separate stop part is needed. Seen from the slit it accepts an f/3.2 cone, and the f/2 objective fills that. There is plenty of room along the slit. Across it there is about 5% to spare at the red end of the spectrum, where the accepted cone leans off the axis.

That leaves the 25 mm lens as the collimator. The ratio of the last two focal lengths, 15.6 / 25 = 0.62, is how much smaller the slit's image on the sensor is than the slit.

### 5.3 The model

[`optics/model.py`](../optics/model.py) builds the instrument in Optiland and traces rays through it. The three lenses have no published prescriptions, so each one is modelled as a perfect thin lens with the right focal length and with its pupil in the right place. Every real opening is in the model as an aperture: the collimator's 12.5 mm aperture, the opening in the grating wall, the filter, the hole between filter and grating, the cartridge and the camera lens's pupil. Three more openings are left out because the beam clears them, which was worked out by hand: the field mask in front of the slit (by 0.7 mm along the slit and 1.1 mm across it), the bore behind the slit (by 1.3 mm) and the hole in the grating wall behind the cartridge (by 0.7 mm).

This is enough to answer what the design depends on: which wavelength lands where, how much spectral lines curve, how much light gets through from each point of the slit, and how big the beam is on every part. It does not predict lens blur. Section 12 comes back to that.

The model reads every dimension from [`parameters.py`](../parameters.py), the same file the CAD reads. Its numbers are tagged with where they came from. There are 123 tags: 60 design choices, 39 from vendor drawings, listings and datasheets, 12 taken from the previous build's CAD and firmware, 6 measured, and 6 estimates. The estimates are the ones to watch, and section 10.4 names them.

### 5.4 Results

All from [`optics/results/summary_500.json`](../optics/results/summary_500.json) and [`summary_300.json`](../optics/results/summary_300.json), which `model.py` writes.

| | 500 lines/mm film (default) | 300 lines/mm glass (option) |
|---|---|---|
| Camera arm angle | 21.72° | 13.00° |
| Wavelengths on the sensor | 507 to 961 nm | 348 to 1141 nm |
| Usable without order overlap | 507 to 961 nm | 495 to 990 nm |
| nm per pixel | 0.357 | 0.625 |
| Spread on the sensor | 8.4 µm per nm | 4.8 µm per nm |
| Slit image on the sensor | 33 to 36 µm, 11 to 12 pixels | 32 to 33 µm, 11 pixels |
| Spectral resolution | 4.0 nm | 6.7 nm |
| Smile at the ends of the slit | 4.2 to 8.4 pixels | 2.4 to 4.8 pixels |
| Keystone at the ends of the slit | 2.8 pixels | 1.1 pixels |
| Field along the slit | 18.2° (320 mm at 1 m) | the same |
| Line thickness | 4.2 mrad, 0.24° (4.2 mm at 1 m) | the same |
| Slit length in use | 3.85 mm of the 10 mm | the same |
| Cone accepted at the slit | f/3.2 | the same |
| Zero order lands | 6.2 mm from the sensor centre | 3.6 mm from the sensor centre |

For the 300 lines/mm grating the slit image, the smile and the keystone are given for its usable range, 495 to 990 nm.

![Wavelength against pixel column, and the curve of a spectral line](../optics/results/spectrum_map_500.png)

*Left: wavelength against pixel column. It is close to a straight line, and a cubic fit to it is good to 0.02 nm. Right: smile, the curve of a spectral line from the bottom row to the top row.*

Two small distortions are built into any simple spectrograph. **Smile**: a spectral line is slightly curved, so its ends sit 4 to 8 pixels (1.5 to 3 nm) away from its middle. **Keystone**: the picture of the slit is very slightly longer at both ends of the spectrum than in the middle of it, by about 3 pixels at each end of the line. Both are fixed properties of the layout. They are measured once with a lamp and corrected in software.

The pixels sample the spectrum 11 times finer than the slit resolves it. That is deliberate: neighbouring pixels can be added together to cut noise without losing detail. What the instrument really resolves is about 110 bands of 4 nm, about 80 points along the line, and 179 lines across the scan.

### 5.5 Light along the line, and how sure that is

The beam was sized to just fill the largest parts on hand, the 12.5 mm filter and collimator. At the corners of the picture (the ends of the line at the ends of the spectrum) the full beam is up to 0.7 mm larger in radius than the collimator's aperture and about 0.5 mm larger than the holes in the grating wall. The light outside those openings is lost: about 5% at the far-red corners, and under 2% everywhere else. In the middle of the line and in the middle of the spectrum nothing is clipped.

That result depends on where the pupils and apertures sit inside the three lenses, which are estimates. The model was re-run with other values to see how much it matters:

| If the estimate is wrong like this | Light lost at the ends of the line |
|---|---|
| As designed | under 1% at 517 nm, 5% at 951 nm |
| The objective's light leaves at up to 9° instead of the listed 6° | no change |
| The objective's light leaves at 12° | 1% at 517 nm, 6% at 951 nm |
| The camera lens's pupil sits 8 mm behind its front instead of 5 mm | 6% at 517 nm, 8% at 951 nm |
| The camera lens's pupil sits 3.5 mm behind its front | none at 517 nm, 3% at 951 nm |
| The collimator's aperture sits 10 mm behind its front instead of 5 mm | 4% at 517 nm, 2% at 740 nm, 9% at 951 nm |
| The collimator's aperture sits at its front | none at 517 nm, 3% at 951 nm |

So the objective has room to spare. The camera lens's pupil and the collimator's aperture can each cost a few percent in the corners of the picture if they sit deeper in their lenses than estimated. It is a smooth fall-off in every case, and dividing by a white reference removes it. [`optics/pupil_sensitivity.py`](../optics/pupil_sensitivity.py) writes this table.

### 5.6 The orders that are not wanted

A grating makes more than one spectrum.

- **Second order.** Second-order light of wavelength λ lands where first-order light of 2λ lands. The filter blocks everything below 495 nm, so the first second-order light lands where 990 nm would be, and that is past the end of the sensor at 961 nm. As designed, the whole range is clean. The margin is 29 nm, which is 0.26 mm on the sensor. A build whose spectrum has come out shifted by more than that toward the red (section 5.9) sees 990 nm and beyond in its last columns, with some second-order green light on top. The rule that always holds: do not use columns that the wavelength calibration places beyond 990 nm.
- **Zero order.** Light the grating does not bend enters the camera lens 21.7° off its axis and lands 6.2 mm from the sensor's centre. The sensor reaches only 1.9 mm from its centre, so the zero order misses it and ends on the inside of the camera's lens holder. Some of it will scatter. If the dark parts of the spectrum look grey, this is the first suspect, and [design_notes.md](design_notes.md#stray-light) says what to do.

### 5.7 The scan mirror and its window

![Scan chamber from above with the beam at three scan angles](../optics/results/scan_geometry.png)

*The scan chamber from above, with the mirror and the beam at both ends and the middle of the scan.*

The mirror, its clamp and the motor are those of the previous build. The mirror's face is 7.1 mm from the motor shaft, so the beam walks 1.4 mm across the mirror as it turns. [`optics/scan_geometry.py`](../optics/scan_geometry.py) follows the full beam, for every point of the slit, over the whole ±20° scan. The beam stays at least 3.4 mm inside the mirror's edge and 1.4 mm inside the window. The script stops with an error if either margin goes negative.

The line of sight is vertical and stays vertical and straight at every scan angle, because the mirror turns about a vertical shaft.

| | |
|---|---|
| One microstep of the motor (32 microsteps per step) | the view swings 0.1125° |
| One line of the picture | 2 microsteps, 0.225°, just under the 0.24° thickness of the line |
| Full scan, ±20° of view | 179 lines: every second position from −178 to +178 |
| From the hall sensor to the middle of the scan | 711 microsteps, which is the firmware's default |

### 5.8 Light level

[`optics/light_budget.py`](../optics/light_budget.py) estimates the signal from named assumptions: a bare 50 W halogen bulb 0.5 m from a matte surface of 50% reflectance, a 30 ms exposure, the film grating at 20% efficiency, and 10% of the light surviving the whole path.

| Wavelength | Electrons per pixel | Per resolved element (11 × 10 pixels) | Signal to noise per element |
|---|---|---|---|
| 520 nm | 11 | 1300 | 36 |
| 600 nm | 24 | 2800 | 53 |
| 700 nm | 32 | 3700 | 61 |
| 800 nm | 25 | 2900 | 54 |
| 900 nm | 12 | 1400 | 38 |
| 950 nm | 8 | 940 | 31 |

This is good to a factor of two or three, no better. The sensor's sensitivity curve and the film's efficiency are guesses. What it means in practice: use a halogen lamp close to the scene, with a reflector if possible (about four times more light than a bare bulb), expect 30 to 200 ms per line, use the camera's gain, and add pixels together. At 100 ms per line a full scan takes about 20 seconds. Halogen is the right lamp because its spectrum is smooth and reaches into the infrared. White LEDs stop at about 700 nm.

### 5.9 How far things can be off

| If this is off by | The effect is | Taken up by |
|---|---|---|
| Camera arm angle, 0.5° | Spectrum shifts 16 nm | Wavelength calibration |
| Sensor off the camera lens axis, 0.2 mm | Spectrum shifts 24 nm | Wavelength calibration |
| Collimator sideways, 0.1 mm | Spectrum shifts 8 nm | Wavelength calibration |
| Grating turned in its plane, 1° | Spectrum band tilts 21 pixels end to end, and moves 34 pixels along the slit | Camera clocking. The move along the slit does no harm: the picture of the slit is longer than the sensor is tall |
| Slit turned in its plane, 1° | Spectral lines lean 15 pixels top to bottom | Slit clocking |
| Objective focus | ±80 µm before the line blurs | A sixth of a turn of the lens |
| Camera lens and collimator focus | ±20 µm at the sensor, ±50 µm at the collimator | A tenth of a turn of the collimator |
| 25 mm lens back focus different from 9 mm | Works from about 8 to 11 mm. The lens runs out of thread travel at 7 and at 12 mm | Collimator focus travel: 2 mm inward, 3 mm outward |
| Slit foil depth in its disc | Any depth from 0 to 1.25 mm works, which is every depth it can have if the face nearer the foil points at the objective | Objective and collimator focus |
| Scan mirror height on the shaft, 1 mm | Nothing: 4 mm of spare mirror above and below the beam | |

The pattern is that position errors of printed parts only shift the spectrum, and the wavelength calibration absorbs a shift. Nothing printed has to be accurate to better than a few tenths of a millimetre. The two things that do need care, focus and rotation, are adjustments made on the screen.

The first three rows add up if they happen to push the same way, and that matters at one place only: the 29 nm between the red edge of the sensor and the first second-order light (section 5.6).

The back focus and the foil depth share the collimator's travel. The collimator has to move by (back focus − 9 mm) + (foil depth − 0.6 mm), and that sum has to stay between −1.7 and +2.7 mm to leave a little room for finding focus. The objective follows the foil depth alone. At the deepest foil it still has 0.95 mm of travel in hand, more than the 0.6 mm that the tolerances on its own drawing can add up to.

What matters more than accuracy is that nothing moves afterwards. A collimator that shifts 0.1 mm in a loose thread moves the spectrum by 8 nm. That is why each lens gets a turn of PTFE tape, and why the wavelength calibration should be repeated whenever a lens has been turned or the instrument has been taken apart.

## 6. Mechanical design

![Exploded view with every part named](../cad/renders/exploded.png)

*Every part, pulled apart. Blue, orange, green and grey parts are printed. Black and dark parts are reused or bought.*

### 6.1 The rules the printed parts follow

These are the answer to "shaky tolerances".

1. **The parts that must line up share one bore.** The objective, the slit and the collimator all sit in the core block. The printer draws that bore as a stack of circles, so the three are concentric however the rest of the instrument comes out.
2. **Every part seats on named faces.** The core block sits on a pad (bottom), against the front wall (side) and against the partition (front): three, two and one points of contact, so it has exactly one position. Screws only hold it there.
3. **The slit seats on a printed top surface.** The face the slit disc presses against is the top of a solid layer in the print, the flattest and cleanest surface a printer makes. Two 45° ramps and the 45° nose of the clamp push the disc onto that face and centre it at the same time.
4. **Edges are chamfered where a face is a datum.** The first layers of a print bulge outward a little. A 0.8 mm chamfer on every edge of the core block keeps that bulge off the faces it seats on.
5. **Printed-to-printed joints are only in parallel light.** Between the collimator and the camera lens a small sideways error moves nothing and blurs nothing, and a small tilt only shifts the spectrum (section 5.9). The block-to-base joint and the camera mount are both there.
6. **The grating angle is printed in.** The camera arm leaves at 21.7°, set by the shape of the base.
7. **The camera plate floats, the lens rest locates.** The camera lens slides into a ring inside the base. The plate that carries the camera board has slots, so it settles wherever the lens puts it and is then clamped.
8. **Nothing needs supports**, and each part prints in the orientation that makes its important surfaces accurate. Both lens threads print standing upright.
9. **A fit coupon comes first.** Printers differ in how tight they make a fine thread. The coupon has three thread clearances to try, and the core block is provided in all three.
10. **Screws that get undone go into brass inserts**, not into plastic.
11. **The checks are automatic.** The build fails if any two parts overlap, if the mirror cannot make a full turn, or if an STL is not one closed surface.

### 6.2 The parts

| Part | What it does | Seats on |
|---|---|---|
| **Base** | One print that carries everything: scan chamber, partition, pad for the core block, grating wall, camera wall, lens rest, hall sensor shelf, mounting ears | The table (two slotted ears) or a tripod (a pocket for a 1/4"-20 nut) |
| **Core block** | Holds the objective, the slit and the collimator on one bore. Printed at 0.1 mm layers, like the fit coupon | The pad, the front wall and the partition |
| **Slit clamp** | A toe clamp with a 45° nose. One screw pushes the slit disc down onto two ramps and forward onto its seat | The top of the core block |
| **Camera plate** | Carries the USB camera board. Turns ±4.5° and floats ±0.5 mm before it is clamped | The outside of the camera wall |
| **Grating cartridge** | A tile that holds the grating film (or a glass grating) and drops into a slot | The slot in the grating wall |
| **Motor plate** | Carries the motor with the mirror on its shaft, and closes the top of the scan chamber | Three posts in the scan chamber |
| **Lid** | Closes the spectrograph, holds the filter and the cartridge down, and blocks light over the grating wall | The rim of the base |
| **Port plug** | Closes the straight-ahead port once the mirror is in | The port |
| **Fit coupon** | Three lens threads at different clearances, to find the one your printer needs | Printed first, not part of the instrument |

Optional prints: the core block with a tighter and a looser thread, a disc that makes a stand-in slit from two blade pieces, two cartridges for glass gratings, and a base and lid for a 300 lines/mm grating.

![The instrument with the lid off, seen from the back](../cad/renders/assembly_open.png)

*The assembled instrument with the lid off, seen from the back. Left to right: the motor on its plate over the scan chamber, the core block with the slit clamp on top, the collimator, the grating cartridge in its slot, and the camera board on its plate.*

### 6.3 The core block

![The core block cut along the optical axis](../cad/renders/core_block_section.png)

*The core block cut along the optical axis. The objective is on the left, the slit disc in the middle with its clamp above, the collimator on the right.*

The block is 32.1 mm long, 34 mm wide and 32 mm tall. From front to rear it has the objective thread, a thin wall with a small rectangular window (the field mask, 3.0 by 5.6 mm, which keeps the unused part of the objective's image out of the spectrograph), the slot for the slit disc, a plain 9 mm bore, and the collimator thread.

**The slit seat.** The disc drops into its slot from the top. The slot's wall on the objective side is the seat. Two 45° ramps low on the opposite wall and the 45° nose of the clamp touch the disc's rear edge at three points, and push it forward onto the seat and toward the centre at once. The nose stands 0.6 mm clear of the slot's rear wall, whose top edge is the underside of a bridge. Before the clamp is tightened the disc can still be turned by a fingertip, which is how the slit is set upright.

**The threads.** Both M12 × 0.5 threads are modelled as real helical threads and print standing upright, with the block's front face on the bed. A clearance is added to the thread diameter: 0.30 mm by default, 0.20 and 0.40 mm in the two alternative blocks. One turn of PTFE tape on each lens takes up the remaining play and holds the focus.

**How it prints without supports.** With the bore upright, the slot is a cavity whose roof has to bridge 27 mm, and that roof has the 9 mm bore through its middle. A hole in the middle of a bridge normally prints badly. The roof is therefore drawn in two steps: the first layers bridge straight across on both sides of the bore, the next layers bridge the short way between them, and only then does the round bore start. The thin wall with the field mask is made the same way. The seat, which matters, is the floor of the cavity and prints on solid plastic.

### 6.4 The base

The base is one print, 131 × 65 × 51 mm, with a 3 mm floor and 3 mm walls. The optical axis is 24 mm above the floor. Its compartments, from the mirror end:

- **Scan chamber.** The mirror turns here. A 24 by 22 mm window in the front wall is where the instrument looks out. A round port in the end wall lets the instrument look straight out, without the mirror, during alignment, and is plugged afterwards. Three posts carry the motor plate. A small shelf low in the chamber holds the hall sensor 1.0 mm under the magnet's path.
- **Partition.** A wall with a hole for the objective. The core block's front face seats against it.
- **Pad.** A raised platform that the core block sits on, with two inserts for its hold-down screws and a pocket for a tripod nut. The screws pass through 3.8 mm holes in the block, wide enough that the three seat faces place the block and the screws do not.
- **Grating wall.** A thick cross wall with two slots in its top. The filter drops into the narrow one and the grating cartridge into the wide one. The wall closes off the camera compartment, so the only way through is the hole on the axis.
- **Camera wall.** The end wall, printed at 21.7° to the axis. A ring inside the base, the lens rest, holds the front of the camera lens. The camera plate clamps to the outside of the wall with two screws.
- **Posts and ears.** Three posts carry the motor plate and three more carry the lid. Every insert, in a post or in a wall, has at least 1.6 mm of plastic around it. Two ears at the foot of the back wall, 20 mm wide with 6.6 mm slots 50 mm apart, take M6 or 1/4 inch screws with washers up to 16 mm across.

### 6.5 The five adjustments

| Adjustment | How it is made | How it is held |
|---|---|---|
| Camera lens focus, at infinity | Turn the 16 mm lens in the camera's holder while looking at something far away, before the camera goes on | PTFE tape on the thread |
| Collimator focus | Turn the 25 mm lens in the core block until spectral lines are sharpest | PTFE tape on the thread |
| Camera clocking | Loosen two screws and turn the camera plate until the spectrum runs along the pixel rows | The two screws |
| Slit clocking | Loosen the clamp and turn the disc until spectral lines stand upright | The clamp |
| Objective focus | Turn the 12 mm lens until the scene is sharp along the slit | PTFE tape on the thread |

Each is judged on the screen, with a fluorescent lamp or a printed target in front of the instrument. [first_light.md](first_light.md) gives the light, what to look for and what to turn for each one.

### 6.6 Fasteners

Eleven M3 and four M2 heat-set inserts, eleven M3 × 8 screws, two M3 washers and eight M2 × 5 screws. The full table with where each one goes is in [bom.md](bom.md#fasteners). The previous build used fewer M3 inserts and screws than this one, so stock is worth a look.

### 6.7 Two grating versions

The camera wall's angle depends on the grating. `base.stl` and `lid.stl` are for the 500 lines/mm film. `base_300.stl` and `lid_300.stl` are for a 300 lines/mm grating, at 13.0°. Every other part is the same for both, and both versions are built and checked.

## 7. Scan mirror and controller

The motor, mirror clamp, mirror, magnet, hall sensor, controller board (ESP32 with a TMC2209 driver, 12 V supply) and its firmware are those of the previous build, unchanged. The firmware talks plain text over the ESP32's USB serial port, so it works from the PC as it did from the Jetson.

The essentials, read from the firmware's source and its protocol description in the previous repository:

- 921600 baud. DTR and RTS must stay released when the port is opened, or the board resets.
- One command per line and one reply per command: `ENABLE`, `HOME`, `MOVE pos=<n>`, `STATUS`, `DISABLE`. Settings are changed with `CFG key=value` and stored with `SAVE`.
- Positions are in microsteps at 32 microsteps per step. One microstep swings the view by 0.1125°.
- `HOME` searches for the magnet with the hall sensor, calls the middle of the hall sensor's window −711, and parks at position 0. In this base, position 0 is the mirror at 45°, looking straight out of the scan window.
- The scan runs from −178 to +178, well inside the firmware's default limits of ±3200.

**One job before assembly.** In the old head the hall sensor sits in a pocket on the inside of the housing wall and its breakout board is screwed to the outside, with the three leads soldered through a slot that is closed all round. The two therefore do not come away together. Either cut the old wall away with side cutters, which keeps sensor and board in one piece, or unsolder the sensor and solder it back with a 1 mm gap between it and the board. [assembly.md, section 3](assembly.md#3-hall-sensor) describes both.

**One thing to check on the first run.** This base is laid out as a mirror image of the old head, because that is the way the old mirror clamp clears the walls through a full turn. The motor may therefore need to turn the other way to home. If, after the first `HOME`, the mirror does not sit at 45° facing the window and the objective, send `CFG dir_inv=1`, `SAVE`, and `HOME` again. The mirror has room to turn a full circle, so nothing is harmed by trying. [first_light.md](first_light.md) has the details.

## 8. What to order

One part.

| Part | Price | Why |
|---|---|---|
| [Thorlabs S50LK](https://www.thorlabs.com/thorproduct.cfm?partnumber=S50LK): slit, 50 µm wide, 10 mm long, in a 1 inch disc | $130.24, read from Thorlabs' site on 1 December 2026 | See below |

**The case for it.** The slit sets both the spectral resolution and the thickness of the line of sight, so it is the one part where quality shows up directly in the data. A made slit is the same width along its whole length, to ±3 µm. Two razor blades set by hand are not, and a slit that is wider at one end is brighter and blurrier at that end. The made slit also comes as a flat 1 inch disc, which is what makes the simple seat in the core block possible. The 10 mm length matters: the instrument uses 3.85 mm of it, and the shorter 3 mm slits would cut the view down.

**While it ships.** The printed `blade_slit_disc` takes two pieces of snap-off blade glued a 0.05 mm feeler gauge apart. It has the size of the real slit and puts the blade edges in the same plane, so everything can be assembled, focused and tried with it.

**Not ordered.** A grating: the 500 lines/mm film does the job. A 300 lines/mm glass grating (Thorlabs GT13-03, $97.23, or GTI25-03, $125.84) is a ready option for later if more light is wanted. It gives 6.7 nm resolution in place of 4 nm, and the base, lid and cartridges for it are already built.

**Worth having, all cheap:** PTFE thread tape, a few more M3 × 8 screws if stock is short, a 1/4"-20 nut for a tripod, and an M12 × 0.5 tap only if the printer cannot make a clean lens thread. The list is in [bom.md](bom.md).

## 9. What to print

[PRINT_LIST.md](../cad/PRINT_LIST.md) is the print table. The build script writes it, so it always matches the STL files. In short:

| Order | Part | Notes |
|---|---|---|
| 1 | Fit coupon | First. 0.1 mm layers. Try the 12 mm and 25 mm lenses in its three threads, each with its turn of PTFE tape on, and pick the core block to match |
| 2 | Core block | 0.1 mm layers, 4 walls, supports off, front face on the bed |
| 3 to 9 | Slit clamp, base, camera plate, grating cartridge, lid, motor plate, port plug | 0.2 mm layers, no supports. The base is the long print |

Black PETG or PLA, matte if available. Every STL is already turned the way it prints.

## 10. How the design was checked

### 10.1 Checks that run on every build

| Check | How | Result |
|---|---|---|
| No two parts overlap | `cad/build.py` intersects every printed part with every other part of the assembly, printed or bought, and fails above 0.02 mm³ | none |
| The mirror can turn a full circle | The mirror, its clamp and the magnet are turned in 5° steps. At each step they are intersected with everything around them, and their distance to every fixed part is measured | no contact. The two smallest gaps are the intended ones: 0.5 mm between the top of the clamp and the motor plate, and 1.0 mm between the magnet's path and the hall sensor's shelf |
| The beam is not clipped during a scan | `optics/scan_geometry.py` follows the full beam over ±20° | 3.4 mm spare on the mirror, 1.4 mm in the window |
| Every STL is one closed surface | `cad/build.py` tests each mesh before it accepts it | all 16 closed |
| The lens threads are really cut | The thread cutter measures the volume of the groove it made and fails if it is not a thread | passes |
| Both grating versions | The whole chain is run for 500 and for 300 lines/mm | both pass |

### 10.2 Checks made once

| Check | How | Result |
|---|---|---|
| Does anything need supports? | Each STL was cut into small cubes, layer by layer, and every cube with nothing under it was listed and classified | Only bridges, 45° faces and the tops of round holes. The longest bridge is 27 mm, the roof of the slit slot. No part needs supports. Repeated on the final files after the review, with the same result |
| Are the meshes sound? | Each STL was loaded in a second program and its open edges counted | This found a real fault: the three core block files had open seams at the mouths of the threads. Fixed, and the automatic check above was added |
| Do the parts fit with real tolerances? | The slots and plugs were read against the tolerances of the parts that go in them | Three fits were loosened: the filter slot, the port plug, and the opening ahead of the filter |
| How sensitive is the light along the line to the estimated pupils? | [`optics/pupil_sensitivity.py`](../optics/pupil_sensitivity.py) re-runs the model with other pupil and aperture positions | The table in section 5.5 |
| Do the instructions match the firmware? | Every command, default and number in the first-light page was compared with the firmware source of the previous build | They match: baud rate, commands, replies, default limits, the home position of −711 |
| Do the documents match the results? | The numbers in the documents were compared with the result files, every link was tested, and the code was linted | A handful of wrong statements were corrected (section 11). No broken links |

### 10.3 Independent review

Everything in 10.1 and 10.2 was checked by the same process that made the design. After the first version of this report, the repository was therefore handed to independent reviewers: separate AI agents, each working in its own copy of the repository from a written brief, with none of the reasoning that led to the design. Each one rebuilt the files from the scripts, measured the geometry or re-derived the numbers with code of its own, and reported findings with evidence.

| Reviewer | What it did | Findings |
|---|---|---|
| Assembly and fit | Went through the build guide step by step on the 3D parts: can each part be lowered into place, does each screw reach its insert, how much room does each fit have | 11, of which 2 major |
| Printability | Went through every STL layer by layer: overhangs, bridges, thin walls, threads, print orientation, which kind of printed surface each mating face is | 9, of which 2 major |
| Optics | Re-derived every number from `parameters.py`, with a ray trace of its own: wavelengths, resolution, smile, light along the line, scan geometry, tolerances, lens travel | 12, of which 2 major |
| Second look at the printability findings | Measured each of the nine again by a different method | 8 confirmed, 1 judged less serious, 1 new finding |

That makes 33 findings. The scale was this. A blocker leads to a failed print, a part that cannot be assembled, a wrong purchase, or an instrument that cannot work. A major finding is a wrong number or instruction the builder would act on, or a real risk the documents did not mention. A minor one is unclear, inconsistent or cosmetic. No finding was rated a blocker. Six were rated major and 27 minor.

A second look at the assembly and optics findings was started too, and a usage limit cut it off before it reported. Those 23 findings were instead each measured or derived again while they were being fixed.

The six major findings:

1. **The hall sensor and its board do not come out of the old housing as one piece**, as the build guide said they would. In the old head the sensor's leads pass through a closed slot in the wall. The guide now gives two ways to free the sensor (section 7), and the floor of the new pocket was made thinner so that the piece slides on even if the shelf's underside sags.
2. **Six posts had only 1.0 mm of plastic around their M3 insert.** An insert pressed in hot can bulge or split a wall that thin. Every insert now has at least 1.6 mm around it.
3. **The nose of the slit clamp stood 0.15 mm from the underside of a 27 mm bridge.** A little sag there would have kept the clamp from seating. The clearance is now 0.6 mm, and the build guide says to look at that wall after printing.
4. **The fit coupon's threads had no lead-in, and the block's threads have one.** The coupon could have felt tighter than the block it stands in for. It now has the same lead-in at both faces.
5. **The limits given for the 25 mm lens's back focus (7 to 12 mm) and for the depth of the slit's foil (up to 1.7 mm) were the points where the lenses run out of travel**, with nothing in hand, and the two could not hold together. The stated ranges are now about 8 to 11 mm and 0 to 1.25 mm, and the objective was given 0.5 mm more travel.
6. **"From 0.5 m to the far wall is sharp enough" was wrong.** Focused at 1 m, the picture stays within its focus tolerance from 0.65 m to 2.2 m. The first-light page now says so.

Appendix D lists all 33 findings with what was done about each. Section 11 repeats the ones that changed a part or a number.

**What the reviewers confirmed.** Each reviewer also listed what it had measured and found right. The main points:

- The published STL files are exactly what the scripts produce. All three reviewers rebuilt them and compared.
- Every step of the assembly works on the 3D parts, for both grating versions. The core block lowers onto its three seat faces without touching anything else first, also when it starts 0.3 mm out of place. The slit disc is touched at exactly the three intended points. The lid, the camera with its lens, the scan head, the filter and the cartridge all go in without overlap.
- Every screw reaches its insert and none bottoms out. The fastener counts in the parts list add up.
- The mirror turns a full circle without contact, checked in 1° steps and with stand-ins added for the cable, the sensor's leads and the screw heads.
- All 16 STL files are closed single bodies and lie on the bed the way the print list says. No part has a feature that starts in mid-air. The slit's seat prints on solid plastic. The two stepped bridges in the core block fall on whole layers at 0.1 mm.
- The printed threads have the right pitch, hand and profile, and the three clearances are what the print list says.
- The optical numbers follow from `parameters.py`: the arm angle, the ends of the range, the nm per pixel, the field, the f-number, where the unwanted orders land, the scan numbers, and the light estimate step by step. The printed openings measured on the solids equal the ones in the optical model, and the spacings in the model equal the CAD.
- The scan margins (3.4 mm on the mirror, 1.4 mm in the window) and the pupil table of section 5.5 were reproduced with an independent trace.

**After the fixes.** Each changed part was measured again on the new files. Both grating versions were rebuilt and pass every automatic check. The overhang survey was repeated on the final STL files: no part needs supports, and the one new unsupported region is the 4 mm roof that now closes the lens rest ring. The optical scripts were re-run. The fixes themselves have not yet been seen by a second reviewer.

A second round of review had not been run when this revision was written: of the documents, this report among them, of the mirror instructions against the firmware source, and a read-through from the builder's side.

### 10.4 What has not been checked

- **Nothing has been printed, and no slicer was run.** Thread fit, bridge sag, hole shrinkage, insert fit and how the block seats are all still predictions. Overhangs and thin walls were judged from the geometry, not from real toolpaths.
- **The lenses' real properties.** None of the three has a published prescription, so the model treats each as a perfect thin lens. Blur, distortion (which adds to smile and keystone) and the shift of focus between 507 and 961 nm are not in it, and every figure for light lost at the ends of the line rests on estimated pupil positions.
- **A few vendor dimensions** that could not be read or measured: the depth of the slit's foil in its disc and which face it is nearer to, the height of the sensor above its board, and where the pupils sit inside the lenses. The drawing of the slit could not be opened, so the foil depth is an estimate from the product photo.
- **The real camera board.** The camera plate is drawn from the listing and from your two caliper readings. The height of the components beside the lens holder, where the USB cable leaves the board, and how much of the 16 mm lens's thread ends up inside the holder (about 3 mm by the estimates) stay unconfirmed until the board is on the plate.
- **Stray light.** Where the zero order lands was worked out. Where it goes after that was not.
- **The firmware on the real motor.** Its commands and defaults were read from its source. Which way it homes in this mirrored layout shows on the first run (section 7).
- **The fixes made after the review** were measured again, but not by a second reviewer.

## 11. Corrections made along the way

A record of what was wrong at some point and how it was caught. Most of these would have cost a reprint or a confusing first evening.

| What was wrong | How it was caught | What changed |
|---|---|---|
| The 25 mm lens's back focus was guessed at 5.5 mm | Your caliper reading: about 9 mm | The collimator seat and everything behind it moved 3.5 mm |
| The camera's lens holder was assumed tall enough to hold the 16 mm lens firmly | Your caliper reading: 9 mm tall | A lens rest ring was added inside the base |
| The thread cutter silently made a plain bore when the thread length was not a whole number of turns | The objective bore looked smooth in a picture | The cutter now works in whole turns and checks the groove it cut |
| In the first layout the old mirror clamp could not make a full turn without touching a wall | Working out the swing of the clamp before drawing the chamber | The layout was mirrored, and a full-turn check was added to the build |
| The slit's seat was first on the collimator side | The 12 mm lens has only 4.0 mm between its barrel and its image | The seat moved to the objective side |
| The scan was planned for 16 microsteps per step | Reading the firmware's defaults: it uses 32 | All scan numbers were recomputed |
| An early hand estimate gave about 340 electrons per pixel | Writing the estimate as a script with named assumptions | The honest figure is 10 to 30 per pixel in 30 ms, and the documents say so |
| The print list said "well under 150 g" | Adding up the part volumes | About 220 g at most |
| A crash in the build script went unnoticed, and the print list stayed stale | The CAD program reports success even when a script fails | The build now ends with `checks passed`, and that line is what counts |
| The core block STLs had open seams at the thread mouths | Loading them in a second program | The lead-in geometry changed, and the build now tests every mesh |
| The filter slot was only 0.3 mm wider than the filter, the port plug only 0.2 mm smaller than its hole, and the opening ahead of the filter clipped the beam slightly | Reading the fits against real tolerances | Slot 0.7 mm wider than the filter, plug 0.4 mm smaller than the port (0.6 mm since the review), opening widened to 12.2 mm and added to the optical model |
| Several statements in the documents were wrong: what the first spectrum looks like, the sign of the home angle, which parts change with the camera standoff height, how even the light is along the line | Reading each document against the model and the CAD | Corrected |

Found by the independent review (section 10.3). These are the findings that changed a part or a number. Appendix D has all 33.

| What was wrong | How it was caught | What changed |
|---|---|---|
| The build guide said the hall sensor and its board come out of the old housing as one piece | Reading the previous build's CAD: the leads pass through a closed slot in the wall | Two ways to free the sensor are described. The floor of the new pocket went from 0.8 to 0.6 mm |
| Six posts had 1.0 mm of plastic around their M3 insert | Measuring the solids | At least 1.6 mm around every insert. The posts, the motor plate and the lid changed |
| The slit clamp's nose stood 0.15 mm from the underside of a 27 mm bridge | Measuring the solids | 0.6 mm, and a check after printing |
| The fit coupon's threads had no lead-in, and it was tried with bare lenses | Cutting sections through the coupon and the block | The block's lead-in at both faces of the coupon. The lenses are tried with their PTFE tape on |
| The lens rest "ring" was split at its top into two thin arms | Probing the solid | Closed, with a flat roof 4 mm wide |
| The core block had 0.5 mm of room beside a lid post, and ±0.2 mm in its screw holes | Measuring the solids | 1.0 mm and ±0.4 mm, so the three seat faces place the block and the screws do not |
| The table ears had 1 mm of plastic past the end of each slot | Measuring the solids | 3 mm, and room for a 16 mm washer |
| Three fits had less room than a printer's usual error: the cartridge in its slot, the camera lens in the lens rest, the port plug | Reading the fits against typical printing error | Cartridge edges chamfered, lens rest 0.5 mm wider than the lens head, plug 0.6 mm smaller than the port, and a line of advice at each step |
| "Back focus from 7 to 12 mm" and "foil depth up to 1.7 mm" were the hard ends of the lens travel and could not both hold | Adding up the travel | About 8 to 11 mm and 0 to 1.25 mm. The objective got 0.5 mm more travel |
| "From 0.5 m to the far wall is sharp enough" | The thin-lens formula against the design's own focus tolerance | Focused at 1 m, sharp from 0.65 m to 2.2 m |
| The model placed the scene 1 m from the slit but sized the field for 1 m from the lens | An independent derivation of the same numbers | Resolution 4.05 to 4.00 nm, smile 4.3 to 8.6 pixels to 4.2 to 8.4 |
| For 300 lines/mm the range started at "380 nm" | 380 nm was the end of the model's wavelength table, not the edge of the sensor | 348 nm. Smile and keystone are now given for the usable range |
| Three rows of the tolerance table left out a factor that comes from the grating's angle | Deriving them again | 7 to 8 nm, 22 to 21 pixels with a 34 pixel move along the slit, 14 to 15 pixels |
| The pupil table left out the collimator's aperture | Asking which estimate matters most | Two rows added (section 5.5), and a script that writes the table |
| A scan from −178 to +178 was counted as 178 lines | Counting both ends | 179 |
| The film was to be cut "no larger than 16 × 16 mm", the exact size of its recess | Measuring the recess | About 15 × 15 mm |

## 12. Risks and open questions

Ordered by how likely each is to matter.

| Risk | What would happen | What is in place |
|---|---|---|
| **Printed M12 × 0.5 threads do not come out usable** | The lenses do not screw in, or wobble | The fit coupon with three clearances, three versions of the core block, PTFE tape for small play, and as a last resort an M12 × 0.5 tap through the tight block |
| **The 25 mm lens's back focus is outside about 8 to 11 mm** | The collimator cannot reach focus | Measure it first. A reading between 8.5 and 10.5 mm means print as it is. Outside that, change one number and rebuild: the block and the base change |
| **The signal is weak** | Noisy spectra, long scans | Halogen lamp with a reflector close to the scene, longer exposures, gain, adding pixels. A blazed glass grating would give two to three times more light |
| **The slit's foil sits deeper in its disc than estimated** | The focus positions shift | Any depth from 0 to 1.25 mm is inside the focus travel, and with the face nearer the foil toward the objective that is every depth it can have |
| **Stray light from the zero order** | The dark parts of the spectrum look grey | Black print, black flocking or paint inside the camera's lens holder, black tape on the back of the camera board |
| **The lenses cannot hold focus over the whole range at once** | One end of the spectrum is softer than the other | Focus the collimator for the middle of the range. The slit image is 11 pixels wide, so a pixel or two of blur changes little |
| **The film grating is uneven or not flat** | A softer or dimmer spectrum | It is good enough to start with. The glass grating is the upgrade |
| **The camera board differs from its listing** | The camera plate does not fit | Check the hole spacing, board size and component height first. Only the camera plate changes |
| **The motor homes the wrong way round** | The mirror parks facing the wrong way | One setting, `dir_inv`, described in section 7 |
| **A long bridge sags** | Strands hang from the roof of the slit slot where the clamp's nose comes down, the hall sensor's shelf comes out thicker than drawn, or the port is slightly out of round | The nose has 0.6 mm to spare, the floor of the sensor's pocket is thin enough to leave room, and the plug is 0.6 mm smaller than the port. The build guide says what to look at after printing and what to scrape |
| **The hall sensor is damaged on its way out of the old housing** | No homing until it is replaced | Cutting the old wall away leaves the leads alone. The sensor is an A3144, a common and cheap part |
| **A pad insert goes in crooked, or the iron marks a seat face** | The core block does not sit flat or square | The two pad inserts sit 41 mm down, close to two of the faces the block seats on. The guide asks for a long thin tip and a look at both faces afterwards. The coupon has an insert hole to practise on |

Open questions that only the real parts can answer:

1. Which thread clearance fits your printer.
2. The real back focus of the 25 mm lens, and the foil depth of the slit.
3. Whether the camera is the OV9281 the design assumes. The listing's title says so, but its specification table also names a larger sensor. The largest picture size the camera offers settles it: 1280 × 800 is the OV9281.
4. The measured wavelength range and resolution, to compare with the model.

## 13. What comes next

Your steps, in order, with the page for each:

| Step | Page |
|---|---|
| Measure the 25 mm lens's back focus and check the camera board and your stock of inserts and screws | [measure_first.md](measure_first.md) |
| Order the slit | [bom.md](bom.md) |
| Print the fit coupon, pick the thread, print the parts | [PRINT_LIST.md](../cad/PRINT_LIST.md) |
| Assemble | [assembly.md](assembly.md) |
| First light, then the four focus and alignment steps | [first_light.md](first_light.md) |
| Write the code, one small piece at a time: grab a frame, dark frame, wavelength scale, one line as spectra, move the mirror, scan, white reference, smile | [first_light.md](first_light.md#e-what-to-write-yourself) |

Things worth feeding back into `parameters.py` once the real parts are in hand, so that the model matches the instrument: the measured back focus (`COLL_BFL`), the foil depth (`SLIT_FOIL_DEPTH`), the thread clearance that fitted (`THREAD_CLEARANCE`), and the measured wavelength range.

Options for later, none of them needed now: the 300 lines/mm glass grating for more light, a 25 µm slit for twice the sharpness at half the light (the same disc, so nothing printed changes), and a galvo in place of the stepper for fast scanning.

## 14. Where everything is

```
parameters.py        every dimension of the design, in one file
optics/              the optical model (Optiland) and its results
  model.py             ray trace: wavelengths on the sensor, resolution, smile, light along the slit
  scan_geometry.py     does the mirror and its window pass the whole beam at every scan angle?
  light_budget.py      how many electrons per pixel to expect
  pupil_sensitivity.py how much the estimated pupil positions of the lenses matter
  results/             numbers (JSON) and figures from those scripts
cad/                 the printable parts (FreeCAD, scripted in Python)
  build.py             builds every part, checks clearances and meshes, writes the files below
  parts/               one script per part
  stl/                 print these
  step/                the same parts as STEP, and the whole assembly
  labframe_hsi.FCStd   the assembly, to open in FreeCAD
  PRINT_LIST.md        what to print and how (written by build.py)
  renders/             pictures (written by render.py)
docs/                plan, explanation, order list, assembly, first light, this report
tools/               how to set up Python and FreeCAD to rebuild everything
```

| To read about | Go to |
|---|---|
| How the instrument works, part by part | [how_it_works.md](how_it_works.md) |
| Why each choice was made, tolerances, stray light | [design_notes.md](design_notes.md) |
| What to buy and what is already on hand | [bom.md](bom.md) |
| What to measure before printing | [measure_first.md](measure_first.md) |
| Printing | [PRINT_LIST.md](../cad/PRINT_LIST.md) |
| Putting it together | [assembly.md](assembly.md) |
| First spectrum, focus, alignment, scanning, the code to write | [first_light.md](first_light.md) |
| The optical model and its figures | [optics/README.md](../optics/README.md) |
| The parts and how to rebuild them | [cad/README.md](../cad/README.md) |
| Setting up the tools on Windows | [tools/README.md](../tools/README.md) |

## Appendix A. Key positions

Distances along the main axis, measured from the slit's foil. Negative is toward the scene.

| Where | Position |
|---|---|
| Inside face of the scan chamber's end wall | −53.3 mm |
| Motor shaft | −39.2 mm, and 5.0 mm behind the axis |
| Centre of the mirror's face | −34.2 mm |
| Front of the objective, focused at infinity | −24.2 mm |
| Partition, the face toward the scan chamber | −19.1 mm |
| Core block | −16.1 to +16.0 mm |
| Slit seat, the face the disc presses against | −0.6 mm |
| Slit foil | 0 |
| Collimator barrel | +9.0 to +30.0 mm |
| Grating wall | +33.0 to +44.3 mm |
| Filter slot | from +34.2 mm, 3.7 mm wide |
| Cartridge slot | from +38.9 mm, 4.4 mm wide |
| Grating surface | +43.1 mm |

Along the camera arm, measured from the centre of the grating:

| Where | Distance |
|---|---|
| Front of the camera lens | 6.0 mm |
| Lens rest ring | 8.0 to 10.2 mm |
| Camera wall | 19.3 to 22.3 mm |
| Sensor | 27.3 mm |

The optical axis is 24 mm above the floor of the base, and the floor is 3 mm thick.

## Appendix B. Tools, and the order the work was done in

| For | Tool |
|---|---|
| Optical model | Optiland 0.6.3 on Python 3.13, with NumPy and Matplotlib |
| CAD | FreeCAD 1.1.3, scripted in Python and run from the command line |
| Pictures | PyVista 0.49 |
| Mesh and overhang checks | trimesh, and a small script written for the purpose |

The order of the work:

1. The previous repository was read: parts list, CAD notes, optical model and firmware.
2. The tools were set up and tried.
3. First-order numbers were worked out by hand to choose the lens roles and the grating pitch, and a plan was posted.
4. Vendor dimensions and prices were read on 1 December 2026: the slit and the gratings from Thorlabs, the lens drawings from Commonlands. The camera's listing text and the caliper numbers came from you.
5. `parameters.py` and the optical model were written and run for both gratings.
6. The CAD was written part by part, with the clearance checks, and built for both gratings.
7. The scan geometry and the light estimate were written.
8. The documents were written, then read again against the model and the CAD and corrected.
9. Fits, printability and meshes were checked, and the faults found were fixed.
10. Everything was rebuilt from the scripts and published.
11. This report was written.
12. The repository was reviewed independently (section 10.3). The findings were fixed, everything was rebuilt and published again, and this report was revised.

The code is about 2500 lines of Python. All the numbers and pictures in the documents are written by those scripts, so they can be reproduced with the commands in the top-level [README](../README.md#changing-something).

The work was published on the branch `claude/project-thread-l4vshu`. The repository was empty when the work started, so that branch became its default branch and there was nothing to open a pull request against.

## Appendix C. Words used

| Word | Meaning |
|---|---|
| Push-broom | A camera that records one line of the scene at a time and builds a picture by moving that line |
| Objective | The lens that forms an image of the scene, here on the slit |
| Slit | A narrow gap that lets one line of the image through |
| Collimator | The lens that turns the light from each point of the slit into a parallel beam |
| Grating | A surface with many fine grooves that bends each colour by a different angle |
| Order | A grating makes several spectra. The first order is the one used. The zero order is the light that goes straight through. The second order is spread twice as far |
| Long-pass filter | A filter that blocks light below a certain wavelength, here 495 nm |
| Aperture stop | The opening that limits how much light gets through the whole system |
| Pupil | The stop as it appears when looking into a lens from outside |
| Field lens | An extra lens at the slit that steers light from the ends of the line back toward the axis. Not needed here |
| f-number | Focal length divided by the diameter of the opening. A smaller number is a wider cone of light |
| Smile | The slight curve of a spectral line across the sensor |
| Keystone | A slight change in the length of the slit's picture with wavelength. Here it is longest at both ends of the spectrum |
| Datum | A face that another part is positioned against |
| Heat-set insert | A small brass nut that is pressed into a printed hole with a soldering iron |
| Microstep | A fraction of one step of the stepper motor. Here 32 per step, 6400 per turn |
| Data cube | The result of a scan: a spectrum for every point of the picture |

## Appendix D. The review's findings, one by one

All 33 findings of the independent review (section 10.3), in the reviewers' order. M is assembly and fit, P is printability, V is the second look at the printability findings, O is optics.

| | Rated | Finding | What was done |
|---|---|---|---|
| M1 | major | The build guide said the hall sensor and its board come out of the old housing as one piece. They cannot: the leads pass through a closed slot in the old wall | Guide rewritten with two ways to free the sensor. The floor of the new pocket went from 0.8 to 0.6 mm, so the piece slides on even if the shelf's underside sags |
| M2 | major | Six posts had only 1.0 mm of plastic around their M3 insert | Posts enlarged. Every insert has at least 1.6 mm around it |
| M3 | minor | The two inserts in the pad sit 41 mm down, each about 5 mm from a wall the block seats against, and the guide did not mention it | Guide: set these two first, with a long thin tip leaning away from the walls, and look at both wall faces afterwards |
| M4 | minor | The core block had 0.5 mm of room beside the lid post behind the partition | 1.0 mm |
| M5 | minor | The block's hold-down holes left it ±0.2 mm to settle against its three seat faces | Holes widened to 3.8 mm, which is ±0.4 mm. Guide: both screws must start by hand, and what to do if one does not |
| M6 | minor | The table ears had 1.0 mm of plastic past the end of each slot | Ears widened to 20 mm: 3 mm past each slot end, and room for a 16 mm washer |
| M7 | minor | The film was to be cut "no larger than 16 × 16 mm", the exact size of its recess | Guide and parts list: about 15 × 15 mm |
| M8 | minor | The back focus range "7 to 12 mm" left no focus travel at either end | See O1 |
| M9 | minor | "The smallest gap around the mirror is 1.0 mm" left out the 0.5 mm between the clamp and the motor plate. The build measured the gap to three parts only, every 15° | The build now measures the gap to every fixed part every 5°, and the text names both gaps |
| M10 | minor | The guide did not say where on the back wall the hall sensor's cable goes up | It does now: 2 to 9 mm nearer the partition than the edge of the shelf, where the motor plate has its notch |
| M11 | minor | The core block cannot be lifted out while the objective is screwed in, and the guide did not say so | New section in the guide, "Taking it apart again" |
| P1 | major | The nose of the slit clamp stood 0.15 mm from the underside of the 27 mm bridge over the slit slot | 0.6 mm. Guide: look at that wall for hanging strands after printing |
| P2 | major, minor to major on the second look | The fit coupon's threads had no lead-in, unlike the block's threads they stand in for | The coupon has the block's 45° lead-in at both faces |
| P3 | minor | The lens rest "ring" was split at its top and ended in two thin arms | Closed, with a flat roof 4 mm wide |
| P4 | minor | Insert posts with 1.0 mm walls, one of them 0.5 mm from the core block | See M2 and M4 |
| P5 | minor | "The only overhangs are short bridges and the tops of round holes" left out the two 45° ramps of the slit seat | Wording corrected in the print list and in this report |
| P6 | minor | Four fits had less room than a printer's usual error, with no advice in case they bind: the cartridge in its slot, the camera lens in the lens rest, the port plug, the block's screw holes | Lens rest 0.5 mm wider than the lens head, plug 0.6 mm smaller than the port, the cartridge's bed edges chamfered, screw holes as in M5, and a line of advice at each of those steps |
| P7 | minor | The same as M7 | See M7 |
| P8 | minor | Layer heights disagreed between the print list and two other pages | Made to agree: the fit coupon and the core block print at 0.1 mm layers |
| P9 | minor | `parameters.py` had a clearance that nothing used, and a comment that gave 34 mm for a 33 mm depth | Removed and corrected |
| V1 | minor | The coupon was tried with bare lenses, but the lenses go into the block with a turn of PTFE tape | The coupon is tried with the tape on |
| O1 | major | "Back focus from 7 to 12 mm" and "foil depth up to 1.7 mm" were the hard ends of the lens travel, with nothing in hand, and could not both hold | Stated ranges are about 8 to 11 mm and 0 to 1.25 mm, with the sum that has to hold (section 5.9). The objective got 0.5 mm more inward travel |
| O2 | major | "From 0.5 m to the far wall is sharp enough" contradicted the design's own focus tolerance | First-light page: focused at 1 m, sharp from 0.65 m to 2.2 m. At 0.5 m and at a far wall the blur is about as wide as the slit |
| O3 | minor | The model placed the scene 1 m from the slit but sized the field for 1 m from the lens, so every result that depends on the field was 1.25% too large | Fixed and re-run: resolution 4.05 to 4.00 nm, smile 4.3 to 8.6 pixels to 4.2 to 8.4 |
| O4 | minor | For 300 lines/mm the short end of the range, "380 nm", was the end of the model's wavelength table. The sensor's edge is at 348 nm | Table extended. Resolution, smile and keystone are now taken inside the usable range |
| O5 | minor | Keystone was described as one end of the spectrum against the other. It is both ends against the middle | Wording and table corrected (section 5.4) |
| O6 | minor | A scan from −178 to +178 in steps of 2 is 179 lines, not 178 | Corrected on every page |
| O7 | minor | Three rows of the tolerance table left out a factor that comes from the grating's angle | Derived again: 8 nm, 21 pixels with a 34 pixel move, 15 pixels (section 5.9) |
| O8 | minor | The table of beam sizes gives the beam after clipping. The text did not say that the full beam is larger than the openings at the corners of the picture | Said, with the sizes (section 5.5 and the optics README) |
| O9 | minor | The pupil table left out the estimate that matters most: where the collimator's aperture sits | Added to the model, to a new script and to the table (section 5.5) |
| O10 | minor | The second-order margin at the red edge, 29 nm, is smaller than shifts that the tolerance table called harmless | Said in sections 5.6 and 5.9 and on the first-light page: do not use columns beyond 990 nm |
| O11 | minor | The light table had a row for 500 nm, which is not on the sensor | Replaced by 520 nm |
| O12 | minor | The two scripts place the objective's entrance pupil differently | Neither is wrong for its purpose. The scan window keeps 1.9 mm of spare height at the estimated position and 1.1 mm if the pupil were 5 mm deeper, which the design notes now say |
