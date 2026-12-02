# Labframe-HSI design report

*Written on 2 December 2026. This report describes the design as it stands in this repository on that date: what was asked for, what was decided and why, how it was checked, and what is still open. Everything in it is designed and checked in software. Nothing has been printed or assembled yet.*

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
| Printed parts | eight, plus a small test coupon. About 170 cm³ if printed solid, so 210 g of filament at most |
| Size | 136 × 61 × 73 mm with the motor and camera on |
| Adjustments | five, each made once on the screen and then locked |
| To buy | one slit, Thorlabs S50LK, $130.24 |

### Where it stands

| Step | State |
|---|---|
| Optical design, modelled in Optiland, for the 500 lines/mm film and for an optional 300 lines/mm glass grating | done |
| Printable parts, scripted in FreeCAD, with automatic clearance and mesh checks | done |
| Order list, print list, assembly, alignment and first-light instructions | done |
| Printing and assembly | not started |
| First light, calibration and scanning code | not started, and yours to write |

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
| A washer with a 4 mm hole in front of the objective as the aperture stop | The camera lens's own opening is the stop | One part less, and small pupil mismatches cost nothing |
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

With the 12 mm lens the light is even along the line to within about 5%. With the 16 mm lens the ends of the line lose 19 to 28%. Spectrographs usually fix this with an extra "field lens" at the slit, and the previous build had one. Choosing the 12 mm lens as the objective makes that part unnecessary.

**The 16 mm lens is the camera lens because it fits the camera's own holder.** The holder already sets the lens squarely over the sensor, so nothing printed has to do that job. Its opening, 7.8 mm across, is also the narrowest point of the whole path, so it acts as the aperture stop and no separate stop part is needed. Seen from the slit it accepts an f/3.2 cone, which the f/2 objective fills with room to spare.

That leaves the 25 mm lens as the collimator. The ratio of the last two focal lengths, 15.6 / 25 = 0.62, is how much smaller the slit's image on the sensor is than the slit.

### 5.3 The model

[`optics/model.py`](../optics/model.py) builds the instrument in Optiland and traces rays through it. The three lenses have no published prescriptions, so each one is modelled as a perfect thin lens with the right focal length and with its pupil in the right place. Every real opening is in the model as an aperture: the collimator's 12.5 mm aperture, the opening in the grating wall, the filter, the hole between filter and grating, the cartridge and the camera lens's pupil.

This is enough to answer what the design depends on: which wavelength lands where, how much spectral lines curve, how much light gets through from each point of the slit, and how big the beam is on every part. It does not predict lens blur. Section 12 comes back to that.

The model reads every dimension from [`parameters.py`](../parameters.py), the same file the CAD reads. Its numbers are tagged with where they came from. There are 119 tags: 56 design choices, 39 from vendor drawings, listings and datasheets, 12 taken from the previous build's CAD and firmware, 6 measured, and 6 estimates. The estimates are the ones to watch, and section 10.3 names them.

### 5.4 Results

All from [`optics/results/summary_500.json`](../optics/results/summary_500.json) and [`summary_300.json`](../optics/results/summary_300.json), which `model.py` writes.

| | 500 lines/mm film (default) | 300 lines/mm glass (option) |
|---|---|---|
| Camera arm angle | 21.72° | 13.00° |
| Wavelengths on the sensor | 507 to 961 nm | 380 to 1141 nm |
| Usable without order overlap | 507 to 961 nm | 495 to 990 nm |
| nm per pixel | 0.357 | 0.625 |
| Spread on the sensor | 8.4 µm per nm | 4.8 µm per nm |
| Slit image on the sensor | 33 to 36 µm, 11 to 12 pixels | 32 to 34 µm, 11 pixels |
| Spectral resolution | 4.05 nm | 6.75 nm |
| Smile at the ends of the slit | 4.3 to 8.6 pixels | 1.9 to 5.8 pixels |
| Keystone | 2.9 pixels | 3.0 pixels |
| Field along the slit | 18.2° (320 mm at 1 m) | the same |
| Line thickness | 4.2 mrad, 0.24° (4.2 mm at 1 m) | the same |
| Slit length in use | 3.85 mm of the 10 mm | the same |
| Cone accepted at the slit | f/3.2 | the same |
| Zero order lands | 6.2 mm from the sensor centre | 3.6 mm from the sensor centre |

![Wavelength against pixel column, and the curve of a spectral line](../optics/results/spectrum_map_500.png)

*Left: wavelength against pixel column. It is close to a straight line, and a cubic fit to it is good to 0.02 nm. Right: smile, the curve of a spectral line from the bottom row to the top row.*

Two small distortions are built into any simple spectrograph. **Smile**: a spectral line is slightly curved, so its ends sit 4 to 9 pixels (1.5 to 3 nm) away from its middle. **Keystone**: the picture along the slit is very slightly larger at one end of the spectrum than at the other, by under 3 pixels in 800. Both are fixed properties of the layout. They are measured once with a lamp and corrected in software.

The pixels sample the spectrum 11 times finer than the slit resolves it. That is deliberate: neighbouring pixels can be added together to cut noise without losing detail. What the instrument really resolves is about 110 bands of 4 nm, about 80 points along the line, and 179 lines across the scan.

### 5.5 Light along the line, and how sure that is

The beam was sized to just fill the largest parts on hand, the 12.5 mm filter and collimator. At the very ends of the line, at the far-red end of the spectrum, it reaches the edge of the filter and about 5% is lost. Over the rest of the picture the loss is under 2%.

That result depends on where the pupils sit inside two of the lenses, which are estimates. The model was re-run with other values to see how much it matters:

| If the estimate is wrong like this | Light lost at the ends of the line |
|---|---|
| As designed | 1% at 517 nm, 5% at 951 nm |
| The objective's light leaves at up to 9° instead of the listed 6° | no change |
| The objective's light leaves at 12° | 1.5% at 517 nm, 7% at 951 nm |
| The camera lens's pupil sits 8 mm behind its front instead of 5 mm | 6% at 517 nm, 9% at 951 nm |
| The camera lens's pupil sits 3.5 mm behind its front | none at 517 nm, 3% at 951 nm |

So the objective has room to spare, and the camera lens's pupil can cost a few percent in the corners of the picture. It is a smooth fall-off either way, and dividing by a white reference removes it.

### 5.6 The orders that are not wanted

A grating makes more than one spectrum.

- **Second order.** Second-order light of wavelength λ lands where first-order light of 2λ lands. The filter blocks everything below 495 nm, so the first second-order light lands where 990 nm would be, and that is past the end of the sensor at 961 nm. The whole range is clean.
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
| 500 nm | 9 | 1000 | 32 |
| 600 nm | 24 | 2900 | 53 |
| 700 nm | 32 | 3800 | 61 |
| 800 nm | 25 | 3000 | 55 |
| 900 nm | 13 | 1500 | 39 |
| 950 nm | 8 | 960 | 31 |

This is good to a factor of two or three, no better. The sensor's sensitivity curve and the film's efficiency are guesses. What it means in practice: use a halogen lamp close to the scene, with a reflector if possible (about four times more light than a bare bulb), expect 30 to 200 ms per line, use the camera's gain, and add pixels together. At 100 ms per line a full scan takes about 20 seconds. Halogen is the right lamp because its spectrum is smooth and reaches into the infrared. White LEDs stop at about 700 nm.

### 5.9 How far things can be off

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
| Slit foil depth in its disc | Any depth up to 1.7 mm works | Objective and collimator focus |
| Scan mirror height on the shaft, 1 mm | Nothing: 4 mm of spare mirror above and below the beam | |

The pattern is that position errors of printed parts only shift the spectrum, and the wavelength calibration absorbs a shift. Nothing printed has to be accurate to better than a few tenths of a millimetre. The two things that do need care, focus and rotation, are adjustments made on the screen.

What matters more than accuracy is that nothing moves afterwards. A collimator that shifts 0.1 mm in a loose thread moves the spectrum by 7 nm. That is why each lens gets a turn of PTFE tape, and why the wavelength calibration should be repeated whenever a lens has been turned or the instrument has been taken apart.

## 6. Mechanical design

![Exploded view with every part named](../cad/renders/exploded.png)

*Every part, pulled apart. Blue, orange, green and grey parts are printed. Black and dark parts are reused or bought.*

### 6.1 The rules the printed parts follow

These are the answer to "shaky tolerances".

1. **The parts that must line up share one bore.** The objective, the slit and the collimator all sit in the core block. The printer draws that bore as a stack of circles, so the three are concentric however the rest of the instrument comes out.
2. **Every part seats on named faces.** The core block sits on a pad (bottom), against the front wall (side) and against the partition (front): three, two and one points of contact, so it has exactly one position. Screws only hold it there.
3. **The slit seats on a printed top surface.** The face the slit disc presses against is the top of a solid layer in the print, the flattest and cleanest surface a printer makes. Two 45° ramps and the 45° nose of the clamp push the disc onto that face and centre it at the same time.
4. **Edges are chamfered where a face is a datum.** The first layers of a print bulge outward a little. A 0.8 mm chamfer on every edge of the core block keeps that bulge off the faces it seats on.
5. **Printed-to-printed joints are only in parallel light.** Between the collimator and the camera lens a small sideways error moves nothing and blurs nothing. The block-to-base joint and the camera mount are both there.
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
| **Core block** | Holds the objective, the slit and the collimator on one bore. The only part printed at 0.1 mm layers | The pad, the front wall and the partition |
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

The block is 32.6 mm long, 34 mm wide and 32 mm tall. From front to rear it has the objective thread, a thin wall with a small rectangular window (the field mask, 3.0 by 5.6 mm, which keeps the unused part of the objective's image out of the spectrograph), the slot for the slit disc, a plain 9 mm bore, and the collimator thread.

**The slit seat.** The disc drops into its slot from the top. The slot's wall on the objective side is the seat. Two 45° ramps low on the opposite wall and the 45° nose of the clamp touch the disc's rear edge at three points, and push it forward onto the seat and toward the centre at once. Before the clamp is tightened the disc can still be turned by a fingertip, which is how the slit is set upright.

**The threads.** Both M12 × 0.5 threads are modelled as real helical threads and print standing upright, with the block's front face on the bed. A clearance is added to the thread diameter: 0.30 mm by default, 0.20 and 0.40 mm in the two alternative blocks. One turn of PTFE tape on each lens takes up the remaining play and holds the focus.

**How it prints without supports.** With the bore upright, the slot is a cavity whose roof has to bridge 27 mm, and that roof has the 9 mm bore through its middle. A hole in the middle of a bridge normally prints badly. The roof is therefore drawn in two steps: the first layers bridge straight across on both sides of the bore, the next layers bridge the short way between them, and only then does the round bore start. The thin wall with the field mask is made the same way. The seat, which matters, is the floor of the cavity and prints on solid plastic.

### 6.4 The base

The base is one print, 131 × 61 × 51 mm, with a 3 mm floor and 3 mm walls. The optical axis is 24 mm above the floor. Its compartments, from the mirror end:

- **Scan chamber.** The mirror turns here. A 24 by 22 mm window in the front wall is where the instrument looks out. A round port in the end wall lets the instrument look straight out, without the mirror, during alignment, and is plugged afterwards. Three posts carry the motor plate. A small shelf low in the chamber holds the hall sensor 1.0 mm under the magnet's path.
- **Partition.** A wall with a hole for the objective. The core block's front face seats against it.
- **Pad.** A raised platform that the core block sits on, with two inserts for its hold-down screws and a pocket for a tripod nut.
- **Grating wall.** A thick cross wall with two slots in its top. The filter drops into the narrow one and the grating cartridge into the wide one. The wall closes off the camera compartment, so the only way through is the hole on the axis.
- **Camera wall.** The end wall, printed at 21.7° to the axis. A ring inside the base, the lens rest, holds the front of the camera lens. The camera plate clamps to the outside of the wall with two screws.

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

**One thing to check on the first run.** This base is laid out as a mirror image of the old head, because that is the way the old mirror clamp clears the walls through a full turn. The motor may therefore need to turn the other way to home. If, after the first `HOME`, the mirror does not sit at 45° facing the window and the objective, send `CFG dir_inv=1`, `SAVE`, and `HOME` again. The mirror has room to turn a full circle, so nothing is harmed by trying. [first_light.md](first_light.md) has the details.

## 8. What to order

One part.

| Part | Price | Why |
|---|---|---|
| [Thorlabs S50LK](https://www.thorlabs.com/thorproduct.cfm?partnumber=S50LK): slit, 50 µm wide, 10 mm long, in a 1 inch disc | $130.24, read from Thorlabs' site on 1 December 2026 | See below |

**The case for it.** The slit sets both the spectral resolution and the thickness of the line of sight, so it is the one part where quality shows up directly in the data. A made slit is the same width along its whole length, to ±3 µm. Two razor blades set by hand are not, and a slit that is wider at one end is brighter and blurrier at that end. The made slit also comes as a flat 1 inch disc, which is what makes the simple seat in the core block possible. The 10 mm length matters: the instrument uses 3.85 mm of it, and the shorter 3 mm slits would cut the view down.

**While it ships.** The printed `blade_slit_disc` takes two pieces of snap-off blade glued a 0.05 mm feeler gauge apart. It has the size of the real slit and puts the blade edges in the same plane, so everything can be assembled, focused and tried with it.

**Not ordered.** A grating: the 500 lines/mm film does the job. A 300 lines/mm glass grating (Thorlabs GT13-03, $97.23, or GTI25-03, $125.84) is a ready option for later if more light is wanted. It gives 6.75 nm resolution in place of 4 nm, and the base, lid and cartridges for it are already built.

**Worth having, all cheap:** PTFE thread tape, a few more M3 × 8 screws if stock is short, a 1/4"-20 nut for a tripod, and an M12 × 0.5 tap only if the printer cannot make a clean lens thread. The list is in [bom.md](bom.md).

## 9. What to print

[PRINT_LIST.md](../cad/PRINT_LIST.md) is the print table. The build script writes it, so it always matches the STL files. In short:

| Order | Part | Notes |
|---|---|---|
| 1 | Fit coupon | First. 0.1 mm layers. Try the 12 mm and 25 mm lenses in its three threads and pick the core block to match |
| 2 | Core block | 0.1 mm layers, 4 walls, supports off, front face on the bed |
| 3 to 9 | Slit clamp, base, camera plate, grating cartridge, lid, motor plate, port plug | 0.2 mm layers, no supports. The base is the long print |

Black PETG or PLA, matte if available. Every STL is already turned the way it prints.

## 10. How the design was checked

### 10.1 Checks that run on every build

| Check | How | Result |
|---|---|---|
| No two parts overlap | `cad/build.py` intersects every printed part with every other part of the assembly, printed or bought, and fails above 0.02 mm³ | none |
| The mirror can turn a full circle | The mirror, its clamp and the magnet are turned in 5° steps and intersected with everything around them | no contact. The smallest gap is the intended 1.0 mm between the magnet's path and the hall sensor's shelf |
| The beam is not clipped during a scan | `optics/scan_geometry.py` follows the full beam over ±20° | 3.4 mm spare on the mirror, 1.4 mm in the window |
| Every STL is one closed surface | `cad/build.py` tests each mesh before it accepts it | all 16 closed |
| The lens threads are really cut | The thread cutter measures the volume of the groove it made and fails if it is not a thread | passes |
| Both grating versions | The whole chain is run for 500 and for 300 lines/mm | both pass |

### 10.2 Checks made once

| Check | How | Result |
|---|---|---|
| Does anything need supports? | Each STL was cut into small cubes, layer by layer, and every cube with nothing under it was listed and classified | Only bridges and the tops of round holes. The longest bridge is 27 mm, the roof of the slit slot. No part needs supports |
| Are the meshes sound? | Each STL was loaded in a second program and its open edges counted | This found a real fault: the three core block files had open seams at the mouths of the threads. Fixed, and the automatic check above was added |
| Do the parts fit with real tolerances? | The slots and plugs were read against the tolerances of the parts that go in them | Three fits were loosened: the filter slot, the port plug, and the opening ahead of the filter |
| How sensitive is the light along the line to the estimated pupils? | The model was re-run with other pupil positions | The table in section 5.5 |
| Do the instructions match the firmware? | Every command, default and number in the first-light page was compared with the firmware source of the previous build | They match: baud rate, commands, replies, default limits, the home position of −711 |
| Do the documents match the results? | The numbers in the documents were compared with the result files, every link was tested, and the code was linted | A handful of wrong statements were corrected (section 11). No broken links |

### 10.3 What has not been checked

- **Nothing has been printed.** Thread fit, bridge quality, insert fit and how the block seats are all still predictions.
- **The lenses' real image quality.** The model treats them as perfect.
- **A few vendor dimensions** that could not be read or measured: the depth of the slit's foil in its disc, the height of the sensor above its board, and where the pupils sit inside the lenses. The drawing of the slit could not be opened, so the foil depth is an estimate from the product photo.
- **A second pair of eyes.** All the checks above were made by the same process that made the design. An independent review was started and was cut off before it returned any findings.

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
| The print list said "well under 150 g" | Adding up the part volumes | About 210 g at most |
| A crash in the build script went unnoticed, and the print list stayed stale | The CAD program reports success even when a script fails | The build now ends with `checks passed`, and that line is what counts |
| The core block STLs had open seams at the thread mouths | Loading them in a second program | The lead-in geometry changed, and the build now tests every mesh |
| The filter slot was only 0.3 mm wider than the filter, the port plug only 0.2 mm smaller than its hole, and the opening ahead of the filter clipped the beam slightly | Reading the fits against real tolerances | Slot 0.7 mm wider than the filter, plug 0.4 mm smaller than the port, opening widened to 12.2 mm and added to the optical model |
| Several statements in the documents were wrong: what the first spectrum looks like, the sign of the home angle, which parts change with the camera standoff height, how even the light is along the line | Reading each document against the model and the CAD | Corrected |

## 12. Risks and open questions

Ordered by how likely each is to matter.

| Risk | What would happen | What is in place |
|---|---|---|
| **Printed M12 × 0.5 threads do not come out usable** | The lenses do not screw in, or wobble | The fit coupon with three clearances, three versions of the core block, PTFE tape for small play, and as a last resort an M12 × 0.5 tap through the tight block |
| **The 25 mm lens's back focus is outside 7 to 12 mm** | The collimator cannot reach focus | Measure it first. If it is outside the range, change one number and rebuild: the block and the base change |
| **The signal is weak** | Noisy spectra, long scans | Halogen lamp with a reflector close to the scene, longer exposures, gain, adding pixels. A blazed glass grating would give two to three times more light |
| **The slit's foil sits deeper in its disc than estimated** | The focus positions shift | Any depth up to 1.7 mm is inside the focus travel. The face nearer the foil goes toward the objective |
| **Stray light from the zero order** | The dark parts of the spectrum look grey | Black print, black flocking or paint inside the camera's lens holder, black tape on the back of the camera board |
| **The lenses cannot hold focus over the whole range at once** | One end of the spectrum is softer than the other | Focus the collimator for the middle of the range. The slit image is 11 pixels wide, so a pixel or two of blur changes little |
| **The film grating is uneven or not flat** | A softer or dimmer spectrum | It is good enough to start with. The glass grating is the upgrade |
| **The camera board differs from its listing** | The camera plate does not fit | Check the hole spacing, board size and component height first. Only the camera plate changes |
| **The motor homes the wrong way round** | The mirror parks facing the wrong way | One setting, `dir_inv`, described in section 7 |
| **A long bridge sags** | A rough roof inside the slit slot, or a port that is slightly out of round | Neither surface locates anything. The port plug is made smaller than the port for this reason |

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
  results/             numbers (JSON) and figures from those three scripts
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
| Inside face of the scan chamber's end wall | −52.7 mm |
| Motor shaft | −39.2 mm, and 5.0 mm behind the axis |
| Centre of the mirror's face | −34.2 mm |
| Front of the objective, focused at infinity | −24.2 mm |
| Partition, the face toward the scan chamber | −19.6 mm |
| Core block | −16.6 to +16.0 mm |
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

The code is about 2400 lines of Python. All the numbers and pictures in the documents are written by those scripts, so they can be reproduced with the commands in the top-level [README](../README.md#changing-something).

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
| Keystone | A slight change in the size of the picture along the slit from one end of the spectrum to the other |
| Datum | A face that another part is positioned against |
| Heat-set insert | A small brass nut that is pressed into a printed hole with a soldering iron |
| Microstep | A fraction of one step of the stepper motor. Here 32 per step, 6400 per turn |
| Data cube | The result of a scan: a spectrum for every point of the picture |
