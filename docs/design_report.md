# Labframe-HSI design report

*Written on 2 December 2026, and revised eight times by 3 December: after the first round of an independent review, after each half of the second, and after each of five checks of the newest fixes, every one a check of the fixes that the one before it led to (section 10.3). A ninth revision followed on 5 December, when the first printed parts were on the bench: the core block now goes into the base with both lenses in it, the hall sensor needs no circuit board, and the controller is built on a breadboard (section 10.5). That evening and in the night that followed, the new assembly instructions were checked three times by independent readers: first their wiring and their mechanical steps, then the corrected guide as a builder reads it, and the corrected lines, and last the lines that this second check had changed. One more reader then went over the corrections of that third check, and on the morning of 6 December a last one went over the corrections of that fourth read. What they found was corrected in the pages and their pictures. No part changed. A tenth revision followed on 6 December, again from the bench: by hand, the hall sensor could not be glued in at the bottom of the scan chamber, so it moved onto a printed arm that is screwed to the motor plate (section 10.6). This report describes the design as it stands in this repository after the tenth revision: what was asked for, what was decided and why, how it was checked, and what is still open. The design was made and checked in software. The parts are being printed and put together, and no instrument is finished yet.*

## 1. Summary

Labframe-HSI is a small hyperspectral camera for the bench. It looks at one thin vertical line of the scene at a time and spreads the light from every point of that line into a spectrum from 507 to 961 nm. A mirror on a small stepper motor sweeps the line sideways, so a full scan is a picture 40° wide and 18° tall with a spectrum at every point. At 1 m that is about 730 mm by 320 mm: an SO-101 arm and the things around it.

It is built from nine printed parts and the lenses, filter, grating film, mirror, motor and controller of the previous build, with a USB camera that was already on hand as the sensor. It runs from a Windows PC over two USB cables. One part has to be bought: a 50 µm slit, $130.24.

![The instrument cut open at the height of the optical axis, seen from above, with its parts and walls named](../cad/renders/section_top.png)

*The instrument cut open at the height of the optical axis, seen from above, with its parts and walls named. Light enters through the scan window (top left), turns at the scan mirror, passes the objective, the slit, the collimator, the yellow filter and the grating, and is focused by the camera lens onto the sensor (right). Green is 517 nm, red is 740 nm, dark red is 951 nm.*

| | |
|---|---|
| Type | push-broom imaging spectrograph with a scan mirror |
| Wavelengths | 507 to 961 nm on the sensor, 0.36 nm per pixel |
| Spectral resolution | about 4 nm, set by the 50 µm slit. The lenses' own blur, which is not modelled, adds to it |
| One line of sight | 18.2° tall and 0.24° thick: 320 mm by 4.2 mm at 1 m |
| Full picture | 40° wide, 179 lines: about 730 mm by 320 mm at 1 m |
| Sensor | Arducam B0332 USB camera (OV9281, mono, global shutter, 1280 × 800) |
| Computer | a Windows PC, one USB cable to the camera and one to the mirror controller |
| Printed parts | nine, plus a small test coupon. About 176 cm³ if printed solid, so 220 g of filament at most |
| Size | 137 × 65 × 73 mm with the motor and camera on |
| Adjustments | five, each made once on the screen. Four are then locked. The objective's focus is set again only when the working distance changes |
| To buy | one slit, Thorlabs S50LK, $130.24, and a roll of PTFE thread tape if there is none in the house |

### Where it stands

| Step | State |
|---|---|
| Optical design, modelled in Optiland, for the 500 lines/mm film and for an optional 300 lines/mm glass grating | done |
| Printable parts, scripted in FreeCAD, with automatic clearance and mesh checks | done |
| Order list, print list, assembly, alignment and first-light instructions | done |
| Independent review in two rounds: first the geometry, the printability and the optics, then the fixes and the documents. Then five checks of the newest fixes, each of the fixes the one before it led to. Findings fixed | done: 204 findings, none a blocker. The last two checks found five and eight, all minor (section 10.3) |
| Changes asked for at the bench: the core block goes in with both lenses in it, the hall sensor has no board, the controller is on a breadboard. The new base and lid were checked by three independent readers, and the print files against a fresh build | done (section 10.5) |
| The new assembly instructions, checked three times by independent readers: first the hall sensor and the controller, and the mechanical steps. Then the corrected guide from its first page to its last, as a builder reads it, and the corrected lines against their sources. Last the lines that the second check had changed. After that two single readers, one after the other, each went over the corrections that the read before had led to | done: 25 points, then 34, then 28, then 15, then 9, none a blocker, none changes a part. All are corrected but seven: six need no change, and the labels inside the step pictures, which print small, were left as they are (section 10.5). The reading ends there, so no reader has seen the corrections for the last 9 |
| A change asked for from the bench: the hall sensor moves from its post in the base onto a printed arm that is screwed to the motor plate. Two small prints, the hall arm and a new motor plate. The base and the lid stay as printed | done: the parts, their checks in CAD and the assembly pages. A first print of the arm has been tried on its plate. No independent reader has checked the arm or its pages (section 10.6) |
| Printing and assembly | started |
| First light, calibration and scanning code | not started, and yours to write |

### What changed after the first prints

On 5 December the first printed parts were on the bench, and they showed what the screen had not. Section 10.5 has the details. In short:

- **The core block goes into the base with both lenses in it.** As drawn before, the objective passed through a round hole in the partition, so the block could not be lowered in with the lens screwed into it. The hole is now a slot, open to the top, and the lid has a key that closes the slot above the lens. Only the base and the lid changed. They belong together: print both from the same set of files.
- **The hall sensor needs no circuit board.** A bare sensor with three hand-soldered wires took the place of the old sensor on its board. The shelf for that board is gone, and with it the job of getting the old sensor out of the old housing. In the ninth revision the bare sensor lay in a pocket in the top of a small post in the base. Since the tenth it lies on a printed arm (the last point of this list).
- **The controller is built on a breadboard**, with the ESP32, the driver module and the firmware of the previous build. Nothing has to be sent out to be made.
- **The assembly page was written again**, with a picture for each step, a one-page overview and a checklist of what to have on the bench. It now has twelve steps: the lenses go into the block on the bench, and the controller has a step of its own.
- **Two independent readers then went through that page.** One read the hall sensor and the controller, the other the mechanical steps. They made 25 points. None stops the build and none changes a printed part, and all 25 are corrected in the pages and their pictures. Three matter at the bench. The driver module may carry one more pin between its two rows, which on a breadboard has to be bent clear. The hall sensor's bare legs get tape before a magnet comes near them with the sensor powered. And an old head that is still wired to the old controller board comes off it in a set order.
- **Two more readers then went through the corrected guide.** One read the PDF from its first page to its last as someone who builds the instrument, and the other checked the corrected lines against their sources. They made 34 points. None stops the build and none changes a printed part. Two faults were confirmed as major by second readers, and both concern a builder whose old scan head is still assembled. The lenses, the filter and the grating film are inside that head, so it has to be opened before step 1, while the rules for opening it safely stood only in the scan head step. And the magnet test could not work with the mirror clamp still on the old lid: the lid keeps the magnet 12 mm from a sensor that is in the base, and the page then blamed the magnet. Both are corrected, and so are the smaller points but four (section 10.5).
- **Then the lines that this second check had changed were read once more**, by two readers who had seen none of the earlier work. One took every changed line that touches hardware to its source in the previous build's files and to the model. The other followed the pointers, compared the checklist with the steps, looked at the PDF's pages and checked what this report says about the second check. They made 28 points, none a blocker, and none changes a printed part. One was confirmed as major by a second reader. The magnet test, as corrected, asked the builder to hold the mirror clamp by its hub over a sensor that is already in the base. There a finger does not fit beside the hub, and the page did not say which way the mirror has to point: turned toward the partition, its coated face comes within a millimetre of the objective. The step now names the pliers and the direction. Twenty-five points led to a change, and three need none.
- **One more reader then went over the corrections of that third check.** It placed the mirror clamp in the base as a solid, and it read each changed step once as a builder who acts on every sentence before reading the next. It made 15 points, none a blocker, and none changes a printed part. One was confirmed as major by a second reader. In the magnet test, the sentences that take a glued magnet out of the clamp stood before the two that say when to leave it alone. And nothing told the builder to move the clamp about over the sensor first: the magnet is hidden under the clamp's foot, and it switches the sensor only when it is nearly straight over it. The paragraph now begins with that, and its sentences stand in the order in which they are needed. All 15 points led to a change.
- **A last reader went over the corrections of that fourth read**, on the morning of 6 December. It placed the clamp in the base once more, and it read each changed step as three builders: one whose old scan head was never put together, one whose old head is wired up and on the arm, and one who has already opened it. It made 9 points, none a blocker, and none changes a printed part. One was confirmed as major by a second reader. A magnet that turns out to be in the wrong way up is glued back into a clamp that already carries the mirror, and the next step stood that clamp under a cup, where the fumes of the fresh glue can haze the mirror. The fourth reader had said so in a remark at the end of one of its points, and that remark had led to no change. The step now gives the glue a night in the open first. All 9 points led to a change. The reading of corrections ends with this one, so no reader has seen these last nine (section 10.4).
- **The hall sensor moved onto an arm that comes out with the scan head** (6 December, the tenth revision). With the printed base on the bench, the sensor could not be put on its post. The top of the post is at the bottom of the scan chamber, 37.5 mm below its rim, and no hand can seat a part 4 mm wide down there, check its height and glue it. The sensor now lies in the tray of a small printed arm. The arm hooks into the notch of the motor plate, one screw from above holds it, and it reaches down along the back wall to just under the foot of the mirror clamp. So the sensor is soldered, glued and tried on the bench, and the scan head goes into the base as one piece and comes out again with three screws. Two small parts are printed for it: the arm, and a motor plate with one more hole. The base and the lid stay as they are. The magnet now meets the sensor 99.4° before the working position, where it was 40°, so the controller is given a new number once. The arm was drawn twice on that day: the first print's trough for the three soldered joints was too narrow for joints made by hand. The parts are checked in the model. No independent reader has been through the arm or its pages (section 10.6).

Sections 10.3 and 11 and the appendices are the record of the review. They describe the design as it was reviewed: where they speak of the hall sensor's shelf and its board, of the hole in the partition, or of a numbered step of the assembly page, they mean that earlier state. Section 10.5 is the record of the ninth revision in the same way. Where it speaks of the hall sensor's post, of the hole for its wires, of the sensor in the base, or of holding the mirror clamp over it there, it means the design before the tenth revision.

### What changed since the first version

An independent review in two rounds followed the first version of this report, and then five checks, each of the fixes the one before it led to (section 10.3). They found 33, 29, 63, 21, 24, 21, 5 and 8 things: 204 in all, none rated a blocker. Seventeen stand as major. All are dealt with (Appendices D to I, and section 10.3 for the last thirteen). No reviewer has seen the corrections for the last eight. For a reader of an earlier version, these are the changes that matter:

- **Every printed part changed a little, except the camera plate and the stand-in slit disc.** The base and the core block changed once more in the first half of the second round, when the three cartridge files were also moved 0.03 mm down onto the bed. The base changed a third time in the second half, at the pocket for the hall sensor. The five checks since changed no part. Print only from the files as they are now.
- **One assembly step was wrong, and each round corrected it further.** The hall sensor and its board do not come out of the old housing as one piece: the sensor has to be unsoldered, or the old wall cut away. The step now has a picture, a stop for the sensor and a height check before any glue goes on. The second look caught a tip for unsoldering that would have shorted the sensor's 5 V supply. The step now starts by unplugging the sensor, and its three lines are tested for a short before it is plugged in again (section 7). The ninth revision did away with this step: the sensor is now a fresh bare part, and the one in the old housing stays there.
- **Two stated ranges got narrower.** The 25 mm lens's back focus has to be about 8 to 11 mm, not 7 to 12, and the depth of the slit's foil in its disc 0 to 1.25 mm, not up to 1.7. A caliper reading of the back focus between 8.5 and 10.5 mm means print as it is.
- **The picture is sharp from 0.65 m to 2.2 m** when the objective is focused at 1 m, not "from 0.5 m to the far wall".
- **The clean part of the spectrum ends near 970 nm, not 990 nm, and where exactly depends on the filter** (second round). The yellow filter's edge is a slope, not a wall, so a little second-order light arrives earlier than the first version said. With a filter whose edge is at exactly 495 nm the limit is 970 nm, 9 nm beyond the red end of the sensor. The edge of an individual filter may sit 6 nm either side, which puts the limit anywhere from 958 to 982 nm. The rule is therefore: do not use columns beyond 958 nm. In a build that comes out as drawn those are the last 10 columns or so, of 1280 (section 5.6).
- **The scan chamber is not a mirror image of the old head**, as earlier versions said. It is the same hand, so nothing in the geometry asks for the motor's direction to change. The direction is still worth checking on the first run, because the firmware has so far only run against a simulated rig (section 7).
- **The mirror instructions were rewritten around what the controller really answers** (second half of the second round). `HOME` answers `OK HOME` at once and then takes from 3 to about 25 seconds, with several `EV HALL` lines before `EV HOMED` or `EV HOME_FAILED`. `ENABLE` and then `HOME` are needed after every power-up. A controller that has never driven this motor needs its current turned down before the motor is plugged in at all, and the motor must never be plugged or unplugged while the 12 V is on. The last check put these steps into a safe order (section 7).
- **A scan takes about twice as long as first said.** The camera runs freely, so the frame under way while the mirror moved is thrown away: about 40 seconds for a full scan at 100 ms per line, not 20 (section 5.8).
- **The headline optical numbers hold.** 507 to 961 nm, 0.36 nm per pixel. The resolution the slit sets is 4.0 nm. The smile is 4.1 to 8.6 pixels, now given for the very ends of the range (4.2 to 8.4 was 10 nm inside each end). The lenses' own blur is not modelled and will add to the 4.0 nm.

### What to do next

1. **Measure two things** with calipers, ten minutes ([measure_first.md](measure_first.md)): the back focus and the thread of the 25 mm lens, and the camera board. The back focus is the likeliest to force a reprint.
2. **Order the slit** ([bom.md](bom.md)). A printed stand-in made with two blade pieces lets you assemble and try everything while it ships.
3. **Print the fit coupon** and pick the lens thread that fits your printer ([PRINT_LIST.md](../cad/PRINT_LIST.md)).
4. **Print the rest, assemble, and go for first light** ([assembly.md](assembly.md), [first_light.md](first_light.md)).

### What to watch

Four things are more likely than the rest to need attention. Section 12 says what is in place for each.

- **The printed lens threads.** M12 × 0.5 is a fine thread for a printer. The coupon and three versions of the core block are there for that reason.
- **The light level.** A spectrograph is dim by nature and this camera sends 8-bit video. Expect exposures of 30 to 200 ms per line with a halogen lamp close to the scene.
- **The controller's first power-up.** It is not known here whether the old controller has ever driven the motor. If it has not, its current has to be turned down before the motor is plugged in (section 7).
- **Anything only a real print can show.** The checks in section 10 are all on the computer.

## 2. What was asked for, and how the design answers it

| Asked for | How the design answers it |
|---|---|
| A very simple, reliable hyperspectral camera to get working in the most basic way | One fixed spectrograph with no moving part except the scan mirror. Two lenses and the slit in one printed block, and the third lens in the camera's own holder. No field lens and no separate aperture stop. Five adjustments in total |
| 3D-printable, easy to assemble, parts that fit together well, with well-defined mating surfaces | Fourteen rules for the printed parts (section 6.1). Every part seats on named faces. The parts that must line up share one bore. Screws go into brass inserts. Nothing needs supports. A fit coupon comes first |
| It sits in the lab frame and views the robot and its surroundings. It does not ride on the arm | A bench instrument with slotted ears for a 25 mm or 1 inch hole grid and a pocket for a tripod nut. The scan mirror gives a 40° by 18° picture, sized for a scene about 1 m away |
| Look at the previous build's parts and reuse what fits. Buy cheap new parts if there is a good case | Every optical and electronic part is reused. One part is bought, the slit, and section 8 makes the case for it |
| Use Optiland and FreeCAD, or whatever is installed | The optics are an Optiland model and the parts are FreeCAD scripts. Both read one file of dimensions, `parameters.py` |
| Go step by step, understand it, and write the basic code yourself | There is no acquisition software in the repository. [how_it_works.md](how_it_works.md) explains each part with the few formulas behind it, and [first_light.md](first_light.md) lists the pieces of code to write, in order |
| Run it from the Windows PC over USB, without the Jetson | The sensor is a plain USB camera. The mirror controller is the ESP32 board of the previous build, which already talks plain text over USB |
| A very organized repository with good, up-to-date READMEs | One README per folder (the one in `docs/` lists the pages in reading order), one document per step, and a print list that the build script writes itself so it cannot go out of date |
| The long-term aim (finding objects and their materials in real time) is context only | Nothing is designed around it and nothing works toward it |

## 3. Where it started: the previous build

The [previous build](https://github.com/CoraBeanz/linescan-hyperspectral-splatting) was a spectrograph head carried by the SO-101 arm, with a Raspberry Pi camera sensor read by a Jetson Nano, and a large amount of software on top: calibration, ROS 2 nodes and a renderer. Its parts list, CAD notes, optical model and firmware were read first, to find out what is on hand and what can be kept.

Kept unchanged: the three M12 lenses, the long-pass filter, the grating film, the scan mirror with its motor, clamp and magnet, the controller's circuit with its firmware, and the inserts and screws. The hall sensor is a spare of the same type.

Changed, and why:

| Previous build | This design | Why |
|---|---|---|
| The objective, the slit and the grating each sat on their own plate, and each plate slid into its own slots in the housing | Objective, slit and collimator sit in one printed block, on one bore | Every sliding fit has play, and the parts that most need to line up were on different plates. This is the likely source of the "shaky tolerances" |
| Slit made of two pieces of snap-off knife blade set with a feeler gauge | A made 50 µm slit in a 1 inch disc | Even width along its whole length, and a disc is easy to seat |
| A field lens right behind the slit | No field lens | With the 12 mm lens as the objective the light already leaves near the axis (section 5.2) |
| A washer with a 4 mm hole in front of the objective as the aperture stop | The camera lens's own opening is the stop | One part less, and a small pupil mismatch costs little |
| Raspberry Pi camera sensor on a ribbon cable to a Jetson Nano | Mono, global-shutter USB camera on the PC | Your preference, and a mono sensor suits a spectrograph better than a colour one |
| The head rides on the arm's wrist | The instrument sits on the bench | Asked for. It also removes the weight limit, so walls can be thick and stiff |
| The scan mirror sits in the head's lid | The same mirror, clamp and motor sit in a chamber of the new base | Reused whole, so the firmware works as it is. One of its settings gets a new value, because the hall sensor sits further round the magnet's circle (section 7) |
| The hall sensor is soldered to a small breakout board, through the wall of the housing | A bare sensor with three wires soldered to its legs, glued into a pocket in a printed arm that is screwed to the motor plate | No board has to be made, nothing has to be unsoldered from the old head, and the sensor is glued and tried on the bench |
| The controller sits on a circuit board of its own | The same circuit on a breadboard | No board has to be ordered. The old manual allows it, and the firmware cannot tell the difference |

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
| With the first prints in hand: the block cannot be put in with the lens screwed into it, because the cutout for the lens does not go all the way up | The hole in the partition became a slot, open to the top, and the lid got a key that closes it. The lenses now go into the block on the bench (section 10.5) |
| Nothing should have to be sent out to be made: a sensor made by hand, or one bought ready | The hall sensor is a bare part with three hand-soldered wires and no board, and the controller is built on a breadboard (section 7) |
| With the printed base in hand: where the hall sensor sits, it is all but impossible to glue it in. Could its module come out and go back in with screws? Or could the camera do the homing, so that the sensor is not needed? | The sensor moved onto a printed arm that is screwed to the motor plate. It is made up on the bench and comes out with the scan head (section 10.6). Homing with the camera works with the firmware as it is and is described as an option. It is not clearly better, so the sensor stays (sections 7 and 10.6) |

## 5. Optical design

### 5.1 The layout

![Top view of the light path from the optical model](../optics/results/layout_500.png)

*The light path from the optical model. Scene light comes from the left. Three colours are drawn from one point of the slit.*

A push-broom spectrograph was chosen because it is the simplest layout that gives a full spectrum for every point, and every optical part for it was already on hand. In the order the light meets them:

1. **Scan mirror**, at 45° in front of the first lens. Turning it swings the view by twice the angle.
2. **Objective**, the 12 mm lens. It forms an image of the scene on the slit.
3. **Slit**, 50 µm wide. It lets through one line of that image. Its width sets the thickness of the line of sight (0.24°) and the spectral resolution (4 nm).
4. **Collimator**, the 25 mm lens, one focal length behind the slit. Light from each point of the slit leaves it as a parallel beam.
5. **Long-pass filter**, yellow glass with its edge at 495 nm. It keeps nearly all of the grating's second-order spectrum off the sensor (section 5.6).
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

[`optics/model.py`](../optics/model.py) builds the instrument in Optiland and traces rays through it. The three lenses have no published prescriptions, so each one is modelled as a perfect thin lens with the right focal length and with its pupil in the right place. Every real opening is in the model as an aperture: the collimator's 12.5 mm aperture, the opening in the grating wall, the filter, the hole between filter and grating, the cartridge and the camera lens's pupil. Three more openings are left out because the beam clears them: the field mask in front of the slit (by 0.7 mm along the slit and 1.2 mm across it), the bore behind the slit (by 1.4 mm) and the hole in the grating wall behind the cartridge (by 1.0 mm). [`optics/margins.py`](../optics/margins.py) follows the beam through all three and writes those clearances.

This is enough to answer what the design depends on: which wavelength lands where, how much spectral lines curve, how much light gets through from each point of the slit, and how big the beam is on every part. It does not predict lens blur. Section 12 comes back to that.

The model reads every dimension from [`parameters.py`](../parameters.py), the same file the CAD reads. Its numbers are tagged with where they came from. There are 151 tags: 76 design choices, 46 from vendor drawings, listings and data sheets, 17 taken from the previous build's CAD and firmware, 6 measured, and 6 estimates. The estimates are the ones to watch, and section 10.4 names them.

### 5.4 Results

All from [`optics/results/summary_500.json`](../optics/results/summary_500.json) and [`summary_300.json`](../optics/results/summary_300.json), which `model.py` writes.

| | 500 lines/mm film (default) | 300 lines/mm glass (option) |
|---|---|---|
| Camera arm angle | 21.72° | 13.00° |
| Wavelengths on the sensor | 507 to 961 nm | 348 to 1141 nm |
| Usable without order overlap, with a filter whose edge is at exactly 495 nm | 507 to 961 nm | 495 to 970 nm |
| Red limit to keep to with any filter (section 5.6) | 958 nm | 958 nm |
| nm per pixel | 0.357 | 0.625 |
| Spread on the sensor | 8.4 µm per nm | 4.8 µm per nm |
| Slit image on the sensor | 33 to 36 µm, 11 to 12 pixels | 32 to 33 µm, 11 pixels |
| Spectral resolution | 4.0 nm | 6.7 nm |
| Smile at the ends of the slit | 4.1 to 8.6 pixels | 2.3 to 4.7 pixels |
| Keystone at the ends of the slit | 3.1 pixels | 1.2 pixels |
| Field along the slit | 18.2° (320 mm at 1 m) | the same |
| Line thickness | 4.2 mrad, 0.24° (4.2 mm at 1 m) | the same |
| Slit length in use | 3.85 mm of the 10 mm | the same |
| Cone accepted at the slit | f/3.2 | the same |
| Zero order lands | 6.2 mm from the sensor centre | 3.6 mm from the sensor centre |

The smile and the keystone are given for the very ends of the usable range: 507 and 961 nm for the film, and 495 and 970 nm for the 300 lines/mm grating, whose sensor reaches beyond both. The plot below stops 10 nm inside each end, where the smile is 4.2 to 8.4 pixels. Beyond 970 nm the sensor of the 300 lines/mm version also receives second-order light, and with a filter at the low end of its tolerance from 958 nm (section 5.6).

![Wavelength against pixel column, and the curve of a spectral line](../optics/results/spectrum_map_500.png)

*Left: wavelength against pixel column. It is close to a straight line, and a cubic fit to it is good to 0.02 nm. Right: smile, the curve of a spectral line from the bottom row to the top row.*

Two small distortions are built into any simple spectrograph. **Smile**: a spectral line is slightly curved, so its ends sit 4 to 9 pixels (1.5 to 3 nm) away from its middle. **Keystone**: the picture of the slit is very slightly longer at both ends of the spectrum than in the middle of it, by about 3 pixels at each end of the line. Both are fixed properties of the layout. They are measured once with a lamp and corrected in software.

The pixels sample the spectrum 11 times finer than the slit resolves it. That is deliberate: neighbouring pixels can be added together to cut noise without losing detail. What the instrument really resolves is about 110 bands of 4 nm, about 80 points along the line, and 179 lines across the scan.

### 5.5 Light along the line, and how sure that is

The beam was sized to just fill the largest parts on hand, the 12.5 mm filter and collimator. At the corners of the picture (the ends of the line at the ends of the spectrum) the full beam is up to 0.7 mm larger in radius than the collimator's aperture and about 0.5 mm larger than the holes in the grating wall. The light outside those openings is lost: about 5% at the far-red corners, and under 2% everywhere else. In the middle of the line and in the middle of the spectrum nothing is clipped.

That result depends on where the pupils and apertures sit inside the three lenses, which are estimates. The model was re-run with other values to see how much it matters:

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

So the objective has room to spare up to about 12°. The camera lens's pupil and the collimator's aperture cost more light in the corners of the picture the deeper they sit in their lenses: up to 14% in the worst case tried. It is a smooth fall-off in every case, and dividing by a white reference removes it. [`optics/pupil_sensitivity.py`](../optics/pupil_sensitivity.py) writes these cases and one more (the camera lens's pupil at 6.5 mm).

### 5.6 The orders that are not wanted

A grating makes more than one spectrum.

- **Second order.** Second-order light of wavelength λ lands where first-order light of 2λ lands. The yellow filter is there to stop it, but its edge is a slope, not a wall. Through its 3 mm of glass, a filter whose edge sits at exactly 495 nm passes about half the light there, 20% at 490 nm, about 5% at 485 nm and 0.4% at 481 nm ([SCHOTT's data sheet for GG495](https://media.schott.com/api/public/content/5af03aa625f84f09ab2c9e82fb434127), with the two surface reflections counted in, and read between its points on the double logarithm of the transmission, the way glass makers do it). Second-order light therefore creeps in from about 970 nm upward: about 1.5% of the signal at 970 nm, about 9% at 980 nm, and more beyond. The sensor ends at 961 nm, where it is about 0.1%, so with that filter and a build as drawn the whole range is clean. The margin is 9 nm, which is 0.08 mm on the sensor, about 25 columns. Two things can use it up. One is a build whose spectrum has come out shifted toward the red by more than 9 nm (section 5.9). The other is the filter itself: the edge of an individual filter may sit up to 6 nm either side of 495 nm, and the limit moves by twice that, so it lies anywhere from 958 to 982 nm. With a filter at the low end, even a build that comes out exactly as drawn has about 2% second-order light in its last 10 columns. The rule that holds for any filter within its tolerance: do not use columns that the wavelength calibration places beyond 958 nm. [`optics/margins.py`](../optics/margins.py) writes these figures. The strengths are rough, good to a factor of a few: they assume a halogen lamp, the sensor curve of the light estimate, and a film half as efficient in second order as in first. There is also a direct check, on the [first-light page](first_light.md#e-what-to-write-yourself): a white LED lamp gives out almost no infrared, so whatever shows beyond about 800 nm in a frame lit by one is second-order or stray light.
- **Zero order.** Light the grating does not bend enters the camera lens 21.7° off its axis and lands 6.2 mm from the sensor's centre. The sensor reaches only 1.9 mm from its centre, so the zero order misses it and ends on the inside of the camera's lens holder. Some of it will scatter. If the dark parts of the spectrum look grey, this is the first suspect, and [design_notes.md](design_notes.md#stray-light) says what to do.

### 5.7 The scan mirror and its window

The mirror, its clamp and the motor are those of the previous build. The mirror's face is 7.1 mm from the motor shaft, so the beam walks across the mirror as it turns: up to 1.4 mm from the middle, 2.6 mm from end to end. [`optics/scan_geometry.py`](../optics/scan_geometry.py) follows the full beam, for every point of the slit, over the whole ±20° scan. The beam stays at least 3.4 mm inside the mirror's edge and 1.4 mm inside the window. The script stops with an error if either margin goes negative.

The line of sight is vertical and stays vertical and straight at every scan angle, because the mirror turns about a vertical shaft.

| | |
|---|---|
| One microstep of the motor (32 microsteps per step) | the view swings 0.1125° |
| One line of the picture | 2 microsteps, 0.225°, just under the 0.24° thickness of the line |
| Full scan, ±20° of view | 179 lines: every second position from −178 to +178 |
| From the hall sensor to the middle of the scan | 1767 microsteps, which is 99.4° of the mirror. The firmware's own value is 711, so the controller is given the new one once (section 7) |

![Scan chamber from above with the beam at three scan angles](../optics/results/scan_geometry.png)

*The scan chamber from above, with the mirror and the beam at both ends and the middle of the scan.*

### 5.8 Light level

[`optics/light_budget.py`](../optics/light_budget.py) estimates the signal from named assumptions: a bare 50 W halogen bulb 0.5 m from a matte surface of 50% reflectance, a 30 ms exposure, the film grating at 20% efficiency, and 10% of the light surviving the whole path.

| Wavelength | Electrons per pixel | Per resolved element (11 × 10 pixels) | Best possible signal to noise per element |
|---|---|---|---|
| 520 nm | 11 | 1300 | 36 |
| 600 nm | 24 | 2800 | 53 |
| 700 nm | 32 | 3700 | 61 |
| 800 nm | 25 | 2900 | 54 |
| 900 nm | 12 | 1400 | 38 |
| 950 nm | 8 | 940 | 31 |

This is good to a factor of two or three, no better. The sensor's sensitivity curve and the film's efficiency are guesses. The last column is the square root of the electron count, which is the limit set by the light itself. The camera's read noise and its 8-bit output are not in it, so the real figure is lower, most of all where the signal is small. What it means in practice: use a halogen lamp close to the scene, with a reflector if possible (about four times more light than a bare bulb), expect 30 to 200 ms per line, use the camera's gain, and add pixels together. At 100 ms per line a full scan takes about 40 seconds, not the 20 that 179 exposures add up to: the camera runs freely, so the frame that was on its way while the mirror moved is thrown away and the next one kept (section 7). If two frames have to be thrown away it is about a minute. Halogen is the right lamp because its spectrum is smooth and reaches into the infrared. White LEDs stop at about 700 nm.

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
| 25 mm lens back focus different from 9 mm | Works from about 8 to 11 mm. At 7 mm the lens reaches the end of the thread and its shoulder meets the block, and at 12 mm its front meets the grating wall. A thread on the lens shorter than 9.0 mm takes as much off the inward travel | Collimator focus travel: 2 mm inward, 3 mm outward |
| Slit foil depth in its disc | Any depth from 0 to 1.25 mm works, which is every depth it can have if the face nearer the foil points at the objective | Objective and collimator focus |
| Scan mirror height on the shaft, 1 mm | Nothing: 4 mm of spare mirror above and below the beam | |

The pattern is that position errors of printed parts only shift the spectrum, and the wavelength calibration absorbs a shift. Nothing printed has to be accurate to better than a few tenths of a millimetre. The two things that do need care, focus and rotation, are adjustments made on the screen.

The first three rows add up if they happen to push the same way, and that matters at one place only: the 9 nm between the red edge of the sensor and the first second-order light (section 5.6). Either of the first two rows alone can use that up, and the third nearly (8 nm). So can a camera lens whose focal length is 4% short, or a film that is 1% coarser than 500 lines/mm. The filter's own tolerance can use it up as well (section 5.6). The cure is the rule of section 5.6, not a tighter print: columns beyond 958 nm are left out. A shift toward the red only loses columns, about 3 more for every nm of shift, and nothing is gained at the blue end in exchange.

The back focus and the foil depth share the collimator's travel. The collimator has to move by (back focus − 9 mm) + (foil depth − 0.6 mm), and that sum has to stay between −1.7 and +2.7 mm to leave a little room for finding focus. The objective follows the foil depth alone. At the deepest foil it still has 0.95 mm of travel in hand, more than the 0.6 mm that the tolerances on its own drawing can add up to.

What matters more than accuracy is that nothing moves afterwards. A collimator that shifts 0.1 mm in a loose thread moves the spectrum by 8 nm. That is why each lens gets a turn of PTFE tape, and why the wavelength calibration should be repeated whenever a lens has been turned or the instrument has been taken apart.

## 6. Mechanical design

![Exploded view with every part named](../cad/renders/exploded.png)

*Every part, pulled apart. The printed parts are grey (base and lid), orange (core block and hall arm), blue (slit clamp, camera plate, motor plate, port plug) and light green (grating cartridge). The red mirror clamp, the pale blue mirror, the yellow filter, the dark green camera board and the black and dark grey parts are reused or bought.*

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
10. **Screws that get undone go into brass inserts**, not into plastic. One goes into a nut: the screw of the hall arm, whose nut sits in a pocket under the motor plate.
11. **The checks are automatic.** The build fails if any two parts overlap, if the mirror cannot make a full turn, if the hall arm cannot be slid onto the motor plate, if the scan head or the core block with its two lenses cannot be lowered into place, or if an STL is not one closed surface. It writes no part file unless every check passes.
12. **The core block goes in whole.** Both lenses, the slit and its clamp are put into the block on the bench, where they are easy to reach, and the block is then lowered onto its pad. The head of the objective comes down a slot in the partition, and a key on the lid closes the slot above it. With the lid and the scan head off, the block comes out again the same way, and its lenses keep their focus.
13. **Nothing is sent out to be made.** The hall sensor is a bare part with three hand-soldered wires, glued into a pocket in a printed arm, and the controller is built on a breadboard.
14. **Nothing is glued or soldered inside the base.** The hall sensor is glued to its arm and tried on the bench, the arm is screwed to the motor plate, and the scan head goes into the base as one piece. Up to the ninth revision the sensor was to be glued onto a post at the bottom of the scan chamber, where no hand can work (section 10.6).

### 6.2 The parts

| Part | What it does | Seats on |
|---|---|---|
| **Base** | One print that carries everything: scan chamber, partition, pad for the core block, grating wall, camera wall, lens rest, mounting ears | The table (two slotted ears) or a tripod (a pocket for a 1/4"-20 nut) |
| **Core block** | Holds the objective, the slit and the collimator on one bore. Printed at 0.1 mm layers, like the fit coupon | The pad, the front wall and the partition |
| **Slit clamp** | A toe clamp with a 45° nose. One screw pushes the slit disc down onto two ramps and forward onto its seat | The top of the core block |
| **Camera plate** | Carries the USB camera board. Turns ±4.5° and floats ±0.5 mm before it is clamped | The outside of the camera wall |
| **Grating cartridge** | A tile that holds the grating film (or a glass grating) and drops into a slot | The slot in the grating wall |
| **Motor plate** | Carries the motor with the mirror on its shaft, and closes the top of the scan chamber | Three posts in the scan chamber |
| **Hall arm** | Carries the hall sensor under the foot of the mirror clamp. The sensor is glued into it on the bench, and the scan head goes into the base as one piece | The top of the motor plate and one corner of the notch in its back edge. One M3 screw from above holds it |
| **Lid** | Closes the spectrograph, holds the filter and the cartridge down, blocks light over the grating wall, and closes the slot in the partition above the objective with its key | The rim of the base |
| **Port plug** | Closes the straight-ahead port once the mirror is in | The port |
| **Fit coupon** | Three lens threads at different clearances, to find the one your printer needs | Printed first, not part of the instrument |

Optional prints: the core block with a tighter and a looser thread, a disc that makes a stand-in slit from two blade pieces, two cartridges for glass gratings, and a base and lid for a 300 lines/mm grating.

![The instrument with the lid off, seen from the back](../cad/renders/assembly_open.png)

*The assembled instrument with the lid off, seen from the back. Left to right: the motor on its plate over the scan chamber, with the top of the hall arm and its three wires behind it, the core block with the slit clamp on top, the collimator, the grating cartridge in its slot, and the camera board on its plate.*

### 6.3 The core block

![The core block cut along the optical axis](../cad/renders/core_block_section.png)

*The core block cut along the optical axis. The objective is on the left, the slit disc in the middle with its clamp above, the collimator on the right.*

The block is 32.1 mm long, 34 mm wide and 32 mm tall. From front to rear it has the objective thread, a thin wall with a small rectangular window (the field mask, 3.0 by 5.6 mm, which keeps the unused part of the objective's image out of the spectrograph), the slot for the slit disc, a plain 9 mm bore, and the collimator thread.

**The slit seat.** The disc drops into its slot from the top. The slot's wall on the objective side is the seat. Two 45° ramps low on the opposite wall and the 45° nose of the clamp touch the disc's rear edge at three points, and push it forward onto the seat and toward the centre at once. The nose stands 0.6 mm clear of the slot's rear wall, whose top edge is the underside of a bridge. Before the clamp is tightened the disc can still be turned by a fingertip, which is how the slit is set upright.

**The threads.** Both M12 × 0.5 threads are modelled as real helical threads and print standing upright, with the block's front face on the bed. A clearance is added to the thread diameter: 0.30 mm by default, 0.20 and 0.40 mm in the two alternative blocks. One turn of PTFE tape on each lens takes up the remaining play and holds the focus.

**How it prints without supports.** With the bore upright, the slot is a cavity whose roof has to bridge 27 mm, and that roof has the 9 mm bore through its middle. A hole in the middle of a bridge normally prints badly. The roof is therefore drawn in two steps: the first layers bridge straight across on both sides of the bore, the next layers bridge the short way between them, and only then does the round bore start. The thin wall with the field mask is made the same way. The seat, which matters, is the floor of the cavity and prints on solid plastic.

### 6.4 The base

The base is one print, 131 × 65 × 51 mm, with a 3 mm floor and 3 mm walls. The optical axis is 24 mm above the floor. Its compartments, from the mirror end:

- **Scan chamber.** The mirror turns here. A 24 by 22 mm window in the front wall is where the instrument looks out. A round port in the end wall lets the instrument look straight out, without the mirror, during alignment, and is plugged afterwards. Three posts carry the motor plate, which closes the chamber at the top. The hall sensor hangs into the chamber from that plate, on the hall arm (below). A small post low in the chamber, with a pocket in its top, and a 4.5 mm hole low in the back wall are left from the ninth revision, when the sensor sat on that post and its wires left through that hole. Neither is used. They are kept so that a base printed before stays good: the foot of the mirror clamp passes 1.0 mm over the post, and the hole gets a piece of dark tape from outside.
- **Partition.** The wall between the scan chamber and the spectrograph. The core block's front face seats against it. It has a slot for the objective, 16.4 mm wide, round at the bottom and open to the top, so that the block is lowered in with the objective already in it: the head of the lens has 0.7 mm of room on each side. Up to the top of the block, the block's own front face closes the slot from behind. Above the lens the lid's key closes it: a tongue in the slot, and behind the partition a skirt that is wider than the slot (section 10.5).
- **Pad.** A raised platform that the core block sits on, with two inserts for its hold-down screws and a pocket for a tripod nut. The screws pass through 3.8 mm holes in the block, and their heads sit in 6.6 mm counterbores. That lets the block settle 0.4 mm either way, so the three seat faces place it and the screws do not. The counterbores leave 1.2 mm of plastic between each of them and the side of the block, and a lip 0.4 mm thick where that wall meets the chamfer of the top edge. These are the thinnest walls of the block.
- **Grating wall.** A thick cross wall with two slots in its top. The filter drops into the narrow one and the grating cartridge into the wide one. The wall closes off the camera compartment, so the only way through is the hole on the axis.
- **Camera wall.** The end wall, printed at 21.7° to the axis. A ring inside the base, the lens rest, holds the front of the camera lens. The camera plate clamps to the outside of the wall with two screws. On the 500 lines/mm base the post for one of their inserts shows on the outside of the front wall, as a rib that stands 2.2 mm proud from the floor up to just above the axis.
- **Posts and ears.** Three posts carry the motor plate and three more carry the lid. Every insert, in a post or in a wall, has at least 1.6 mm of plastic around it. Two ears at the foot of the back wall, 20 mm wide with 6.6 mm slots 50 mm apart, take M6 or 1/4 inch screws with washers up to 16 mm across.

**The hall arm.** The hall sensor does not sit in the base. It hangs into the scan chamber from the motor plate, on a small print of its own. A flange lies on top of the plate, held by one M3 × 8 from above in a nut under the plate. A web sits in the notch of the plate's back edge and runs down along the back wall, with 0.6 mm to spare. A tray at the foot of the web reaches forward under the path of the magnet. Above the flange the web goes on as a short tower with a cap, which ends 6 mm above the rim of the base. Two faces of the notch and the top of the plate decide where the arm sits, and the screw only holds it there. The sensor lies printed face up in a pocket at the tip of the tray, against the pocket's closed end. That end places the sensor along the magnet's path, so it has no allowance. The sensor's face is 0.2 mm below the top of the tray and 1.7 mm from the magnet, and the foot of the mirror clamp passes 1.5 mm over the tray. The three legs stay straight. Behind the pocket their three sleeved joints lie side by side in a trough 8.1 mm wide and 2.8 mm deep. The wires leave through an opening at the foot of the web and run up a groove in its back, and a cable tie round the tower holds them, so that a pull on the wires never reaches the sensor. Section 10.6 says why the sensor is there and no longer on a post in the base, and [cad/README.md](../cad/README.md#details-worth-knowing) has every dimension.

![The hall sensor on its arm: the tray with the sensor, and the arm seen from the front and from the back](../cad/renders/hall_sensor.png)

*The hall arm. Left: its tray, with the sensor in its pocket and the three sleeved joints in the trough. Right: the whole arm from the front and from the back.*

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

Eleven M3 and four M2 heat-set inserts, twelve M3 × 8 screws, one M3 nut, two M3 washers and eight M2 × 5 screws. One more insert of each size goes into the fit coupon, for practice. The full table with where each one goes is in [bom.md](bom.md#fasteners). The previous build used fewer M3 inserts and screws than this one, so stock is worth a look.

### 6.7 Two grating versions

The camera wall's angle depends on the grating. `base.stl` and `lid.stl` are for the 500 lines/mm film. `base_300.stl` and `lid_300.stl` are for a 300 lines/mm grating, at 13.0°. Every other part is the same for both, and both versions are built and checked.

## 7. Scan mirror and controller

The motor, mirror clamp, mirror and magnet are those of the previous build, unchanged, and so are the controller's circuit (an ESP32 with a TMC2209 driver module, and a 12 V supply) and its firmware. The controller is built on a breadboard, which the previous build's manual also describes, so no board has to be ordered. The previous build's own controller board works as well ([assembly.md, section 9](assembly.md#9-controller-on-a-breadboard)). The hall sensor is a bare A3144 of the same type as before, with three wires soldered to its legs (below). The firmware talks plain text over the ESP32's USB serial port, so a PC can drive it just as the Jetson was meant to. According to the previous repository it has so far only been run against a simulated rig, not on the real motor, and the same page says that the rig had not been built yet. Whether the old scan head was ever put together, and whether its controller has ever driven the motor, is therefore not known here. The pages cover both cases.

The essentials, read from the firmware's source and its protocol description in the previous repository, and from runs of the firmware's own code against its simulated rig:

- 921600 baud. DTR and RTS must stay released when the port is opened, or the board resets. In Python that means an empty `serial.Serial()` whose `dtr` and `rts` are set to `False` before `open()` is called.
- One command per line: `ENABLE`, `HOME`, `MOVE pos=<n>`, `STATUS`, `DISABLE`. Every command gets one reply at once, a line that starts with `OK` or `ERR`. What happens later arrives as lines of its own that start with `EV`. Settings are listed with `CFG`, changed with `CFG key=value` and stored with `SAVE`.
- `ENABLE` and then `HOME` are needed after every power-up, reset or `DISABLE`. Before `ENABLE`, both `HOME` and `MOVE` are refused. Before a `HOME` that succeeded, positions are counted from wherever the mirror happened to stand.
- `HOME` answers `OK HOME` at once and then searches for the magnet with the hall sensor, which takes from 3 to about 25 seconds, depending on how wide a stretch of the turn the sensor sees the magnet over. Several `EV HALL` lines come first. The end is `EV HOMED`, or `EV HOME_FAILED` with a reason, and a program has to read until one of the two. `MOVE` works the same way: `OK MOVE` at once, and `EV MOVED` when the mirror has arrived and come to rest, a few milliseconds later for one scan step.
- Positions are in microsteps at 32 microsteps per step. One microstep swings the view by 0.1125°.
- `HOME` gives the middle of the hall sensor's window the number that the setting `home_pos` holds, and parks at position 0. The firmware's own `home_pos` is −711, for a sensor that the magnet meets 40° before the working position. On the hall arm the magnet meets the sensor 99.4° before it, so the controller is given `CFG home_pos=-1767` and `SAVE` once (below). Position 0 is then the mirror at 45°, looking straight out of the scan window, give or take a few degrees until the view has been centred.
- The scan runs from −178 to +178, well inside the firmware's default limits of ±3200.
- The camera runs freely and takes no trigger. After each move, the frame that was on its way is thrown away and the next one kept.
- `DISABLE` cuts the motor current at once and so stops the mirror at any moment. While `HOME` runs, `MOVE`, a second `HOME`, `SAVE` and changes of settings are refused as busy, and `STATUS` still answers.
- When the mirror has stood still for 0.44 s, the firmware eases the motor current down to half. Its own `SCAN` command keeps the full current between lines. A scan made of single moves does not, unless the setting `ihold` is raised to 100 for the scan ([first_light.md](first_light.md#d4-numbers-for-this-instrument), part D4).

**Before the first power-up.** This applies if the controller has never driven this motor, or if that is not known. The driver module leaves the factory set for over four times the current this motor takes, so the current is turned down before the motor is connected to the controller for the first time. With the motor unconnected, the USB cable in and the 12 V on, the module's potentiometer is turned until the voltage on it, VREF, reads about 0.28 V. The meter's other probe goes to a ground point away from the driver module, the breadboard's ground rail or pin 3 of J5 on the controller board, because the module's own ground pin sits right beside its 12 V pin. Only then is the motor connected, with the 12 V off. The motor must never be connected or disconnected while the 12 V is on, because the voltage spike can kill the driver. On a breadboard that includes a motor lead that slips out of its hole. After the 12 V is switched off the supply has to drain first: ten seconds on a breadboard, which has no light to show it, and on the controller board until the green MOTOR PWR LED is dark. These steps come from the old `firmware/README.md` and the old manual. [Part D1 of first_light.md](first_light.md#d1-before-the-first-power-up) gives them in one order, which is the old manual's and not the old README's, with flashing, the check of the driver's EN pin and the first commands, and part D2 says what Windows needs.

**The hall sensor: no board, and on an arm.** The previous build soldered its hall sensor to a small breakout board, and earlier versions of this design took that piece over, which meant unsoldering it or cutting it out of the old housing. Since the ninth revision neither is needed. A fresh A3144 from the pack of the previous build is used bare. Its three legs stay straight and are cut to about 6 mm, the two outer ones are spread a little, a thin wire is soldered to each, every joint gets a sleeve of heat-shrink, and the three wires are tested for a short with a multimeter before they touch the controller. The previous build's manual gives the same way of doing without the board. Since the tenth revision the sensor is glued, printed face up, into a pocket in the tray of the hall arm and pushed against the pocket's closed end (sections 6.4 and 10.6). Its height is checked with a blade across the tray before any glue goes on. The three sleeved joints lie side by side in a trough behind the pocket, and may measure 7.8 mm across at most. The wires run up a groove in the back of the arm to a cable tie on its tower, so that a pull on them never reaches the sensor. All of that is bench work, with the arm in the hand. The arm is then screwed to the motor plate, the sensor is tried against the magnet by turning the mirror by hand, with the USB cable in and the motor unconnected, and the scan head goes into the base as one piece. A sensor that sits in the old housing stays there. The one other part the sensor needs, a 10 kΩ resistor from its output to 3.3 V, sits with the controller. [assembly.md, section 3](assembly.md#3-hall-sensor) has the steps and two pictures. Section 9 of that page has the test that shows the sensor switching and finds the face of the magnet that it answers to, before the magnet is glued into the clamp of a scan head that was never assembled. That test powers the sensor, so it comes after the test for a short. For a scan head that was built, and may still be on the robot arm, section 10 of that page says how its motor and mirror come out of it: the controller off the power first, the robot arm supported before its servo power is switched off, the Jetson Nano powered off before a camera ribbon is unplugged, and the housing held while its lid comes off, because the lid is what keeps it on the arm.

**Three things to do on the first run.** The first is to give the controller the sensor's place: `CFG home_pos=-1767`, then `SAVE`, before the first `HOME`. The assembly page has it at the end of the bench test of the scan head, and the first-light page asks for it again. With the firmware's own −711 the mirror would park about 60° from its working angle. The second is to check the direction. The scan chamber is the same hand as the old head: seen from the motor, the window and the objective sit where they did, and the hall sensor sits on the same side of the working position, only further round. So the firmware counts positions the right way. What has never been tried is the firmware on the real motor, so which way the motor turns for a positive step is not known. If, after the first `HOME`, the mirror shows the window its back, about 160° from where it should stand, send `CFG dir_inv=1`, `SAVE`, and `HOME` again. The mirror has room to turn a full circle, so nothing is harmed by trying. The third is to centre the view. Where position 0 ends up depends on where the sensor sits in its pocket, on how the hall arm sits on the motor plate and on how the sensor switches, so it can be a few degrees off straight ahead. A dark strip straight in front of the window shows by how many microsteps. Setting `home_pos` to its present value minus that position (−1767 minus it the first time), followed by `SAVE` and `HOME`, trims it. It is trimmed again whenever the hall arm has been off the plate. [Part D of first_light.md](first_light.md#d-the-scan-mirror) has the details.

**Homing without the sensor.** The firmware accepts `MOVE` without a `HOME`, and `ZERO` renumbers the present position as 0. So a program on the PC can step the mirror through a turn, find in the picture where the view enters and leaves the scan window, go to the middle and send `ZERO`. That needs a lit scene, a program of your own, and a search after every power-up, and its mark is the soft edge of a window where the sensor's is the middle of a magnet. It is described as an option on the first-light page, part D4. The sensor is what the design uses (section 10.6).

## 8. What to order

One part, and a roll of PTFE thread tape if there is none in the house.

| Part | Price | Why |
|---|---|---|
| [Thorlabs S50LK](https://www.thorlabs.com/thorproduct.cfm?partnumber=S50LK): slit, 50 µm wide, 10 mm long, in a 1 inch disc | $130.24, read from Thorlabs' site on 1 December 2026 | See below |

**The case for it.** The slit sets both the spectral resolution and the thickness of the line of sight, so it is the one part where quality shows up directly in the data. A made slit is the same width along its whole length, to ±3 µm. Two pieces of knife blade set by hand are not, and a slit that is wider at one end is brighter and blurrier at that end. The made slit also comes as a flat 1 inch disc, which is what makes the simple seat in the core block possible. The 10 mm length matters: the instrument uses 3.85 mm of it, and the shorter 3 mm slits would cut the view down.

**While it ships.** The printed `blade_slit_disc` takes two pieces of 9 mm snap-off blade, each 10 mm long with square ends, glued a 0.05 mm feeler gauge apart. It has the size of the real slit and puts the blade edges in the same plane, so everything can be assembled, focused and tried with it. [assembly.md, section 4](assembly.md#4-core-block) says how to make and fit it.

**Not ordered.** A grating: the 500 lines/mm film does the job. A 300 lines/mm glass grating (Thorlabs GT13-03, $97.23, or GTI25-03, $125.84) is a ready option for later if more light is wanted. It gives 6.7 nm resolution in place of 4 nm, and the base, lid and cartridges for it are already built.

**Needed, and cheap:** PTFE thread tape (plumber's tape, about $2). One turn goes on each lens thread. **Worth having:** a few more M3 × 8 screws if stock is short, a 1/4"-20 nut for a tripod, and an M12 × 0.5 tap only if the printer cannot make a clean lens thread. The list, with the tools the steps ask for, is in [bom.md](bom.md).

## 9. What to print

[PRINT_LIST.md](../cad/PRINT_LIST.md) is the print table. The build script writes it, so it always matches the STL files. In short:

| Order | Part | Notes |
|---|---|---|
| 1 | Fit coupon | First. 0.1 mm layers. Try the 12 mm and 25 mm lenses in its three threads, each with its turn of PTFE tape on, and pick the core block to match |
| 2 | Core block | 0.1 mm layers, 4 walls, supports off, front face on the bed |
| 3 to 10 | Slit clamp, base, camera plate, grating cartridge, lid, motor plate, hall arm, port plug | 0.2 mm layers, no supports. The base is the long print. The hall arm prints lying on its back |

Black PETG or PLA, matte if available. The motor plate and the hall arm are better in PETG: the motor runs warm, 1 to 2 W, and the previous build's notes expect PLA next to it to soften over time. Every STL is already turned the way it prints.

## 10. How the design was checked

### 10.1 Checks the scripts run

These are made by a script each time it runs, so they are repeated whenever the design changes. Two scripts make them: [`cad/build.py`](../cad/build.py), run once for each grating (the second time with `HSI_GRATING=300`), and [`optics/scan_geometry.py`](../optics/scan_geometry.py). `build.py` runs all of its checks before it writes anything. If one fails, no part file is written, so the files in `cad/stl/` and `cad/step/` are always those of the last build that passed.

| Check | Script | How | Result |
|---|---|---|---|
| No two parts overlap | `build.py` | Every printed part is intersected with every other part of the assembly, printed or bought. The build fails above 0.02 mm³ | none |
| The mirror can turn a full circle | `build.py` | The mirror, its clamp and the magnet are turned in 5° steps. At each step they are intersected with the seven fixed parts around them: the base, the motor plate, the hall arm, the hall sensor, its legs and wires, the objective and the port plug. Any overlap fails the build. The smallest gap to each part is written to the build report, and does not by itself fail the build | no contact. The smallest gap is the intended one: 0.5 mm between the top of the clamp and the motor plate. The foot of the clamp, with the magnet in it, passes 1.0 mm over the old post in the base, 1.5 mm over the tray of the hall arm, and 1.7 mm over the sensor's face and over its sleeved joints |
| The hall arm can be slid on, and the scan head lowered in | `build.py` | The arm carries a stand-in for the sensor, its legs, the three sleeved joints and the wires. It is slid onto the motor plate from the back in 48 steps of half a millimetre, with the motor on the plate and the mirror at every 15°. Then the whole scan head is placed at 31 heights above its seat, 2 mm apart, as on its way down, with the mirror at its working angle and at the home angle, and intersected with the base and the objective at each. The build fails on any overlap | goes on, and goes in, without touching |
| The hall sensor sits where the magnet passes | `build.py` | The build fails if the sensor's face would lie less than 0.1 mm below the top of the tray, if it is nearer than 1.0 mm to the magnet's face or further than 2.0 mm from it, if the middle of the magnet is more than 0.05 mm off the middle of the sensor at the home angle, or if the arm comes nearer than 0.5 mm to the base, the motor or the objective | the face is 0.2 mm below the top of the tray and 1.7 mm from the magnet. The home angle is 99.37°, which is a `home_pos` of −1767. The arm keeps 0.6 mm from the back wall and 0.73 mm from the motor |
| The sensor's joints have room | `build.py` | The three joints of the stand-in are drawn as thick as the assembly page allows a joint to be, 2.6 mm, and beginning as near the sensor's body as it allows, 2.5 mm. The build fails unless the trough is at least 0.3 mm wider than the three side by side, unless they lie at least 0.2 mm below the top of the tray, and unless their sleeves begin behind the ramp at the end of the trough | 0.3 mm, 0.2 mm, and 0.25 mm behind the ramp. The first two are at their limits on purpose: these are the largest joints the page allows |
| The core block can be lowered in with both lenses in it | `build.py` | The block, taken as the box around it, with both lenses, the slit and its clamp is placed at 31 heights above the pad, 2 mm apart, as on its way down, and intersected with the base at each. The build fails on any overlap, or with less than 0.5 mm of room on each side of the objective's head in the slot | goes in without touching, with 0.7 mm on each side |
| The beam is not clipped during a scan | `scan_geometry.py` | The full beam is followed over ±20°. The script stops with an error if a margin is negative | 3.4 mm spare on the mirror, 1.4 mm in the window |
| Every STL is one closed surface | `build.py` | Each mesh is tested before it is accepted | all 17 closed: 15 from the default build and 2 from the build for 300 lines/mm |
| The lens threads are really cut | `build.py` | The thread cutter measures the volume of the groove it made and fails if it is not a thread | passes |
| Both grating versions | `build.py`, run twice | The whole chain is run for 500 and for 300 lines/mm | both end with `checks passed` |

One STL is not written by the build: `cad/stl/reused/mirror_clamp.stl`, the mirror clamp of the previous build, kept in case the old one needs reprinting. It was tested once with the script of the first row of 10.2 and is one closed body.

### 10.2 Checks made once

| Check | How | Result |
|---|---|---|
| Does anything need supports? | [`tools/overhang_survey.py`](../tools/overhang_survey.py) cuts each STL into small cubes, layer by layer, gathers the cubes with nothing under them into patches, and names each patch by how the plastic of its own layer carries it: a bridge (held at both ends, in any direction), a cantilever (hanging from one side) or neither | Only bridges, 45° faces and the tops of round holes. The longest bridge is 26.8 mm, the roof of the slit slot. Nothing hangs from one side by more than 1.0 mm: those patches are the stepped sides of round holes. Four corners of the core block's 9 mm bore reach 1.4 mm. No part needs supports. Repeated on the final files after each round of review, with the same result. By default the tool leaves out single-layer patches under 1 mm² that reach less than 0.6 mm, which also hides a steep overhang narrower than about 5 mm. Its `--all` switch lists those too ([tools/README.md](../tools/README.md#looking-for-overhangs-in-the-stl-files)). The two files of the tenth revision were surveyed in the same way. The hall arm has five bridges, the longest 5.2 mm across its groove, and nothing that hangs from one side. The new motor plate has no overhang at all |
| Are the meshes sound? | Each STL was loaded in a second program, trimesh, and its open edges counted. The survey script above also says for each file whether it is one closed body, and where its lowest point is | This found a real fault: the three core block files had open seams at the mouths of the threads. Fixed, and the automatic check above was added. All 17 files are closed and sit on Z = 0 |
| Do the parts fit with real tolerances? | The slots and plugs were read against the tolerances of the parts that go in them | Three fits were loosened: the filter slot, the port plug, and the opening ahead of the filter |
| How sensitive is the light along the line to the estimated pupils? | [`optics/pupil_sensitivity.py`](../optics/pupil_sensitivity.py) re-runs the model with other pupil and aperture positions | The table in section 5.5 |
| How much room is there where the model does not look? | [`optics/margins.py`](../optics/margins.py) follows the beam through the three openings that are not in the model, sizes the full beam at the five that are, and works out the second-order light at the red edge, the depth of field and the focus travel | The clearances in section 5.3, the beam sizes in 5.5, the 970 nm limit and its spread from 958 to 982 nm in 5.6, and the back focus and foil depth ranges in 5.9 |
| Do the instructions match the firmware? | Every command, default and number in the first-light page was compared with the firmware source of the previous build. In the second half of the second round a reviewer and its second opinion went further: each compiled the firmware's own code against its simulated rig and ran `ENABLE`, `HOME` and `MOVE` | The numbers matched from the start: baud rate, command names, the home position of −711. How the replies arrive did not. The page called `EV MOVED` a reply, and it described `HOME` as answered by one more line, where several `EV HALL` lines come first and the end can be `EV HOME_FAILED`. It also left out that `ENABLE` must come first, the controller's first power-up, and what Windows needs. The mirror part of the page was rewritten (section 7). Since the tenth revision the home position is a setting that the builder changes once, to −1767. The commands for that, and those for homing with the camera, were read from the firmware's protocol page |
| Do the documents match the results? | The numbers in the documents were compared with the result files, every link was tested, and the code was linted. The second review round did this again from the scripts up, first for this report and then for the other pages (10.3) | A handful of wrong statements were corrected the first time (section 11), 22 more in the first half of the second round (Appendix E), and those of Appendix F in its second half. No broken links |

### 10.3 Independent review

Everything in 10.1 and 10.2 was checked by the same process that made the design. After the first version of this report, the repository was therefore handed to independent reviewers: separate AI agents, each working in its own copy of the repository from a written brief, with none of the reasoning that led to the design. Each one rebuilt the files from the scripts, measured the geometry or re-derived the numbers with code of its own, and reported findings with evidence.

**First round.**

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

**After the fixes.** Each changed part was measured again on the new files. Both grating versions were rebuilt and pass every automatic check. The overhang survey was repeated on the final STL files: no part needs supports, and the one new unsupported region is the 4 mm roof that now closes the lens rest ring. The optical scripts were re-run.

**Second round, first half.** The first round looked at the design. The second looked at what came after it: the fixes, and the documents. It was run in two halves. In the first, two more reviewers worked in the same way, each in a fresh copy of the repository as it stood after the first round's fixes.

| Reviewer | What it did | Findings |
|---|---|---|
| The fixes | Measured every part that the first round changed, on the files from before and after, with code of its own: the plastic around each insert, the clamp's nose, the coupon's threads, the lens rest, the room around the core block, the ears, the hall sensor's pocket, the plug, the lid, the scan chamber, the light path, the reach of every screw, and the overhangs | 7, all minor |
| This report | Checked every number and statement in this report against the scripts, the result files, `parameters.py`, the previous repository and the PDF | 22, of which 1 major |

That makes 29, and 62 with the first round. Each of the 29 was measured, derived or read again before anything was changed, and all 29 held. For two of them the cure chosen is not the one the reviewer proposed, as noted below. Appendix E lists all 29.

The major finding, the seventh of the whole review:

7. **The yellow filter was treated as a wall at 495 nm, and it is a slope.** Earlier versions said the filter blocks everything below 495 nm, so that second-order light starts at 990 nm, 29 nm past the red edge of the sensor. The reviewer found figures in the previous build's own notes that contradict this, and [SCHOTT's data sheet](https://media.schott.com/api/public/content/5af03aa625f84f09ab2c9e82fb434127) confirms them: the glass still passes 20% at 490 nm and a few percent at 485 nm (about 2% as read then, about 5% as read since the second half). Second-order light therefore starts near 970 nm, and the margin is 9 nm, not 29. No part had to change, because the sensor's range, 507 to 961 nm, already sits almost midway between the filter's edge and that limit. What changed is the rule for a build whose spectrum comes out shifted: leave out the columns beyond 970 nm, not those beyond 990 nm (section 5.6). The second half took this one step further: the limit also moves with the individual filter, and the rule became 958 nm (below). `parameters.py`, the model and every page that gave the old figures were corrected, and a new script, [`optics/margins.py`](../optics/margins.py), works the figures out.

Four findings changed a printed part:

- **The hall sensor's board could not be put on the way the guide said.** The thicker corner post of the first round left 12.1 mm between the shelf and the post, for a board 12.4 mm long. The reviewer proposed a line of advice: bring the board in at an angle. The shelf was made 1 mm shorter instead, which leaves 13.1 mm, and the build now checks that the piece goes on (10.1).
- **The core block could settle less than stated.** Its screw holes allow 0.4 mm either way, but the counterbores around the screw heads allowed only 0.35 mm. The reviewer proposed stating 0.35 mm. The counterbores were widened from 6.2 to 6.6 mm instead, so that the holes are the limit again.
- **The roof of the lens rest ended between two layers.** Its underside was 35.5 mm above the bed, and the base prints in 0.2 mm layers. It is now at 35.4 mm, and the roof is 1.6 mm thick.
- **Three cartridge files floated 0.03 mm above the bed.** A slicer would have dropped them onto it. Every STL now has its lowest point at Z = 0.

The other findings corrected the documents. The ones that change what a builder is told:

- The scan chamber is the same hand as the old head, not its mirror image (section 7).
- The previous repository says its firmware has only been run against a simulated rig. Earlier wording read as if it were proven on the real motor.
- The gap to leave between the hall sensor and its board when soldering is 0.9 to 1.0 mm (0.8 to 1.0 mm since the second half). The guide allowed up to 1.2 mm, which would put the sensor's face 0.2 mm above the shelf.
- The signal-to-noise column of section 5.8 is the best case, the limit set by the light alone.
- The 4.0 nm resolution is what the slit sets with perfect lenses. Real lenses add to it.
- Three figures were a little off. The beam clears the hole behind the cartridge by 1.0 mm, not 0.7 mm. The light lost at the ends of the line at 517 nm is 1%, not "under 1%". The beam walks 2.6 mm across the mirror from end to end, and 1.4 mm is the distance from the middle.
- The overhang check could not be repeated by a reader, because its script was not in the repository. It now is: [`tools/overhang_survey.py`](../tools/overhang_survey.py).

**What the first half confirmed.** The reviewer of the fixes measured every part change of the first round and found each one made as described: at least 1.6 mm of plastic around every insert, 0.6 mm at the clamp's nose, the coupon's threads equal to the block's within 0.002 mm, the lens rest closed all round, 1.0 mm between the block and the lid post, 3 mm of plastic past the slots in the ears. Both reviewers rebuilt everything. Both builds passed, and the STL files, the result files and the pictures came out identical to the published ones. The reviewer of the report derived the tables of sections 5.4, 5.7, 5.8 and 5.9 and Appendix A again from their sources, counted the fasteners from the part scripts, compared the firmware facts of section 7 with the firmware's source, and tested all 153 links.

**After the first half's fixes.** Both grating versions were rebuilt and pass every check of 10.1. The overhang survey was run on the files from before and after: there is no new unsupported region, the bridge under the hall sensor's shelf is 1 mm narrower (it still spans 15.2 mm between its ribs), and the tops of the two wider counterbores are slightly larger. The optical scripts were re-run. For the 500 lines/mm film no result of `model.py` changed. Two clearances that had been worked out by hand did change when `optics/margins.py` took that over: the beam clears the field mask across the slit by 1.2 mm, not 1.1, and the bore behind the slit by 1.4 mm, not 1.3. For the 300 lines/mm grating the usable range now ends at 970 nm.

**Second round, second half.** Five more reviewers worked the same way, each in a fresh copy of the repository as it stood after the first half's fixes. Every finding that a reviewer rated major then went to a second agent, which was asked to refute it by a method of its own.

| Reviewer | What it did | Findings |
|---|---|---|
| The first half's fixes | Measured every part the first half changed, on the files from before and after. Went through the hall sensor step with a solid of its own, built from the previous build's CAD. Ran the build with a fault put in on purpose, and ran the overhang tool on every file | 10, all minor |
| The optics after the fixes | Re-ran every optical script. Then derived the second-order figures, the clearances, the depth of field, the focus travel, the tolerance table and the model's main results again with code of its own | 12, of which 1 rated major |
| The numbers on the other pages | Ran the commands the pages give for rebuilding everything, and compared the numbers on all pages with the scripts, the result files, `parameters.py` and the solids. Looked at every page of the PDF | 13, of which 1 rated major |
| The mirror instructions | Read them against the firmware's source, and ran the firmware's own code against its simulated rig: the commands, their replies and their timing. Compared the hand of the old and the new scan chamber | 6, of which 3 rated major |
| A builder's read-through | Read the pages in the order a builder would, and followed each step on the 3D parts and the pictures | 22, of which 6 rated major |

That makes 63, and 125 in all. None was rated a blocker. The reviewers rated 11 as major. The second opinions reproduced the core of all 11 and judged seven of them minor in what they would cost a builder, some with a detail overstated. That leaves four. Seven of the 63 were made twice, by two reviewers coming from different sides, so they are 56 different things. Each was read against the files before anything was changed. Appendix F lists all 63.

The four findings that stand as major, the eighth to eleventh of the whole review:

8. **`HOME` is not answered by one more line.** The first-light page said to send `HOME` and wait for the line that follows. The controller answers `OK HOME` at once, sends several `EV HALL` lines over the next seconds (3 to about 25, as the last check found), and ends with `EV HOMED` or, if it finds no magnet, with `EV HOME_FAILED`. A first program written from the page would have taken the first `EV HALL` line for the end, and its next command would have been refused as busy. With no magnet found it would have gone on to scan with the mirror not homed. The page now has a table of what each command answers at once and what comes later, and the rules a program has to follow (section 7).
9. **No page gave the controller's first power-up**, and the pages took for granted a scan head that the previous repository says had not been built. The driver module is delivered set for over four times this motor's current, and plugging or unplugging the motor with the 12 V on can destroy the driver. The first-light page now has those steps, and the assembly page gives the order of the plugs. Both say what to do if the old head was never put together. The last check found the order itself at fault and put it right (below).
10. **The measure-first page asked for the depth of the slit's foil to be measured**, with no word that the foil must never be touched. The depth changes nothing in the design. The request is gone, and the warning stands on that page, in the plan and in the index of the documents.
11. **The scan loop kept the wrong frame.** The camera runs freely, so the frame that arrives right after a move was exposed before or during it. The page now says to throw that frame away and keep the next one, with a test that shows whether one frame is enough. A scan therefore takes about 40 seconds at 100 ms per line, not 20.

Two findings changed a printed part, both times the base:

- **Pushed home, the hall sensor sat 0.15 mm past its designed place.** The pocket had been drawn 0.15 mm longer than the sensor, and the guide said to push the sensor against its end. That would have put the middle of the scan about 2° off. The closed end of the pocket is now the datum itself, and the first-light page says how to centre the view once with `CFG home_pos`.
- **The sensor has only 0.2 mm each side in its pocket**, which was the tightest fit of the whole step, and the guide did not mention it. The mouth of the pocket now widens by 0.75 mm each side at 45°, so the sensor finds its way in.

Three more findings changed a number:

- **Where second-order light starts depends on the individual filter.** The edge of a filter may sit 6 nm either side of 495 nm, and the limit moves by twice that: 958 to 982 nm, where the pages had given 970 nm as if it were fixed. The rule is now "not beyond 958 nm" (section 5.6).
- **The filter's table had been read between its points in a way that did not reproduce the table itself.** The glass passes about 5% at 485 nm, not 2%, so second-order light is about 1.5% of the signal at 970 nm, not "under 1%".
- **Smile and keystone were worked out 10 nm inside each end of the range** and given as if for all of it. At the very ends the smile is 4.1 to 8.6 pixels and the keystone 3.1, where the pages had 4.2 to 8.4 and 2.8.

The other findings changed the tools and the pages. The ones that change what a builder is told or sees:

- The build script runs every check before it writes a file. Before, a failed check left the new STL files on the disk, and with its output sent to a file the script printed nothing at all.
- The check that the hall sensor's piece goes on had taken the gap between sensor and board from the new shelf. It now uses the 0.9 mm that the old CAD draws, and also tests the play up and down.
- The overhang tool finds a bridge in any direction, prints the true height of each underside, and says what its size filter leaves out.
- The hall sensor step has a picture. It says what to hold the piece with and where the glue goes, and it checks the sensor's height before the glue. The spacer for soldering the sensor is 0.8 to 0.9 mm, where the guide had "a 1 mm card", the very top of the allowed gap.
- The cut top view at the head of this report carries the names of the parts and walls that the pages use.
- A changed back focus changes four parts, not two: the base, the core block, the lid and the slit clamp. A different standoff height on the camera board changes the camera plate, the base and the lid.
- The collimator's rough position is the measured back focus minus 7 mm, not "2 mm" for any lens. The objective's is three and a half turns back from where its head stops against the block.
- PTFE tape is needed, not optional, and the parts list names the tools the steps ask for.
- The stand-in slit has its own steps. Its two blade pieces need square ends, which a blade snapped along its own slanted lines does not have.
- The first spectrum needs a program that can set the exposure, so that piece of code is written first.
- The two clocking steps say how far away the target goes and what is good enough.
- The free-turn check of the mirror is repeated once the scan head is in its chamber, where the small clearances are.

**What the second half confirmed.** Three of the reviewers rebuilt the parts or re-ran the optical scripts, and the published STL files, result files and pictures came out identical once more. The reviewer of the fixes found every part change of the first half made as described: 13.1 mm between the shelf and the corner post, counterbores of 6.6 mm, the roof of the lens rest with its underside on a layer at 35.4 mm, every STL closed and on the bed. The optics reviewer derived the model's main results again in closed form, without Optiland: the arm angles, the ranges, the nm per pixel, the resolution, the tolerance table, the light estimate and the scan numbers. The numbers reviewer checked all 29 rows of Appendix E and 27 of the 33 rows of Appendix D against the repository and found each fix in place, two of them with a stale line left on another page. The reviewer of the mirror instructions ran the firmware's code: the baud rate, the command names, the defaults, the 711 microsteps and the scan limits are right, a scan step takes 3.7 ms on the simulated rig, and nothing in the firmware depends on the old camera. It also confirmed from both CAD models that the new scan chamber has the same hand as the old head. The builder's read-through measured the dimensions that the assembly page quotes on the 3D parts, and found them right.

**After the second half's fixes.** Both grating versions were rebuilt and pass every check of 10.1. So does a trial build with a collimator thread of 8.6 mm in place of 9.0 mm. Of the STL files only `base.stl` and `base_300.stl` differ from those of the first half. The overhang survey was run again on all 16 files with the reworked tool: no part needs supports. The optical scripts were re-run. No result of `model.py` changed. In the results of `margins.py` the strength of the second-order light changed, because the filter's table is read differently, and nothing else. New results were added: the limit for filters at both ends of their tolerance, and smile and keystone at the very ends of the range. All the pictures were drawn again, two of them with names, and one is new.

**A last check of those fixes.** The fixes for the 63 findings had been checked only while they were made: the builds passed, the links and the code were tested, and each changed page was read against the scripts. That is the same process that made the design, which is what the review was there to get away from. Three more checkers therefore went through the places where a fresh pair of eyes was worth the most, each in a fresh copy of the repository. Each finding rated major went to a second agent as before.

| Checker | What it did | Findings |
|---|---|---|
| The mirror and controller instructions | Read parts D of the first-light page and the scan head steps against the old firmware's source, its notes and the old manual. Compiled the firmware's own code against its simulated rig and sent it the commands the pages give | 9, of which 2 rated major |
| The hall sensor step | Built the base and a solid of the old sensor, leads and board from both CAD models, and followed the step with them: lowering, sliding, the stop, the height check, the cable. Rebuilt the old wall to try the two ways of freeing the sensor | 5, all minor |
| The numbers of this report | Re-ran the optical scripts and both builds, counted the tags, the lines and the findings, and read every row of Appendix F but one against the page or file it names | 7, of which 1 rated major |

That makes 21, and 146 in all. None was rated a blocker. Two were made twice, so they are 19 different things. Of the three rated major, the second opinions kept one and judged two minor. Appendix G lists all 21.

The one that stands as major, the twelfth of the whole review:

12. **Setting the size of the hall sensor's board did not change the base.** The measure-first page said to set `HALL_BOARD` in `parameters.py` and rebuild if the board is larger than the old one. The base never read that value. The build then failed its own check and wrote nothing, which is safe but leaves the builder with no way forward. The end of the shelf and the spacing of its ribs now follow the board's size. Trial builds with a board 13.2 mm long, with one 15.6 mm wide and with one smaller than the old board pass every check. A board longer than about 13.3 mm stops the build with a message that says so. With the old board's size every STL file comes out identical to before, byte for byte.

The two that the second opinions judged minor are the ones a builder would have met first:

- **The first power-up steps were in an order that could not be followed as written.** The assembly page plugged the motor in and switched the 12 V on, and only in its next line pointed to the steps for a controller that has never driven the motor. The first of those steps then asked for the motor to be unplugged with the 12 V on, which is the one thing the same list forbids. The second opinion found the damage less likely than it sounds: the driver stays switched off until `ENABLE`, and the firmware sets the motor current itself before it switches the driver on. The order is now the old manual's: motor unplugged, flash, current down, 12 V off, motor in, first commands.
- **Neither page gave the wait after the 12 V is switched off.** The old manual asks for it before the motor's plug is touched: until the supply has drained, which the green MOTOR PWR LED on the controller board shows by going dark. Both pages now say so.

The other findings, in short:

- On the first-light page: where the motor current is measured, the check of the driver's EN pin, `REBOOT` after the 12 V comes on, and that only one program can hold the port. `HOME` can take up to about 25 seconds, and a program should wait 75 before it gives up. What is refused while it runs, and that `DISABLE` stops the mirror at any moment. The centring of the view starts from the present `home_pos`, not from −711 every time. The motor current drops to half between the lines of a slow scan unless `ihold` is raised. The old client's `wait_for()` does not stop when the board restarts.
- In the scan head step, a head that was never assembled was sent to one step too many of the old manual: the clamp does not pass through the motor plate, so it goes on the shaft afterwards.
- In the hall sensor step: cutting the sensor free needs the old wall removed across the whole width of the old pocket, and that part of the wall can only be reached from the inside, so unsoldering is now the first choice. The old wall behind the sensor is 0.8 mm thick, not 0.9. The top of the shelf lies between two print layers, so the height check allows a hair and lets the gap between sensor and board decide. The board's length and width are named by its edges, where the page had "the way the leads run".
- Stale lines: 970 nm on the measure-first page where the rule is 958 nm, the foil warning missing from the plan although this report said it stood there, the index of the documents naming two changed parts where all but two had changed, and one design rule that listed three of the build's four checks.

**What the last check confirmed.** The controller checker got the replies the pages give from the firmware's own code: `OK ENABLE drv=ok`, `OK HOME` followed by five to seven `EV HALL` lines and `EV HOMED`, `EV HOME_FAILED reason=not_found` with no magnet, the refusals before `ENABLE`, and 3.7 ms for one scan step. With the direction wrong the mirror parks 79° from its place, which is the "about 80°" of the direction check. The trim example, the 179 lines, the 0.1125° per microstep and the scan time are right. The hall sensor checker lowered and slid its own piece onto the shelf with gaps of 0.8, 0.9 and 1.0 mm between sensor and board and found no contact, the closed end of the pocket as the only stop, and the sensor 1.0 to 1.2 mm from the magnet over a full turn of the mirror. It measured the picture of the step against the solid and found it true to scale. The numbers checker re-ran the model and three more of the optical scripts and both builds, and every result file, plot and STL file came out identical once more. The second-order figures, the smile and keystone, the tag counts and the 125 findings with their split agree with the files. It read 62 of the 63 rows of Appendix F against the page or file each one names and found the fix in place, except for five rows, which became four findings of its own.

**After the last check's fixes.** Both grating versions were rebuilt and pass every check of 10.1, and no STL file changed. The four trial builds named above were run in a scratch copy. The code check and the test of every link on the pages were run again.

**A second look at the last check's fixes.** The fixes for those 21 findings had again been checked only by the process that made them. Four checkers went through them, each in a fresh copy of the repository, and each finding rated major went to a second agent as before.

| Checker | What it did | Findings |
|---|---|---|
| The controller instructions | Read the rewritten first power-up, the commands and the scan head steps against the old firmware's source, its notes, the old manual and the notes on the old boards. Compiled the firmware's code against its simulated rig once more and tried each statement the pages make about it | 3, all minor |
| A literal read-through | Followed the hall sensor step, the scan head step, the wiring and the first power-up exactly as written, with a table of what is plugged and what is powered at each step. Did so twice: for a builder whose old head was never assembled, and for one whose old head still sits wired to its controller | 8, of which 1 rated major |
| The shelf code and the hall sensor step | Built the base for boards of many sizes, at and past the limits, and with wrong values, and measured the results. Rebuilt the old wall to follow both ways of freeing the sensor. Read the old board's design files | 7, of which 1 rated major |
| This report | Read the account of the last check against that check's raw results row by row, counted the tags, the lines and the findings again, and searched every page for lines that the last fixes had left stale | 6, all minor |

That makes 24, and 170 in all. None was rated a blocker. Five repeat another one in whole or in part. Both findings rated major were kept by their second opinions, and they are one mistake found from two sides. Appendix H lists all 24.

That mistake, the thirteenth and fourteenth major findings of the whole review:

13. **The tip for unsoldering the hall sensor would have shorted its supply.** The last fixes made unsoldering the first choice for freeing the sensor, and added a tip that came from no finding and from no source: melt the three joints together under one blob of solder. The pads of those joints are 0.2 mm apart, and the 5 V lead and the ground lead are neighbours. Nothing said to take the blob off again, or to look for a bridge after the sensor is soldered back. The sensor's 5 V comes from the PC's USB port through the ESP32 board, and the controller board has no fuse in that line. The step also never said to unplug the sensor, so a builder whose old head is still wired up could have soldered on it under power. The step now starts by taking the controller off its 12 V and its USB cable and unplugging the sensor and the motor. The blob is taken off with desoldering braid or a solder sucker, the sensor is soldered back one lead at a time, and the three joints are tested with a multimeter before the cable is plugged in again.

The other findings, in short:

- On the first-light page: the six first power-up steps are the order to follow, where the page had sent the reader through the old README first, whose order is different. The steps say where the meter's ground probe goes and where the driver's EN pin is, and what a wrong reading there means. The heading no longer tells a builder with a working controller to skip the rule about the motor's plug. The steps point ahead to the part on the port, and name the two programs that can send the commands.
- On the assembly page: the wait after the 12 V is switched off is given for a breadboard too, which has no LED. The plugs go in with the USB cable out, as on the first-light page. For a head that was never assembled, the page says when and how to find the working face of the magnet, which the old manual does with the flashed controller. The clamp's height on the shaft is set with two strips of card 0.5 mm thick.
- In the lists: a small screwdriver, a file, desoldering braid, a magnifier and the card strips are among the tools, and the nut and screw of the mirror clamp are counted for a head that was never assembled.
- In the shelf code and the build script: `HALL_BOARD` is checked before any part is made, and a wrong value gets a plain message. Any error now ends the build with an error code. A board up to 17.6 mm wide can be given room, where no limit had been named. The script that draws the picture of the step follows the shelf. The measure-first page says which numbers of the assembly step change with a longer board, and that the shelf takes the sensor to sit in the middle of the board.
- In this report: the sentence of section 10.4 that had the sensor move up and down with the top of the shelf, two lines that still described fixes the last check had overturned, the order of work in Appendix B, five additions of the last fixes that came from no finding, and a count of rows.

**What the second look confirmed.** The controller checker and the read-through each followed the first power-up from both starting states and found no path, through any of the pages, on which the motor is plugged or unplugged with the 12 V on, or connected before its current is turned down. Nothing the old manual calls necessary is missing from the six steps. Run against the firmware's own code, `HOME` took from 2.5 to 22.1 seconds over 13 widths of the hall window and 128 starting angles, and 4.5 seconds to fail with no magnet. `MOVE`, a second `HOME`, `SAVE` and a change of setting were refused while it ran, `STATUS` answered, and `DISABLE` stopped it at once. The trim of `home_pos` lands where the page says, also the second time. `CFG ihold=100` and `CFG ihold=50` are accepted while the mirror is enabled and homed, and it stays homed. Measured on the solid of the motor plate, the M2 × 5 screws reach 3.2 mm into the motor. The shelf checker built the base before and after the last fixes with the old board's size and got the same solid, and every STL file byte for byte. Boards from 8 to 13.36 mm long and from 5 to 21 mm wide gave a valid base that the sensor, the board and the motor plate do not touch, though above 17.6 mm wide a rib runs into the back wall (Appendix H, X5). On its own solid of the old wall, the wall slides off toward the sensor's tip once it is cut away across the whole width of the pocket, and jams after 0.2 mm with a narrower cut, which is what the last check had corrected. The report checker found all 21 rows of Appendix G true to the raw findings, each fix in the file its row names, the counts of findings, tags and lines right, every link working, and no personal name in any file.

**After the second look's fixes.** Both grating versions were rebuilt and pass every check of 10.1, and no STL file changed. Trial builds in scratch copies: a board 13.3 mm long and 17.6 mm wide passes every check. A `HALL_BOARD` of two numbers, a board 18 mm wide, and a value that is not a number each end the build with a message and an error code, and with no file written. The picture of the hall sensor step was drawn again for the old board and for a board of 13.3 mm. The code check and the test of every link on the pages were run again.

**A final check of the second look's fixes.** The fixes for those 24 findings had once more been seen only by their author, and the second look had found a harmful line among fixes of that kind. Four checkers went through them, each in a fresh copy of the repository, and each finding rated major went to a second agent.

| Checker | What it did | Findings |
|---|---|---|
| The facts about the old build | Took every new sentence about the old controller, the old boards, the old head and the firmware, and looked for its source: the old manual, the firmware and its notes, the design files of both boards, the old CAD. Compiled the firmware's code once more and ran the test for the magnet's face with no driver answering | 5, of which 1 rated major |
| A read-through at the bench | Followed the changed steps as written, with only the pages and the old pages they name, for a builder whose head was never assembled and for one whose head still sits wired up and powered. Judged the soldering and the handling from workshop practice | 6, of which 3 rated major |
| The code and the solids | Ran the build with boards at and past every limit and with wrong values of a dozen kinds, and compared every file before and after. Measured the numbers of the changed pages on the solids: the notch for the cable, the card strips under the clamp, the shelf | 6, of which 1 rated major |
| This report | Read the account of the second look against its raw results row by row, and searched the pages for lines the fixes had left stale | 4, all minor |

That makes 21, and 191 in all. None was rated a blocker. Four repeat another one. Of the five rated major, the second opinions kept three. One of the other two is the same thing as a kept one, found by a second checker and judged minor by its own second opinion. Appendix I lists all 21.

The three that stand as major, the fifteenth to seventeenth of the whole review:

15. **A sensor that was never fitted could be powered before it was tested for a short.** For a sensor that still had to be soldered to its board, the hall sensor step pointed ahead to the test of the magnet's face, "before the piece goes onto its shelf". That test plugs the sensor into the controller and the controller into the PC. The test for solder bridges stood two paragraphs further down, so a reader who followed the pointer powered three fresh joints 0.2 mm apart that nobody had tested. The second look's fixes had added both the pointer and the test. The pointer is gone: the magnet's face is found where the scan head is assembled, with the sensor on its shelf. That recipe now says the sensor must have passed the test first, names the program to type into, and ends by unplugging the sensor again. The test itself no longer depends on how the sensor was freed, because a knife can push one bare lead against the next just as solder can bridge two pads.
16. **Taking the lid off a head that is still on the arm lets the housing slide off.** The second look's fixes told the reader to open the old head, and named the screws. The old manual says of those screws that the lid is what holds the head on the arm. The step now says to hold the housing while the lid comes away. One second opinion kept this as major and the other judged it minor, because a complete head on the arm is unlikely here: the old repository says its rig was not built. The narrow check below completed the step: the head then comes off the arm (A1).
17. **The build's message for a board that is too wide named the wrong edges.** It said to file "the board's long edges". On every board that can get this message the long edges are the two that set its length, so filing them would have left the width as it was and cut toward the cable's pads. The message now names the two edges at the ends of the row of leads.

The other findings, in short:

- On the measure-first page: a builder whose old head is still wired up would have laid calipers on the hall sensor's board, across joints that carry 5 V, three pages before the line that says to unplug it. The section now starts with that line. A sensor that sits off the middle of its board no longer means filing: up to 0.6 mm needs nothing, and beyond that the board's width is given as twice the distance to its farther edge.
- On the first-light page: how to give PlatformIO the port, and what to do when the upload stops at `Connecting...`. Where pin 3 of J5 is, and a jumper wire on it to free a hand for the step that also needs a button held. Where the driver's EN pin is with the module in its socket, since the board's mark for it lies under the module.
- On the assembly page: the test for a short says what a short and what a sound board look like on the meter, and where to look if the 5 V line still reads as a short. The unsoldering tip warns of the small capacitor a millimetre from the joints. The leads of a sensor that was never fitted are cut short. The recipe for the magnet's face says how to open the monitor.
- In the lists: side cutters and a jumper wire.
- In the code: a board smaller than 6 mm either way is taken for a slipped decimal point. `HALL_BOARD_LEAD` did not change the shelf, and the build passed with 0.07 mm of board under it: at least 2 mm is now asked for, with a message. Only an error in the board's size ends the build with a bare message. A size of zero elsewhere had done so too, without naming the parameter, and now shows the traceback.
- In this report: a length of 13.37 mm, which the build refuses, three older rows that still gave numbers the second look had changed, and a list of the lines that the second look's fixes added from no finding (end of Appendix H).

**What the final check confirmed.** Every other new sentence about the old hardware has a source, except the two that section 10.4 names: the ten seconds to wait on a breadboard, and the metal of the potentiometer's screw. The hall sensor's 5 V comes from the USB port through the ESP32 board with nothing on the controller board to limit it, the green LED hangs on the 12 V alone, and the order in which the 12 V and the USB cable are taken away and put back is the same on every page and safe. On the old breakout board the square pad is the 5 V one, the pads are 0.22 mm apart, and between the three lines there is nothing but the sensor and one capacitor, so a sound board never reads a few ohms and a bridge always does. The firmware's code, run with no driver answering and the motor never enabled, answers `STATUS` and reports the magnet. Opening PlatformIO's monitor does not reset the board. Pin 3 of J5 is ground, with a 220 Ω resistor behind its neighbour, so a slipped probe does no harm there. The checker of the code rebuilt both versions and got every STL file byte for byte, and found the limits of 13.3 and 17.6 mm, the 0.65 mm, the 2.2 mm, the 4 to 10 mm for the cable and the 15.2 mm bridge true on the solids. Two card strips across the hole of the upturned plate both carry the clamp at each of eight angles tried, nothing stands proud of the plate there, and the mirror stays 3.5 mm clear of it. The checker of this report found all 24 rows of Appendix H true to the raw findings and each fix in the file its row names.

**After the final check's fixes.** Both grating versions were rebuilt and pass every check of 10.1, and no STL file changed. Trial builds in scratch copies: a board 1.4 mm wide and one 1.24 mm long, a board too wide and one too long, a `HALL_BOARD_LEAD` that leaves 0.07 or 1.99 mm of board under the shelf, and one that is text, `None` or not a number each stop with a plain message and an error code before any file is written. A board of 6 by 6 mm, one at both upper limits and a `HALL_BOARD_LEAD` of 1.35 pass every check. A `HALL_BOARD_LEAD` of 6.4 fails the build's own checks, which name the clash. A shelf thickness of zero ends with the traceback and an error code. The code check and the test of every link on the pages were run again.

**A narrow check of the final check's fixes.** The fixes for these 21 findings were once more their author's alone. Each line among them that tells the builder to do something to the hardware had been written from a line of the old manual, the old board notes or the old board's files, and the end of Appendix I names the lines that came from no finding. Two more checkers then read only what that round had changed, each in a fresh copy of the repository. One took the changed lines of the pages. It looked up the source of each in the old manual, the old board notes, the design files of both boards, the firmware and the old CAD, and read the steps in order as a builder whose head was never assembled and as one whose head is still wired up, powered and on the arm. The other took the changed code, with eight builds, both grating versions, and a sweep of every board length from 6.00 to 13.36 mm, and read this report's account of the final check against the raw findings row by row.

They found five things, all rated minor, so none went to a second opinion:

| | Finding | What was done |
|---|---|---|
| A1 | The warning for a head on the arm ended with the lid off. Read as written, the steps after it would have been done on a housing that sits loose on the arm | The head comes off the arm for this step, and the work is done on the bench. The step gives the conditions under which the old manual works on the arm |
| A2 | The tool list gave the magnifier and the spacer strip for unsoldering only, though every way of freeing the sensor now uses them, and no solder for a sensor that was never fitted | The list is put in order |
| A3 | The measure-first page pointed to "the first paragraph" of the hall sensor step, which is another paragraph | The pointer names the paragraph by its opening words |
| A4 | The build's message could read "only 2.00 mm of the board would lie under the shelf, and 2.0 mm is needed" | The length is rounded down, and is never given as less than zero |
| A5 | "Every other new sentence about the old hardware has a source", under "What the final check confirmed", claimed more than section 10.4 says | The sentence names the two exceptions |

That makes 196. Every other changed line agrees with its source, except the one that section 10.4 names, the length of an uncut lead: the long screws and what the lid holds, the capacitor 1.1 mm from the joints and across the 5 V line, the slit of 1.1 mm for the leads, the leads that are trimmed, the monitor's command and how to leave it, `EV HALL` and `hall=1` with the motor off and no 12 V, where J5 and its pin 3 are, and the driver's EN pin at the top of the left row with the 12 V at the top of the right. On no path through the changed steps is an untested sensor powered, or the motor's plug touched with the 12 V on. The code refused every wrong value tried and passed every sound one. The "at least" figure of its message was right, and no larger than needed, in all 3805 cases of the sweep. Both grating versions build as committed with every STL file unchanged, and the counts of this report add up. One thing that the code checker noted without counting it was taken up as well: a `HALL_BOARD` with its first two numbers swapped, 14.0 before 12.4, was told that the board is 14 mm long and should be shortened where the cable leaves. The two messages now say which number they took for the length and which for the width.

**After the narrow check's corrections.** The paragraph for a head on the arm is the only one of the five that touches hardware. Its conditions are the old manual's: the arm supported and its servo power off where it works at the wrist, and the Jetson Nano powered off where it plugs the camera ribbons in. The messages of the build script were tried with a value on each side of the 2 mm limit, with one below zero, and with a board whose two numbers are swapped. The default build passes with every STL file unchanged.

**A last read of those corrections.** Two more readers took the five corrections alone, in copies made just before they were committed. One traced each new sentence to its line in the old manual. The other read the corrected steps in order three times, as a builder whose head is on a powered arm with the Jetson Nano running, as one whose head lies on the bench, and as one whose head was never assembled, and read this account and the author's trial logs. They reported eight findings. Two of the eight are one point, which each reader made. The second reader rated it major. Its second opinion judged it minor, as the first reader had.

| | Finding | What was done |
|---|---|---|
| D1, E1 | The new paragraph for a head on the arm named "the arm's servo power switched off" before "the arm supported". Taken as an order, that lets the arm drop with the head on it, because an arm without power goes limp. It also named three states and then spoke of "the same two conditions" | The arm is supported first, as the old manual says wherever it switches the motors off. Each thing to do has its own sentence, and nothing is counted |
| E2 | The same paragraph said to take the head off before the next one had named the screws and the warning, and no line said to free the head's cables and camera ribbons from the arm | It says to unplug the ribbons and cut the ties, and hands over to the next paragraph |
| D2 | Row J3 of Appendix I still said that the arm's servo power and the Jetson were not taken up | The row has a note |
| E3 | "Every other changed line agrees with its source", above, left out the length of an uncut lead, which section 10.4 names as having no source | The sentence names it |
| E4 | Section 11 said a sweep had caught the message that could read "only 2.00 mm". It was two trial values just under the limit | Corrected |
| E5 | Row A5 pointed "two paragraphs up", which is another paragraph | It names the paragraph |
| E6 | Section 1 still said "the three checks since changed no part" | Corrected before the commit, after the readers' copies were made |

That makes 204. Every other sentence of the five corrections agrees with its source. The tool list covers each of the three cases, the pointer names the right paragraph, the three messages of the build script print what the trial logs show, and the counts add up. The first reader looked for any other condition of the old manual for a mounted head whose absence would be dangerous, and found none: the motor's plug is covered one paragraph earlier, and the old manual has steps for putting the head on the arm and none for taking it off.

**What no reviewer has seen.** The corrections for these eight. Only the paragraph for a head on the arm touches hardware. Its new sentences follow the two readers' own proposals, and each rests on a line of the old manual: the arm is held before its motors are switched off, the Jetson Nano is off when the camera ribbons are plugged in, and zip ties hold the cables to the arm.

### 10.4 What has not been checked

- **Most of what a print shows.** Parts have been printed since 5 December, and the bench has sent back two things so far: a block that could not go in with its lens, and a hall sensor that no hand could glue onto its post (sections 10.5 and 10.6). Nothing has been reported yet on thread fit, bridge sag, hole shrinkage, insert fit or how the block seats, so these are still predictions. No slicer was run here: overhangs and thin walls were judged from the geometry, not from real toolpaths.
- **The lenses' real properties.** None of the three has a published prescription, so the model treats each as a perfect thin lens. Blur, distortion (which adds to smile and keystone) and the shift of focus between 507 and 961 nm are not in it, and every figure for light lost at the ends of the line rests on estimated pupil positions.
- **Six estimated dimensions**, tagged `[estimate]` in `parameters.py` because they could not be read or measured: the depth of the slit's foil in its disc (and which face it is nearer to), the height of the sensor above its board, the thickness of the camera board, where the pupils sit inside the objective and the camera lens, and the image height at which the objective's ray angle is quoted. One more guess is not among them because nothing rests on it: the height of the boss on the motor's face, whose hole goes right through the motor plate. Where the collimator's aperture sits is assumed in the model in the same way (section 5.5). The slit's drawing file was not opened. Its other dimensions come from the text and the dimension figure of its product page, and the foil depth is judged from the product photo. The size of the hall sensor's body comes from its data sheet, not from the part.
- **Vendor pages and prices** were read once, on 1 December 2026. The reviewers worked from the repository and did not read them again. The exception is the filter's data sheet, read on 2 December for the second round.
- **The real camera board.** The camera plate is drawn from the listing and from your two caliper readings. The height of the components beside the lens holder, where the USB cable leaves the board, and how much of the 16 mm lens's thread ends up inside the holder (about 3 mm by the estimates) stay unconfirmed until the board is on the plate.
- **Stray light.** Where the zero order lands was worked out. Where it goes after that was not. The light that comes through the slot in the partition was followed as far as the grating wall, not to the sensor, and with walls that scatter evenly (section 10.5).
- **The firmware on the real motor.** Its commands and defaults were read from its source, and its replies and timing come from runs of its own code against its simulated rig. According to the previous repository it has only been run that way. Which way the motor turns shows on the first run (section 7).
- **Whether the old scan head and its controller were ever put together and run.** The previous repository says its rig had not been built yet. The pages cover both cases, but which one applies is not known here.
- **The controller's first power-up on the real board.** The order of the steps is the old manual's. Whether the voltage on the potentiometer can be read with the USB cable out was not settled, so the steps keep it in, as the old manual does. The ten seconds to wait on a breadboard, which has no LED to show that the supply has drained, is a rule of thumb and not a figure from the old pages. That the metal of the potentiometer's screw carries the voltage to be measured is how these modules are usually built, not a statement of the old pages. That the driver stays off with the 12 V on and the USB cable out is the old pages' statement, and was not checked against the driver's data sheet. How long `HOME` takes depends on how wide a stretch of the turn the sensor sees the magnet over, which only the real head will show.
- **How the camera hands over frames on your PC.** That the frame after a move has to be thrown away follows from a camera that runs freely, and from the old protocol's own rule. Whether one frame is enough depends on how the PC buffers them. The first-light page has a test for it.
- **Whether the hall sensor switches.** On the arm its face is 1.7 mm from the magnet with the sensor down on the floor of its pocket, half a millimetre more than on the post, and nearer if glue lifts it. No magnetic model was run for the design. For an earlier design one reviewer made a rough estimate of its own, which gave three to five times the field the sensor needs at 1.1 to 1.4 mm. An estimate of the same kind was made here for the arm and checked by nobody: on the axis of a disc magnet of this size, the field at 1.7 mm is about a quarter less than at 1.2 mm. Taken with that reviewer's figures, that leaves between two and four times what the sensor needs. How strong the magnet is, is not known. Step 8 of the scan head step shows on the bench whether the sensor switches, with the arm on the plate and the mirror turned by hand, and the first `HOME` shows it in the instrument. The arm prints lying on its back. So the distance from its flange down to its tray, 31.5 mm, is a length across the print bed, as exact as the printer is across its bed, and not a count of layers as the height of the post was. The half millimetre more than on the post is there for that, and for the height of the clamp on its shaft.
- **How strong the second-order light is.** The percentages in section 5.6 are estimates, good to a factor of a few. Where that light starts rests on the filter's data sheet: 970 nm for a filter whose edge is at exactly 495 nm, and anywhere from 958 to 982 nm over the tolerance of that edge. Where the edge of your filter sits is not known.
- **The soldering on the hall sensor.** Three wires on legs 1.27 mm apart, their ends spread to about 2.5 mm, is ordinary hand work, but it was not tried here on this part, and how the sensor takes the heat is not known. What a multimeter shows across a sound sensor, open or very high between each two of its wires, is reasoned from the type of the sensor, not measured. The sizes in the step (legs straight and cut to 6 mm, 2.5 to 3 mm of each leg bare, sleeves 6 mm long, 7.8 mm at most across the three joints) are those of the stand-in that the build slides on with the arm and turns the mirror past. No sensor was made to them here. A sensor that was already made for the post, with its legs bent down, may be used once its legs are bent straight again. That is the step's own allowance: how often a leg of this part can be bent before it breaks is not known.
- **What the build does not test.** That the lid's key closes the slot. It was measured once, by the readers of section 10.5, and a lid without its tongue would pass `build.py`. Whether the hall sensor is within reach of the magnet was in the same state until the tenth revision. The build now fails unless the sensor's face is 1.0 to 2.0 mm from the magnet's and the magnet stands over the sensor at the home angle (section 10.1).
- **The lid's key in a real print.** As drawn it is clear everywhere. With the lid at the end of its play and one part 0.2 mm off it is not, and the lid step says what to scrape (section 10.5).
- **The breadboard controller.** Its connections are the previous build's own wiring table, row for row. The advice around them is not from the old pages: which rails to use, a second breadboard under a wide ESP32 board, soldered pins on stranded wires. None of it was built here.
- **The driver module itself.** Nobody here has seen it. That it may carry one more pin, DIAG, between its two rows comes from the board files of the previous build. Their footprint for the module draws that pin in line with EN and VS, 5.08 mm from EN, and notes that it hangs over the old board with no socket under it. The maker's page says what the pin is, an output that goes high on a stall or a driver error, and does not say in words where it sits. What the driver does with that pin joined to EN was reasoned out and not tried. So the controller step asks you to look under your own module, and says what to do if the pin is there (section 10.5, point W1). Where the module's potentiometer sits is known in the same way only. The previous build's pages draw it at the end of the EN and VS pins, and the pages here look at the module "from its potentiometer side with the potentiometer at the top" in three places: the wiring picture, step 2 of the controller step and step 4 of the first power-up. The maker's wiki lists the pins in a table and shows their place in pictures only, as its manual does, and those pictures could not be opened from here. So where the direction of the module decides something, the pages go by the names printed on the module. Both steps say so, and on the old controller board the check before the first power names the pin printed EN and not the potentiometer. Since the fifth read the first power-up also names the pin that carries the 12 V by its print, VS or VM, and not by its place (point V7).
- **The assembly guide on a real bench.** Eight independent readers have been through the guide of the ninth revision: two through its wiring and its mechanical steps, one through the whole guide in order, as someone who builds the instrument, with a look at every page of the PDF, one through the corrected lines, two through the lines changed after that, one through the corrections of those two, and one through the corrections of that one (section 10.5). None of them had the parts. Whether a hand can hold the bare mirror clamp within 2 mm of the sensor once that is in the scan chamber was worked out from the model in the third check: a finger does not fit beside the hub, and the step now asks for the flat-nosed pliers (point H1). The seventh reader placed the clamp in the base as a solid: lowered with its mirror square to the front wall, the glass keeps 3.4 mm from the end wall and 5.6 mm from the objective all the way down (point T7). The eighth did the same with scripts of its own and found the same two gaps. It also measured how far the foot can then be moved about over the sensor: toward the end wall, 1 mm (point V6). Nobody has tried that with the parts, or whether the strips of card of the scan head step keep their 0.5 mm across the big hole of the motor plate. A builder whose old head is wired to a breadboard controller of its own was followed through the controller step and the scan head step only, and has one line of its own there (point C7). Since the tenth revision the sensor is no longer in the base. Nothing is held over it there any more, and the pliers of that step went with it. The hall sensor step, the scan head step and the magnet test were written again for the hall arm, and no independent reader has been through them (the last points of this list).
- **The corrections for the 34 points of the second check** were read by the two readers of the third check (section 10.5). Each followed the reader's own wording, or that of the second opinion, where that could be kept, and those that touch hardware rest on a line of the previous build's pages or files. Four sentences came from no finding. Before a glued magnet is taken out of the clamp, the magnet test asks for the checks of the sensor and for a second magnet. The scan head step points to the cutting of the mirror. The first run says that `EV MOVED` comes whether or not the shaft has turned. And the note at the head of the checklist says which step takes the clamp off the motor and which takes the motor off the lid. The third check made a point on each of the four (H7 and C2, H10 and C5, H6 and C13, H9).
- **The corrections for the 28 points of the third check.** Each is the reader's own sentence, or that of the second opinion, with six exceptions that are no reader's wording. The pointer in the opening paragraph of the assembly page was cut down to "section 10 says how", so that the first page of the PDF keeps its picture. "and pull the USB cable again" follows the flashing on the old controller board. Two sentences answer doubts that a reader left without a sentence of its own (C16): that a plug's wires are soldered to the sensor's three, and which screw lets the clamp off its shaft. A clamp that is off its motor waits under a box or a cup, from a remark in point H9. And the line about a dead sensor now reads "answers to neither face of a magnet", for point C2. One line rests on reasoning alone: "On the arm, turn the wrist by hand until the lid is on top." A second reader worked out from the old manual and the old model that the lid is underneath when the arm stands at its zero position. Nobody has looked at an arm. One reader has since gone over these corrections (the fourth read, section 10.5). It made points on three of the six, the flashing (T3 and T6), the plug's wires (T5) and the box or the cup (T12), and on the line about the wrist (T2 and T14).
- **The corrections for the 15 points of the fourth read.** Each is the reader's own sentence, or that of the second opinion, with six exceptions. The second opinion on T1 wrote "move the foot a few millimetres each way": the page says "a millimetre or two", because by the reader's own measurement the mirror's edge is 3 mm from the end wall. In the point for opening an old head, the sentences that say to hold the housing from below were moved before the sentence that names the lid's screws. Neither reader had proposed that, but with the lid on top it is the lid that carries the housing, so it is the same fault of order as point T2. Two sentences of the pliers step were shortened so that the controller step keeps its pages: the hub's place below the rim became "a finger does not fit beside the hub", and the reader's sentence about a mirror turned to the partition became "Facing any other wall, the clamp does not go down to the sensor at all". The reader's sentence "Keep the glass parallel to the front wall on the way down" stood after the sentence that lowers the clamp. It was folded into that sentence, "with the glass parallel to the front wall, and lower it that way", so that it is read before the clamp goes down. The reader's sentence for T3 told the builder to look at the module's potentiometer. Where that sits on the module is known here from the previous build's drawing only, and a builder who trusted a wrong landmark would turn round a module that sits right. So the page names the pin that the module prints as EN, and says to lift the module out if its names cannot be read. And in the reader's sentence for T4, "the pin next to it" could be taken for the pin next to the red wire's: the page says "the pin nearest the print". To make room, one older sentence of the controller step lost three words ("when they share a short row"). Several of these lines rest on a shape or a calculation and on nothing tried: that the magnet comes out through the thin wall at the end of the foot, that a light grip of the pliers does the slit hub no harm, how the loose clamp lies on a table, how far the wrist of the arm turns, and the "about 2 mm" of the magnet's reach to the side, which is a second reader's own calculation of the field. One reader has since gone over these corrections (the fifth read, section 10.5). It made points on three of the six exceptions. Even "a millimetre or two" is too much toward the end wall once the clamp is twisted a little (V6). The hand under the housing still came one fastener too late, and the page now names the screws first after all, in the order in which they come out (V2). And the shortened sentence about any other wall was false for the partition, and was taken out (V3). It found the other three right: the fold of "parallel to the front wall", the pin printed EN, and "the pin nearest the print". It also made a point on the order of the pliers step, where a sentence of the fourth reader stood after the older sentence that it should have come before (V4). And it found a remark of the fourth reader that had led to no change at all: at the end of point T12 that reader had written that a cup over a mirror whose glue is fresh keeps the fumes in (V1). By its own calculation of the field the magnet reaches 2.4 to 3.0 mm to the side, so the "about 2 mm" is on the safe side.
- **The corrections for the 9 points of the fifth read.** Each is the reader's own sentence, or that of the second opinion, with three exceptions. The second opinion's sentence for V1 kept the words "where nothing touches the mirror" for the clamp on its back. They were left out so that the controller step keeps its pages, as the first reader's own sentence leaves them out too. For V2 the reader wrote "in the far face of the housing": the page says "in the face of the housing opposite the lid". For V7 the reader wrote "The pin across from it": the page says "across from EN", because a sentence about the names stands between. For V3 the reader offered a longer sentence or none, and the page has none. Three of these lines rest on reasoning and on nothing tried. That the plug goes into J4 one way only comes from the previous build's manual, which calls the board's connectors keyed, and from the reader's memory of the part. The order of the screws on a head that is still on the arm was worked out from the previous build's model and manual. Whether the housing then slides off its rail under its own weight is not known, nor whether the wrist stays where it is turned once the servo power is off. And that fresh glue under a cup hazes a mirror is the page's own warning applied to this case, not something tried. No reader has seen these nine corrections: the reading of corrections ends with them (section 10.5, "The reading ends here").
- **The labels inside the step pictures.** In the PDF they print at about 5 to 6.5 pt, half the size of the text (section 10.5, point B16). They are sharp when the page is enlarged on a screen, and the pictures on the repository's pages are larger. They were not drawn again: each label is placed by hand beside the part it names, so larger type means laying out every picture anew.
- **The hall sensor without its capacitor.** The old breakout board had a capacitor across the sensor's supply. The bare sensor has none, at the end of about half a metre of wire. Whether that ever matters is not known (section 10.5).
- **The build script on Windows.** Its messages and error codes for a wrong value were tried with FreeCAD on Linux only.
- **The corrections for the eight findings of the last read.** They were checked while they were made, but no reviewer has seen them (section 10.3).
- **A head that is still on the arm.** The scan head step of the assembly page (section 10) says how to take its controller off the power, under which conditions of the old manual it comes off the arm, and that its lid is what holds it there. The old manual has steps for putting the head on the arm and none for taking it off, so these lines are its own steps turned round, and none of it was tried on an arm. The note at the head of the checklist and the magnet test of the controller step point to those lines. No other step speaks of a head on the arm. Since the third check they also say that the lid should be on top when it comes away from a head that still holds its lenses (point H2). Since the fourth read that sentence stands first, before any screw is loosened, and the page allows for a wrist that does not turn far enough to bring the lid quite to the top (points T2 and T14). Since the fifth read it says where the heads of the two long screws are, that those two come out first, with both hands, and that the housing is then held from below while the ear screws and the lid come away (point V2).
- **The hall arm.** Its checks are those of the build (section 10.1) and measurements of its mesh made here. No independent reader has reported on it. The one check that was set on the first arm was cut off, and what two of its readers had saved are numbers without a judgement (section 10.6). The first arm was printed and tried on its plate. The second, the one in this repository, has not been printed. No sensor has been glued into a tray, and no mirror has been homed on an arm. The home angle of 99.4° is the model's: where a real sensor switches shows at the first `HOME`, and the view is centred once with `home_pos`. Whether a sensor made by hand keeps to 7.8 mm across its three joints is not known either. That number is what the trough takes, not what soldering gives.
- **The pages for the arm.** The hall sensor step and the scan head step of the assembly page, the magnet test of its controller step, the mirror part of the first-light page and the parts list were written again for the arm on 6 December. Each changed step was read here once for each of the three builders of section 10.5, and once as a builder who acts on every sentence before reading the next. The commands in them were taken from the firmware's protocol page. No independent reader has been through these pages, and every earlier read of this guide found faults.
- **Homing with the camera.** That the firmware accepts `MOVE` without a `HOME`, and what `ZERO` does, is from its protocol page. Finding the middle of the scan in the picture was not tried, and the half degree it is given is an estimate.

### 10.5 The ninth revision

*This section is the record of the ninth revision. Where it has the hall sensor on a post in the base, with its wires through a hole in the back wall, that is the design it describes. Section 10.6 says what became of it.*

On 5 December the first printed parts were on the bench, and two things came back from there.

**The block could not go in with its lens.** The head of the objective is 15 mm across and stands in front of the core block. It passed through a round hole in the partition, so a block with the objective screwed into it could not be lowered onto its pad, and the objective had to be screwed in afterwards, through the hole, from the scan chamber. The hole is now a slot of the same width, 16.4 mm, round at the bottom and open to the top, with a 45° lead-in at its top. The block goes in whole (section 6.1, rule 12).

**The slot has to be closed again.** It joins the scan chamber, which is open to the room through the scan window, to the space under the lid. Up to the top of the block the block's own front face closes it from behind. Above the lens the lid closes it with a key. A tongue fills the slot from the top down to 1.5 mm above the head of the lens, 0.4 mm clear of the slot on each side and 0.5 mm clear of the block's face. Behind the partition a skirt, 3 mm thick and 4 mm wider than the slot on each side, reaches down to 0.6 mm above the block. The lid still rests on the rim of the base and nowhere else.

**Nothing should have to be sent out to be made.** The earlier design took over the hall sensor of the previous build on its small breakout board, and the controller on a board of its own. The sensor is now a bare A3144 with three wires soldered to its legs. It lies in a pocket in the top of a small post that stands where the shelf for the board used to be, at the same place under the magnet's path, and its wires leave through a 4.5 mm hole low in the back wall. The controller is the same circuit on a breadboard (section 7).

**What changed in the files.** The base and the lid, in both grating versions, and the assembly. No other printed part changed: their STL files are byte for byte what they were. `build.py` lost the checks of the board's shelf and gained two: the hall sensor, and the core block with both lenses, the slit and the clamp, are lowered in from above and may not meet the base (section 10.1). Both grating versions pass.

**The independent check.** Four readers were set to check the new base and lid, each from the code and the solids and none with another's results: the fit, stray light through the slot, the hall sensor's seat, and the print files against the code. Three finished. The fourth was cut off when the account's usage ran out, and its comparison was made afterwards with a fresh build (below). None of the three found anything that asks for a change to a printed part. They made thirteen points, three of them rated minor and ten rated as notes. K is the stray light reader, G the fit reader, S the reader of the hall sensor's seat.

| | Rated | Point | What was done |
|---|---|---|---|
| K1 | minor | The key does not make light turn twice, as a note in the code claimed. Between the top of the block and the skirt a straight channel, 0.4 mm wide and 0.6 mm high, stays open beside each edge of the tongue. With the motor plate on, the channel looks only at the edge of that plate, which is lit through the 0.3 mm gap between the plate and the partition. Room light therefore needs one turn to get into the space under the lid, not two | The note in `lid.py` and the model notes now say what the key does. The geometry stays as it is: see the ray trace below |
| K2 | note | `build.py` has no test that the key closes the slot. A lid without its tongue would pass | Not added. Named in section 10.4 |
| G1 | note | As drawn, the key is clear everywhere: 0.4 mm on each side in the slot, 0.5 mm to the block's face, 0.6 mm to the edge of the motor plate, 1.5 mm above the lens, 0.6 mm above the block. With the lid at the end of the 0.3 mm of play its lip has, and one part 0.2 mm off, no room is left. The square end of the tongue goes down blind into a gap 3.3 mm wide | The lid step says where the key can come to stand and what to scrape. A chamfer on the end of the tongue and 0.1 to 0.2 mm more room on each side are worth adding if the lid is ever changed for another reason |
| G2 | note | The block with its objective cannot go in or come out while the scan head is in: the motor plate reaches over the head of the lens | The order of the steps (the block in step 5, the scan head in step 10) and the section on taking the instrument apart |
| G3 | note | The hall sensor's wires have to go out through the 4.5 mm hole before any plug goes on them | Said in the hall sensor step, and for the plug of the old controller board |
| S1 | minor | The sensor's three legs are bare for 2 mm between the body and the sleeves, right under the magnet's path. Nothing touches them in normal running: the turning parts stay 1.75 mm away. But only glue holds the magnet in the clamp, and a magnet that came loose over the post would fall onto 5 V and ground | A new step: the bare part of the legs is covered with varnish or glue once the sensor is in |
| S2 | minor | A comment in `parameters.py` allowed the legs to be bent 1 mm from the body. The model takes 1.5 to 3 mm | Comment corrected. The assembly page said 1.5 to 3 mm already |
| S3 | note | Only glue holds the sensor down and against its stop. A sensor 0.1 mm off the stop moves home by 0.7°, which the one-time trim of `home_pos` takes out. A sensor glued tilted comes nearer the magnet | A blade laid across the post must not rock on the sensor, before the glue and after it |
| S4 | note | The top of the post lies between two 0.2 mm layers, so it prints 0.1 mm high or low. The floor of the pocket is on a layer, so the sensor's height is right | Section 10.4. Not new: the shelf had the same height |
| S5 | note | With a sensitive sensor and the gap at the far end of its tolerance, the sensor can still be on at the end of the scan nearest home. Homing is not affected, but an `EV HALL` line can then arrive during a scan | The first-light page says to skip such lines |
| S6 | note | The bare sensor has no capacitor across its supply. The old breakout board had one | A line on the first-light page: 100 nF between the red and the black wire if homing proves erratic |
| S7 | note | A plug does not pass the wire hole, and neither does the sensor | As G3 |
| S8 | note | `build.py` reports the distance from the magnet to the sensor's face but does not test it | Not added. Named in section 10.4 |

**Stray light through the slot, in numbers.** The stray light reader rebuilt the solids, measured every gap of the key, and followed 6 to 30 million rays per case through meshes of the base, the lid, the block, the objective and the motor plate. The walls scatter evenly and reflect 5, 10 or 20 percent. The cases were the lid in the middle and at each end of its play, the objective at 0, 3 and 6 turns out, and the earlier design for comparison. The room is taken to be as bright in every direction as the scene, and the leak is given as a share of the light that the slit itself passes. At 10 percent reflectance, about one part in 30 million of that reaches the back of the slit disc, and less than one part in a million reaches the grating wall or the space behind it. With the lid and the focus at their worst the two figures are one part in 700 000 and one part in 70 000. That light arrives as an even haze, not as a picture, and the figures are good to a factor of two. In the same trace the earlier round hole let nothing through as drawn. With the block 0.1 mm off the partition it let in about a sixth of what the slot lets into the space under the lid in the same case. Three things are not in the trace: printed black plastic is shinier at grazing angles than an even scatterer, the last step through the lenses and the grating to the sensor was not followed, and a lid that does not lie flat was not tried. The wire hole for the hall sensor opens only into the scan chamber, which the window opens far wider. It adds nothing that shows.

**The hall sensor's seat, in numbers.** The reader of the seat checked the order of the legs against the maker's data sheet: leg 1, the supply, ends up on the side of the back wall, as the assembly page says. The same reader turned the mirror, its clamp and the magnet through a full circle in 1° steps. The smallest gaps are 1.0 mm to the post, 1.2 mm to the sensor's face and 1.75 mm to its legs and sleeves. The magnet's field at the sensor was worked out as well: 1390 to 1758 gauss at the distance as drawn, depending on the grade of the magnet. That is 3.1 to 3.9 times the most that an A3144 needs in order to switch, and still 2.3 times with every tolerance against it. The sensor stays on over 37 to 66° of the turn, 664 to 1180 microsteps, and the firmware accepts a window of up to 1600 (its setting `home_width`). Every sensor inside its data sheet lets go again as the magnet moves on. The pocket takes the sensor only with its legs toward the partition. It would also take it face down, and then the sensor never switches: the check of which wire lies nearest the back wall catches that.

**The print files against the code.** After the three reports the parts were built once more from the code as published, for both gratings. Both builds pass every check, and all 16 STL files came out byte for byte the same as the published ones. The STEP files differ in their time stamp only. The 17 STL files in the zip of print files are the same as those in the repository. This comparison was made with the design's own tools, not by an independent reader. Two of the three readers had also rebuilt the base and the lid on their own, and got the published volumes.

**The instructions.** The assembly page was written again around the new order of work: the hall sensor first, then both lenses, the slit and its clamp into the block on the bench, the block into the base, the controller on a breadboard as a step of its own, and the scan head and the lid last. Every step has a picture drawn from the model, and two hand diagrams show how the sensor is made and how the controller is wired. The connections of the controller step are the previous build's own wiring table, row for row. The first-light page, the parts list and the other pages were brought in step.

**The check of the instructions.** On the evening of 5 December three readers were set on the new instructions, each on its own and none with another's results. The first read the hall sensor and the controller: sections 3 and 9 of the assembly page, part D1 of the first-light page and the two hand diagrams, against the manual, the board notes, the board files and the firmware of the previous build. The second read the mechanical steps and every picture against the solids and `parameters.py`. The third was to go through the guide from its first page to its last as someone who builds the instrument for the first time. The first two finished. The third was cut off when the account's usage ran out, and so were two of the three second opinions asked for on the points rated major. The read-through ran later the same evening, in the second check below.

The two readers made 25 points: three rated major, thirteen minor and nine notes. None was rated a blocker, and none asks for a change to a printed part. Each point was then checked against the page and against its source. All 25 were taken up, and all are corrected. Four got another remedy than the reader proposed: W1, where the second reader found bending the pin under the module risky, W6, W12, where the magnet stays as one of two causes, and F11. Three were corrected in the pictures instead of in their captions (F5, F8 and F9). W is the reader of the wiring, F the reader of the fit.

| | Rated | Point | What was done |
|---|---|---|---|
| W1 | major | The driver module may carry one more pin, DIAG, pointing down in line with EN and VS and two holes from EN. The old controller board leaves it in the air, and a breadboard does not. The module's two rows fit a breadboard in three places. In the only one where every pin finds a hole, DIAG shares a strip with EN and holds it down: the motor is not held off while the ESP32 starts, the first power-up reads 0 V on EN, and the page blamed a resistor. A second reader, set to refute this, confirmed it | Step 2 of the controller says to look under the module before it goes in, and to bend any pin between its two rows outward until it reaches no hole. The first power-up names such a pin as a second cause of an EN that reads 0 V. The wiring drawing marks the place. The step is conditional, because nobody here has seen the module (section 10.4) |
| W2 | major | The hall sensor can be tried on the bench before it is glued in, and then it is powered with its three legs bare. The test brings a magnet, and a steel hex key that holds it, close over the sensor, and two of the legs carry 5 V and ground | The test opens with a strip of Kapton tape over bare legs, before the USB cable goes in |
| W3 | major | A builder whose old head is still wired to the old controller board was sent from the opening of the controller step straight to the hall test, which wants the motor unconnected. The order for taking the motor and the old sensor off that board stood only in the scan head step, one step later | The opening of the controller step gives the order: 12 V off, wait until the green LED is dark, USB cable out, then the two plugs. The test says that the old head's lid comes off before its magnet can be reached |
| W4 | minor | For an old controller board that was never powered, "skip to the hall test" passed over the flashing of the ESP32, and "the motor plugs into J3" read as something to do now | The paragraph says to flash first, and that the motor goes into J3 only when the first power-up says so |
| W5 | minor | "The red wire has 5 V on it." The ESP32's 5 V pin is the USB supply behind a diode and reads about 4.7 V, so a sound supply would have looked like a fault | About 4.7 V, measured at the red wire's row, and the 4.5 V that the sensor needs at the least |
| W6 | minor | "The red wire is the one nearest the back wall" is right only where the legs leave the sensor: further on, the three wires run side by side and the sleeves hide the colours. A sensor that lies face down gives the same picture as wires on the wrong legs, and the page named only the second cause | The step follows each leg from the sensor's body to its wire and names both causes. The reader's remedy for a sensor that lies face down was to turn it over. The page says to make a new one, because it can lie face down in its pocket only if its legs were bent toward the wrong face |
| W7 | minor | The one test for a short came before every step that can make a short: the sensor is pulled into place by its wires and pushed into the pocket by its legs, and three pins are soldered to the free ends | The three pairs of wires are measured again once the sensor is in its pocket, and again when the pins are on |
| W8 | minor | The page offered the bench test of the sensor before its wires had ends that hold in a breadboard. With the old controller board the test needs a plug, which goes on only when the wires are through the wall | The pins go on first: single pins still pass the wire hole. With the old controller board the test waits until the sensor is in the base |
| W9 | minor | A builder who goes through the first power-up on the bench, as the page recommends, ends it with the motor on the controller. The scan head step and the last step assume it is off | A line takes the motor off again, in the safe order, before the scan head step |
| W10 | minor | "Taking it apart again" named no power-down, though the motor's leads and the sensor's wires are on the controller | It opens with the order: 12 V off, wait, USB cable out, then the leads |
| W11 | note | The page offers a 100 nF capacitor at the breadboard if homing is erratic. On the previous build that capacitor sat right at the sensor's legs, so half a metre away it may do less. The old controller board also had a place, left empty, for 1 nF from the sensor's output to ground | Both are said on the first-light page, and that it is not known whether either is ever needed |
| W12 | note | The reason given for an `EV HALL` line in the middle of a scan was doubted: by the reader's estimate the magnet's field 30° from the sensor is near zero, so a stray line is more likely a spike on the wire | Both causes are given. The magnet stays as one of them for a gap at the wide end of its tolerance, where the reader of the hall sensor's seat found that a sensitive sensor can still be on at the end of the scan (point S5 above) |
| W13 | note | Drawing 4 of the hall sensor's diagram is seen from behind the back wall. The comments in its script said from the front | Comments corrected, and the caption says where the drawing is seen from |
| W14 | note | "The same circuit" is not quite the same on the hall line: the old controller board has 1 kΩ between the sensor's output and GPIO 33, to protect the pin if the cable is ever wired wrong | Offered as an option under the wiring table |
| F1 | minor | The second pad insert has a post 5.5 mm behind it that rises the full 41 mm to the rim. The page named only the two walls to lean the iron away from | The step names the post, says which way to lean for each insert, and adds the post to the faces to look at afterwards |
| F2 | minor | A caption counted eleven M3 inserts in the base. The base takes ten, and the eleventh is in the core block | Caption corrected: eight marked by rings, two by arrows, and the eleventh in the small picture of the block |
| F3 | minor | The checklist counted exactly the fifteen inserts of the instrument, and the fit coupon then uses one of each size for practice | One more of each size on the checklist |
| F4 | minor | "Allow two evenings: one up to the first spectrum" cannot work, because the hall sensor's glue cures overnight with the base open before a lens may come near | Three evenings, and what each is for |
| F5 | minor | The numbers drawn in four step pictures were not the numbers of the steps beside them | The reader proposed a sentence in each caption to translate them. The four pictures were drawn again with the steps' own numbers instead, and the captions say so |
| F6 | minor | The motor plate also drops into the scan chamber turned by half a turn, and two of its three screws still find a post. The shaft then stands 6 mm nearer the partition, and the mirror strikes the objective. The page said the notch "only marks" the edge | The step says to check the notch first, and what happens the other way round |
| F7 | note | The three short posts are nearer to their walls than the pad inserts: each insert sits 3.25 mm from two walls that rise 10.5 mm above it | Said in the inserts table, with what to do if the iron touches a wall |
| F8 | note | Five things reach down from the lid, and the picture named four. The fifth is the curtain, a thin wall in front of the grating wall | Named in the picture and in the step |
| F9 | note | Four names of the names table were not in the cut top view: scan chamber, end wall, pad and wire hole | Three were added to the picture, for both gratings. The pad lies under the core block, and the caption says so |
| F10 | note | The view down into the scan chamber is also cut 12 mm above the optical axis, which is why the slit clamp is missing from it | Said in the caption |
| F11 | note | Along the foot of the back wall the hall sensor's wires meet a mounting ear and its screw in either direction | The reader proposed to lead them over the second ear beside its screw. With the widest washer the parts list allows, 0.5 mm is left there, so the step now leads them straight away from the wall |

**What the two readers found right.** The reader of the wiring compared every row of the wiring table and of the wiring drawing with the previous build's firmware notes, its manual and its pin file, and found them the same. So are the order of the sensor's legs and the way the page says to hold it, the order of the driver module's pins and their names on the V1.2 module, the sockets, the LED and the resistor of the old controller board, every command and reply that the pages quote, the 40° and 711 microsteps from home to the working position, what is powered from where, and the order of the first power-up. The same reader looked for three ways to do damage and found each one closed: a motor connected before its current is turned down, 12 V on a long rail or on a logic pin, and a probe placed where a slip shorts the supply. The reader of the fit probed the STEP files for every dimension that the mechanical steps name, and each is the value of `parameters.py`. The counts of inserts and screws agree place by place between the checklist, the inserts table and the parts list. The same reader lowered the scan head into the base over the hall sensor and its wires at 24 angles of the mirror, and turned the mirror through a full turn past the objective: nothing meets, and the mirror passes the objective by 2.6 mm at the least. That makes 18 things confirmed by the first reader and 31 by the second.

**What they did not check.** Neither reader had the real parts: the driver module, the sensors in the pack, the lenses, the camera. The reader of the wiring worked without the web and ran no firmware, so the 4.5 V that the sensor needs and what the driver does with DIAG joined to EN come from memory and from the previous repository. The first-light page was read only in part D1 and in the two lines about the hall sensor. The reader of the fit measured how far the pad inserts are from their walls, not whether a real soldering iron gets there, and did not look at printed tolerances or at the base and lid for 300 lines/mm. Neither read the PDFs, which was the third reader's part. The second opinions on W2 and W3 were cut off. Both points were checked here instead, against the page's own lines and the previous repository, which is not an independent check. The reader of the corrected lines has since confirmed both, in the second check.

**The second check.** Later the same evening two more readers were set on the guide as it stood after those corrections. The first, B in the table below, read the PDF from its first page to its last as someone at the bench, and did so twice: as a builder who has never built any of it, whose old scan head was never put together, and as one whose old head is built, wired to the old controller board, powered and on the arm. It kept a ledger of what is powered and what is plugged in at every step, followed every pointer, and looked at a picture of each of the 28 pages. The second, D, read only what the first check had changed, each line against its source, and six pages of the PDF. Each of the four points rated major then went to one more reader, who was set to refute it.

They made 34 points: four rated major, twenty-one minor and nine notes. None was rated a blocker, and none asks for a change to a printed part. The second opinions confirmed three of the four majors and rated the fourth, B2, minor. B3 and D1 are one fault found twice, and so are B2 and D8. That leaves two major faults, and both concern a builder whose old scan head is still assembled. Thirty points led to a change. Three need none (B18, D13 and D14), and one was left as it is (B16). The dates in this report are those of the builder's time zone (D13).

| | Rated | Point | What was done |
|---|---|---|---|
| B1 | major | A builder whose old scan head was built has the 25 mm lens, the 16 mm lens, the filter and the grating film inside it. They are needed from step 1 on, and for the measuring page before that. But the rules for opening the head safely stood only in the scan head step. A second reader, set to refute this, confirmed it | A paragraph at the head of the checklist says to open the head before step 1, to read those three points first, and to leave the motor and the mirror on the lid. The scan head step says that the three points are then done, and the measuring page points to the paragraph |
| B2 | minor after its second opinion | "Allow three evenings" does not fit a builder whose magnet and mirror are not on the clamp yet. Their glue needs a night in the open as well, and the scan head step gave no time for it | The opening says how the gluing fits into the first evening, and to allow a fourth otherwise. The scan head step says that overnight is safe |
| B3 | major | The magnet test of the controller step told a builder with an old head to take its lid off and to hold the clamp over the sensor. The clamp is then still on the motor, on a lid 126 mm long, over a scan chamber of 34 by 41 mm. The magnet stays 12 mm above a sensor that is in the base, which does not switch it, and the page gave one cause only: a magnet glued in the wrong way up. A second reader confirmed it | Step 4 of the test says to take the clamp off the shaft first and at what distance to hold it. Before the glued magnet is blamed it asks for the checks of the sensor, and for both faces of a second magnet. That last sentence is not the readers' |
| B4 | minor | One breadboard is not enough for an ESP32 board whose two rows of pins are 25.4 mm apart, as the controller step itself says | The checklist, the parts list and the measuring page name a second breadboard for such a board. Whether yours is one is not known here |
| B5 | minor | The checklist did not count the clamp's pinch screw and its nut for a clamp that was never on the shaft | Added |
| B6 | minor | The steps use things that the checklist did not name: a marker pen, and for first light the two lamps, white paper, dark tape, a sheet of printed bars and a PC with the firmware's tools. The tweezers on the list were used by no step | The marker pen and a group for first light and the controller are on the checklist. The step that ties the wires says what the tweezers are for |
| B7 | minor | Step 1 of the core block asks for "your measured back focus" and step 3 for the slit's face nearer the foil. Neither said where these come from | Both steps point to the measuring page |
| B8 | minor | The warning never to touch the slit's foil stood after the steps that handle the slit | It opens step 3 |
| B9 | minor | "Press an insert into each" of the coupon's three holes. The third is a clearance hole | The step names the two insert holes, and says that an M3 screw should pass through the third |
| B10 | minor | The last two sentences of the controller step's first paragraph were meant for the old controller board and read as meant for everyone: flash, then skip to the test | The builder with the old board has a paragraph of their own. It ends with "With a breadboard, read on" |
| B11 | minor | No list named the JST XH plug that the old controller board needs for the hall sensor's wires, and no test for a short followed its fitting | The plug is on the checklist and in the parts list, and the paragraph asks for the test once more at the plug |
| B12 | minor | The controller step speaks of rows, rails and holes and never says how a breadboard is joined inside | Four sentences before the steps of "Build it" |
| B13 | minor | Section 8 said that focus and alignment need "the lid off". The first-light page has the lid resting loosely on top and lifts it only to turn something | "the lid loose, not screwed down" |
| B14 | minor | "Three M3 × 8" stood in the first paragraph of the lid step, before the two paragraphs on what to do when the lid does not go down | The screws are the step's last instruction |
| B15 | minor | The first run of the motor on the bench, with nothing on its shaft, gives nothing to see: one full step is 1.8° on a bare 4 mm shaft | A flag of tape on the shaft. The reader's second sentence, that the reply `EV MOVED` shows the step as well, was not taken over: the firmware sends it whether or not the shaft has turned, and the page says so |
| B16 | minor | The labels inside the step pictures print at about 5 to 6.5 pt, half the size of the text | Left as it is (section 10.4) |
| B17 | note | Two things in the layout of the PDF: the last picture of the lid step stands on the page of the next step, above its heading, and a line that leads into a list stood alone at the foot of a column | A paragraph that ends with a colon now stays with what follows it. The picture stays where it is: the lid's page has no room for it |
| B18 | note | The PDF's links point at the branch `claude/project-thread-l4vshu`, not at `main` | No change. That branch is the repository's default branch, and there is no `main` |
| B19 | note | In two steps the caution stood after the sentence it guards: where to take ground with the 12 V on, and the look under the driver module | Both steps open with the caution |
| B20 | note | The gap between the mirror and the objective is "about 2.5 mm" in the assembly page and 2.8 mm in the CAD notes | The CAD notes say that their figure is for the objective focused at infinity, and that it is 2.6 mm focused at 1 m |
| D1 | major | The same fault as B3, found in the sentence that the first check had added to the magnet test. A second reader confirmed it | See B3 |
| D2 | minor | The first power-up sends a builder whose EN pin reads 0 V to look for the extra pin under the module, which means taking the module out, with USB and 12 V on | The step says to switch off first: 12 V off, ten seconds, USB cable out |
| D3 | minor | The tape over the hall sensor's bare legs was only ever put on | The test ends by taking it off again, before the sensor goes into its pocket |
| D4 | minor | "Then measure the three pairs of wires once more" could be read as part of the fault case before it | "In every case, measure ..." |
| D5 | minor | The extra pin of the driver module was said to come from the previous build's board notes. It comes from its board files | Corrected in the step and in the script of the wiring drawing |
| D6 | minor | "The motor will plug into J3, but only when section D1 says so" contradicts section 12 for a controller that has driven this motor before | "... or section 12 says so" |
| D7 | minor | Where to measure the sensor's 5 V was given for a breadboard only | The old controller board's place is named: the ESP32's 5V pin against pin 3 of J5 |
| D8 | minor | The same as B2 | See B2 |
| D9 | minor | This report said that two of the 25 points got another remedy than the reader proposed. Four did | Corrected above |
| D10 | note | A spike on the sensor's wire causes a stray `EV HALL` line only if it outlasts the firmware's filter of 0.2 ms | The first-light page says so |
| D11 | note | The jumper wire used to measure the 5 V has a free end over a live breadboard. And "under 4.5 V the sensor does not work" says more than its source, which gives 4.5 V as the least the sensor needs | "keep its free end clear of everything else", and "may not work" |
| D12 | note | The picture of the hall sensor in the base had been made smaller to save a page, and its labels became the smallest in the guide. And where one numbered list ends in the right column and the next begins under it, two items numbered 4 stood one under the other | The picture is larger again. A thin rule across the page now separates what follows two columns of text |
| D13 | note | By the clock of the machine, which runs on UTC, the first check began just after midnight on 6 December | No change. See above |
| D14 | note | Two observations and no fault. In the cut top view the wire hole's label ends on the cable tie outside the wall, because the hole lies below the cut. And seen from below, the driver module's EN and VS change sides | No change. "Between EN and VS" holds from either side |

**What the second check found right.** The reader at the bench searched the PDF for 472 sentences of the assembly page and found them all. Nothing is cut off or overlapping on any of the 28 pages, and no table row is split. The links inside the PDF lead to the right pages, the numbers drawn in the step pictures are those of the steps, and every pointer leads where it says. The counts of inserts, screws and prints agree between the overview, the checklist, the steps, the parts list and the print list. The ledger of the builder who has never built any of it has no step that is reached in a wrong state when each sentence is followed, and neither has that of the builder with the old head and the old board from the controller step on. What comes before that step is point B1, and the magnet test is point B3. The reader of the corrected lines confirmed 27 things. Among them: the place of the extra pin in the previous build's footprint and of its ring in the wiring drawing, that points W2 and W3 of the first check are real and that their corrections leave every unplugging in a safe state, that the page is right against the first reader on W6, and the numbers of this report. With a FreeCAD run of its own it confirmed point F6: the motor plate drops in turned by half a turn, and the mirror then strikes the objective.

**What it did not check.** Neither reader had the real parts or used the web: the driver module, what its maker's page says, the values from data sheets and whether the PDF's links open were not checked. Nobody held a printed page, so how the picture labels read on paper is a judgement from pictures of the pages. The reader at the bench ran no script of the repository and no FreeCAD measurement, and read the first-light page only where the guide sends the builder. Section 10.4 names three cases that neither followed. One more came from the first reader's own list: whether the mirror is cut yet. The previous build cuts it from a sheet, and the new pages did not say so. The scan head step now points to that step of the old manual.

**The third check.** In the night that followed, two more readers were set on the lines that the second check had changed, and on nothing else. Neither had seen the earlier work. The first, H in the table below, took every changed line that tells the builder to do something to hardware, or that states a fact about it, to its source: the previous build's manual, its board files, its firmware and its model of the old head and the mirror clamp, and the model of this instrument. The second, C, followed every pointer in the changed lines, compared the checklist with the steps, the parts list and the measuring page, looked at the pages of the PDF, and checked what this report says about the second check against that check's raw results. Both read each changed step for three builders: one who has never built any of it, one whose old scan head is built, wired, powered and on the arm, and one who has opened the old head before step 1, as the new note at the head of the checklist says. Each of the two points rated major then went to one more reader, who was set to refute it.

They made 28 points: two rated major, nineteen minor and seven notes. None was rated a blocker, and none asks for a change to a printed part. The second opinions confirmed H1 as major and rated H2 minor. Twenty-five points led to a change, and three need none (H11, H12 and C15). Most of the 28 are faults in the corrections of the second check, or gaps that those corrections left beside them: a pointer that claims more than the step it names says, a sentence written for the breadboard that the owner of the old controller board cannot follow, a step that became possible in words and not with a hand.

| | Rated | Point | What was done |
|---|---|---|---|
| H1 | major | The magnet test, as corrected, has the builder hold the mirror clamp by its hub with the magnet a millimetre or two over the sensor. With the sensor in the base, 38 mm below the rim, the hub then stands 11 to 20 mm down and 8 mm from the end wall, and a finger does not fit beside it. And the page did not say which way the mirror must point. Toward the partition its coated face comes within 0.6 mm of the objective, and toward the end wall or the back wall the clamp does not fit at all. A second reader, set to refute this, confirmed it | The step says to grip the hub from above in the flat-nosed pliers and to turn the clamp so that the mirror faces the scan window, and why |
| H2 | minor after its second opinion | In a built old head the two lenses, the filter and the grating film sit on three plates that slide into their slots from the open side, and only the lid keeps them in. The three points for opening the head said nothing of that. With the lid underneath, the plates fall out as it comes away | The third point says to have the lid on top when it comes away and to keep the open side up, and why |
| H3 | minor | "If its ESP32 has never been flashed, do step 1 of 'Build it' first", and step 1 says "before anything else is connected to it". An ESP32 that sits in the controller board is connected to the driver. The page gave neither a way round nor the old manual's rule for seating the two modules | The paragraph says that the ESP32 can stay in its sockets for the flashing, with the 12 V off and nothing in J3, and gives the rule: modules in and out only with the USB cable out and the 12 V off, each at its print on the board |
| H4 | minor | "check red, black and yellow against pins 1, 2 and 3" could not be done from the page: nothing said which end of J4 is pin 1 | The page names the board's print beside J4, `HALL: 5V GND OUT`, which is in the order of the pins |
| H5 | minor | On the old controller board the 5 V is measured at the ESP32's own pin, which the sentence before forbids on a breadboard without a reason. The pin's one neighbour is CMD, a pin of the ESP32's flash memory | "Its one neighbour is the pin printed CMD: keep the probe off that one" |
| H6 | minor | One full step is 1.8°. The tip of a flag of tape moves 0.03 mm for each millimetre of its length, so a small flag shows nothing | "a flag of tape about 30 mm long", whose tip moves 1 mm |
| H7 | minor | The sentence about a second magnet helps only the builder who has one. The old head offers a test that costs nothing: its sensor had its printed face toward the same face of the magnet, so a head that ever homed has its magnet the right way round | "If the old head ever homed or showed `hall=1`, its magnet is the right way round. Then leave the magnet alone: the fault is in the new sensor or its wires" |
| H8 | minor | "take it out and glue it back the other way round": the magnet's pocket is closed behind the magnet and 0.2 mm deeper than the magnet is thick, with a wall of 0.4 mm round it at the end of the clamp's foot. A glued magnet has to be pried out, and the foot may break | The step says so, and names the file that prints a new clamp |
| H9 | minor | "Leave the motor and the mirror on the lid for now" turns a few minutes on the bench into days, with a bare first-surface mirror standing proud of a lid that cannot lie flat | "stand a box or a cup over the mirror", and the same for a clamp that is off its motor after the magnet test |
| H10 | minor | The step of the old manual that cuts the mirror scores and snaps glass and asks for eye protection. No list of this build named a glass scorer | The checklist and the parts list name a glass scorer and eye protection, for a mirror that is still part of its sheet |
| H11 | note | "about 4.7 V" and "behind a diode" were said to rest on nothing in either repository | No change. Both are in the previous build's board notes (`pcb/README.md`), which the reader's search missed |
| H12 | note | For a sensor that still lies loose on the bench the clamp need not come off its motor: the sensor can be brought to the magnet | No change. The clamp has to come off in the scan head step anyway |
| C1 | minor | The paragraph for the old controller board sends its owner past "Build it" to the test, whose first step says "on the breadboard as the table says". No line before the test put the new plug into J4 | Step 1 of the test and the checks after its list name J4 for the old board |
| C2 | minor | With a glued magnet and no second magnet, the step and the checks below it ended in two verdicts: a dead sensor, and a magnet that is in the wrong way up. One pries a sound sensor out of the base, the other a sound magnet out of the clamp | "With no second magnet you cannot tell a dead sensor from a magnet that is in the wrong way up, so find one before you take either out." The line about a dead sensor asks for both faces of a magnet |
| C3 | minor | "the motor is connected only as D1 says" stood two subsections below the sentence that the second check had corrected to "D1 or section 12" | "only as D1 or section 12 says" |
| C4 | minor | "glue both on the first evening, as section 10 says": section 10 says how to glue, not when, and opens with "Once the objective is focused" | "(section 10 says how)" |
| C5 | minor | The glass scorer of point H10, found by the other reader as well | See H10 |
| C6 | minor | "there is no row. Measure there at the ESP32's 5V pin, the end pin of its row": one word for two things in two sentences side by side | "no breadboard row", and "its row of pins" |
| C7 | minor | The order for unplugging an old head now stood inside the paragraph for the owner of the old board. A builder whose old head is wired to an old breadboard reads on and meets no such order before "The motor is not connected in this section at all" | That line sends this builder to the first point of the scan head step |
| C8 | minor | The stock check of the measuring page, which is read before anything is ordered, did not name the plug for J4. And the checklist's line for the old board lacked the female jumper wire that the parts list asks for | Both added |
| C9 | minor | This report said that the reader at the bench of the second check "ran no script and measured nothing in the model". It measured two meshes | The sentence says what that reader said: no script of the repository and no FreeCAD measurement |
| C10 | minor | Row B6 of the table above said that "no list named" the lamps and the other things. The reader spoke of the checklist, and the parts list had the lamps | "that the checklist did not name" |
| C11 | minor | Section 10.4 said that one sentence of the second corrections came from no finding. There were four | The bullet names the four |
| C12 | note | The summary said of the second check that "so are the smaller points" corrected, where four were not | "but four (section 10.5)" |
| C13 | note | The flag of tape was named after the commands it is needed for, and no line took it off again | The sentence stands before the commands, and "Take it off again afterwards" |
| C14 | note | In the slit step, "It settles onto the two ramps" followed a sentence about the measuring page | "The disc settles onto the two ramps" |
| C15 | note | No fault, two observations. In the PDF the wiring drawing fills the page before step 2, so "the picture above" is the page before. And the thin rule under two columns also prints at the head of two pages | No change |
| C16 | note | Three doubts passed to the other reader: the probe at the ESP32's own pin, how the clamp comes off its shaft, and how a plug "with its wires" is joined to the sensor's wires | The first is point H5. Step 1 of the scan head step names the pinch screw, and the paragraph for the old board says to solder the plug's wires to the sensor's three and to sleeve each joint |

**What the third check found right.** The reader of the hardware lines confirmed 22 things against their sources. Among them: where each of the five optical parts sits in a built old head, and that before step 1 is the right moment to take them out. The two numbers of the magnet test, measured on the meshes: the old lid is 125.9 mm long and the scan chamber 34.2 by 41.0 mm. That no metal part comes near powered bare legs in that test, and that no plug or lid of a connected head is handled with the USB cable in. The type and the pin order of J4, the 5 V pin as the end pin of its row, and pin 3 of J5 as ground. The arithmetic of the second breadboard. The old manual's heading, step number and size for cutting the mirror. The 0.2 ms of the firmware's filter, which is 4 readings of 50 µs. And the 2.6 mm between the mirror and an objective focused at 1 m. The reader of the document followed every pointer in the changed lines and found each of them right, checked 214 links and anchors with a script of its own, found the words of the PDF to be those of the page, and looked at eighteen of its pages at full size. It kept the ledger of power and plugs for a first-time builder on a breadboard, in both orders of trying the sensor, and for a builder with the old board who has opened the old head before step 1: no step is reached in a wrong state. It counted the 34 points of the second check again, and found every rating and every change that the table above claims.

**What it did not check.** Neither reader had the real parts or used the web. The gaps round the clamp in point H1 are worked out in the plane from the numbers of the model, not with the clamp placed in the base as a solid, and the thickness of a fingertip is the reader's estimate. Which pole switches an A3144, and how strong the magnet's field is a millimetre or two away, is in neither repository, and no line of the page rests on it. Whether a JST XH plug carries a mark for its first pin was not checked. How the old head sits on the arm, which the new line for point H2 rests on, was worked out by the second reader from the old manual and the old model. The builder whose old head is wired to an old breadboard was followed through the controller step and the scan head step only. The reader of the document saw ten pages of the guide's PDF on contact sheets only, and eight pages of this report's PDF.

**The fourth read.** One more reader, T in the table below, then went over the sentences that the corrections for the third check had changed in the assembly page, the first-light page, the measuring page and the parts list, and over nothing else. It had seen none of the earlier work. It took each changed sentence to its source, as the reader of the hardware lines had done, and it did two things that no reader before it had done. It rebuilt the mirror clamp from the previous build's model, placed it in the base as a solid with its magnet over the hall sensor, once in an empty base and once with the objective in, and measured the gaps round it in steps of 2 degrees and of 1 mm. And it read each changed step once more as a builder who acts on every sentence as soon as it is read. Two of the three points that it rated major each went to one more reader, who was set to refute it.

It made 15 points: three rated major, eight minor and four notes. None was rated a blocker, and none asks for a change to a printed part. The second opinions confirmed T1 as major and rated T2 minor. T3 got no second opinion, because two were allowed. It was checked here against the previous build's board files and manual, and it holds. All 15 points led to a change. Three of them are faults of order: a sentence that should stop the builder stood after the sentence it should have stopped (T1, T2 and T3).

| | Rated | Point | What was done |
|---|---|---|---|
| T1 | major | In the magnet test, the sentences that take a glued magnet out of the clamp stood before the two that say when to leave it alone. A builder whose clamp was a few millimetres off the sensor, and whose second magnet had shown that the sensor works, read "that magnet is in the wrong way up: take it out" first. For a head that once homed, the page then blamed the new sensor, which had just been shown to work. Nothing named the cause that was left: the magnet was not over the sensor. A second reader, set to refute this, confirmed it | The paragraph begins with moving the foot a millimetre or two each way while watching the monitor. The sentences that stop the builder stand before the one that takes the magnet out, and that one now holds only "if the old head never did" |
| T2 | minor after its second opinion | In the point for opening a built old head, the wrist was turned in the last sentence, after the screws were named and the lid had come away. At the arm's zero position the lid is underneath, so the lid and then the three plates with the lenses fall out. And with the lid on top the housing leaves its rail downward | "have the lid on top before you loosen a screw" stands first, and the page says to hold the housing from below before it names the screws |
| T3 | major | On the old controller board the first power, for the flashing, came two sentences before the rule that says which way round the ESP32 and the driver module sit. On a board that was never powered they are in their sockets from the soldering, in either direction. Turned half round, the ESP32 has its 5 V pin on a ground pad of its socket. And both prints that the rule names lie under the parts once they are in | The rule stands first. The page says how to see the direction with the parts in: the ESP32's USB socket points to the edge of the board with the green MOTOR PWR LED, and the module's pin printed EN is at that same end. The reader's sentence named the module's potentiometer there. The page does not, for the reason that section 10.4 gives under "The driver module itself". The flashing follows |
| T4 | minor | "red goes to the 5V end": the print `HALL: 5V GND OUT` does not stand along J4. It starts 4.3 mm past pin 3 and runs away from the connector, so the word 5V stands nearest to the pin of the yellow wire | "red goes on the pin furthest from the print, yellow on the pin nearest the print" |
| T5 | minor | "Solder the plug's wires to the sensor's three and sleeve each joint, as for the header pins": a joint between two wires has the plug at one end and the sensor at the other, so the sleeve has to be on the wire before the iron comes. And a bought plug has wires of its own colours | The heat-shrink goes on first, and the wires are joined by pin and not by colour |
| T6 | minor | "the command that step 1 of 'Build it' names": that step names no command. It points to the first-light page | The paragraph points there itself |
| T7 | minor | "Facing the partition, the coated face would come within 1 mm of the objective": with the clamp in the base as a solid, a mirror turned that way comes down on the corner post there, 23.5 mm before the magnet reaches the sensor. And the page gave no measure of "faces the scan window". Square to the front wall the glass has 3.4 mm to the end wall and 5.6 mm to the objective, and a twist of 10 degrees toward the end wall leaves 1.0 mm | The clamp is turned "with the glass parallel to the front wall" and lowered "that way". The two gaps and the twist follow, and "Facing any other wall, the clamp does not go down to the sensor at all" |
| T8 | minor | The jaws of the pliers fit beside the hub. But the two faces they find are those that the pinch screw goes through, and the hub is slit between them | "Grip it by its two side faces, behind the mirror's pad, and only lightly: the hub is slit, and the jaws close the slit" |
| T9 | note | "It should give `hall=1`" now followed four sentences about the mirror and the objective | "The sensor should now give `hall=1`" |
| T10 | note | With the pliers and a hand over the scan chamber, the foot hides the post and the magnet, and a gap of a millimetre cannot be judged from above. It need not be | "The foot may stand on the post: the magnet lies 0.2 mm inside the foot and the sensor 0.2 mm inside the post" |
| T11 | minor | "pry it out with the point of a knife": the magnet lies 0.2 mm below the face of the foot, in a pocket 0.1 mm wider all round, so a knife finds no edge. And a new clamp is not the end of it, because the mirror is glued to the old one | The page says to cut through the wall at the very end of the foot, which is 0.4 mm thick, and to lever the magnet out from that side. It names the print settings for a new clamp and says that a new clamp needs a second piece of mirror |
| T12 | minor | "under a box or a cup": the loose clamp has one way to lie that is safe and steady, on its back with the mirror up. On either side it lies on an edge of the glass. And a cup does not cover a mirror that sits on a lid 126 mm long | "on its back, lying on the hub and the foot with the mirror up", and "a box over the whole lid" |
| T13 | minor | The first run tells the builder to look at the flag of tape and to take it off. A builder who goes through D1 with the motor on the instrument has no flag | "or at the mirror through the scan window if the motor is on the instrument" |
| T14 | note | From the arm's zero position the lid needs half a turn of the wrist. The previous build's model of the arm stops at 157 and 163 degrees | "or as near to it as the wrist goes" |
| T15 | note | "their plug is in J4 instead" was a statement. No sentence said to push the plug in, or with what power | "push their plug into J4 now instead: the USB cable is still out" |

**What the fourth read found right.** It confirmed 15 things. With the solids: the hub stands 11.0 to 20.0 mm below the rim and 8.4 mm from the end wall, the magnet can be brought over the post with the mirror toward the scan window, in an empty base and with the objective in, and nothing is met on the way down. From the previous build's files: the three sentences about the lid are true of the old head, where only the lid closes the side that the three plates slide in from. The prints `USB` and `EN` are on the old board. Flashing with the ESP32 in its sockets is sound: of the five pins that decide how it starts, four are not connected on the board and the fifth has only the status LED. The 5 V pin is the end pin of its row, with CMD as its one neighbour. The pinch screw can be reached on the old lid. And "about 4.7 V" and "behind a diode" do have a source, the previous build's board notes, which settles point H11. On the eight pages of the PDF where the changes landed nothing is cut off, and the new rule of the layout lets one step run on into the next column, step 4 of the magnet test, which reads in order.

**What it did not check.** Nothing was tried with a hand, pliers, an arm or a board. The jaws of the pliers have assumed sizes. That a hard grip cracks the slit hub, and that the magnet comes out through the end wall of the foot, are estimates from the shape. How the loose clamp and the old lid lie on a table was worked out by hand, not with the meshes. What the driver module and the hall sensor tolerate, and what is printed on the ESP32 board itself, is from memory, with no source in either repository. The reach of the magnet to the side, "about 2 mm" on the page, is the second reader's own calculation of the field of a disc of 5 × 1.6 mm, with a strength of the magnet that it assumed and the sensor's switching point from memory of its data sheet. The reader did not read this report.

**The fifth read.** On the morning of 6 December a last reader, V in the table below, went over the sentences that the corrections for the fourth read had changed in the assembly page and the first-light page, and over nothing else. It had seen none of the earlier work. It was given the 15 points of the fourth read, so that it could say of each correction whether it answers its point. It took each changed sentence to its source, and it read each changed step as three builders who act on every sentence as soon as it is read: one whose old scan head was never put together, one whose old head is wired to its controller and sits on the arm, and one who has opened the old head before step 1. With scripts of its own it rebuilt the mirror clamp and placed it in the base again, and it went further than the fourth read had gone. It lowered the clamp facing each wall of the scan chamber in turn, with the magnet moved by up to 4 mm to each side. It measured what is left at the end wall when the foot is moved about over the sensor. And it worked out how far to the side the magnet still switches the sensor. The one point that it rated major went to one more reader, who was set to refute it.

It made 9 points: one rated major, six minor and two notes. None was rated a blocker, and none asks for a change to a printed part. The second opinion confirmed V1 as major, "at its lower edge", because the path that leads to it is narrow. The other eight were each checked here against the evidence that the reader gave, and V2 and V5 against the previous build's files as well. All nine hold, and all nine led to a change. The point in brackets is the point of the fourth read whose correction the new point is about.

| | Rated | Point | What was done |
|---|---|---|---|
| V1 | major | (T12) The magnet test tells a builder whose glued magnet is in the wrong way up to take it out and glue it back, into a clamp that carries the mirror. The next step stood that clamp under a box or a cup. Fresh CA glue then cures in a closed space, 10 to 15 mm from the back of a first-surface mirror, which the page forbids in two other places. A hazed mirror cannot be taken off its clamp, so it costs a new clamp, a second piece of mirror and a night. A second reader, set to refute this, confirmed it | Step 5 of the magnet test puts the condition first: "If anything was glued to it today, leave it in the open overnight first: the fumes of fresh CA glue can haze the mirror. Then stand a box or a cup over it." This is the second reader's wording. The first reader's sentence had the cup before the exception |
| V2 | minor | (T2) In the point for opening a built old head, the hand under the housing came one fastener too late, and the screws were named in an order that needs three hands. The two long screws have their heads in the face of the housing opposite the lid, which is underneath when the lid is on top, and their nuts on the lid. Each needs a key from below and a grip on the nut from above. A builder who takes the ear screws out first has both hands on the last long screw when the housing with the lenses comes free | The page says where the heads are, and that the long screws come out first: "that takes both hands, and the ear screws still hold everything". Then the housing is held from below "while the ear screws and the lid come away" |
| V3 | minor | (T7) "Facing any other wall, the clamp does not go down to the sensor at all" holds for the end wall and the back wall, where the glass lands on the rim of the wall. It is false for the partition. There the glass comes down on the corner post by a strip 1.4 mm wide, and with the clamp 1.5 mm or more toward the end wall it passes the post and goes all the way down, with the coated face 0.1 to 0.6 mm beside the post | The sentence was taken out. The sentence before it says which way the mirror faces |
| V4 | minor | (T8) In the pliers step, the sentence that brings the magnet to the sensor stood before the three that say how to do that in the base. And "grip it from above in the flat-nosed pliers" stood one sentence before "only lightly", with a slit hub between the jaws | The sentence for a sensor on the bench stands first and says that it is for the bench. For a sensor in the base: "grip the hub lightly from above in the flat-nosed pliers, by its two side faces, behind the mirror's pad" |
| V5 | minor | (T5) On the old controller board the plug's wires are joined to the sensor's by pin and not by colour, and nothing said how to tell which wire of the plug is pin 1. The only way is to push the plug into J4 and look. For a builder whose old head is still wired to that board, the sentence that takes the old plugs off and the USB cable out stood five sentences further on: until then J4 holds the old sensor's plug and carries 5 V | That sentence now stands directly after "use it". After the sentence about the print: "The plug goes into J4 one way only. Push it in with the USB cable out, mark the wire that lands on the pin furthest from the print, and pull it out again." |
| V6 | minor | (T1) "move the foot a millimetre or two each way": 2 mm toward the end wall leave 1.4 mm with the glass square to the front wall and nothing with a twist of 5 degrees, and with a twist of 10 degrees even 1 mm is contact. What meets the wall is the edge of the coated face. The other three directions have 5.6 to 15 mm of room, and the search does not need the second millimetre on that side | "but only 1 mm toward the end wall" |
| V7 | minor | (T3) In step 4 of the first power-up the pin with the 12 V was still found by its place, "the top pin of the right row". A builder who has just been told to go by the names if they stand otherwise then has no name for the one pin that the probe must keep away from | "The pin across from EN, printed VS or VM, carries the 12 V" |
| V8 | note | (T15) "push their plug into J4 now instead: the USB cable is still out" is true the first time. A builder whose sensor turned out dead comes back to this step with a new plug, and with the cable in | A condition in place of a statement: "with the USB cable out" |
| V9 | note | (T1) The checks below the list end with "A sensor that still answers to neither face of a magnet is dead." A builder with a glued magnet and no second one is sent to those checks one sentence before the sentence that says a dead sensor cannot be told from a magnet that is in the wrong way up | "neither face of a loose magnet" |

All nine are about what the corrections for the fourth read had put on the page, which is what the read was set to find. The gravest, V1, is of another kind: a remark that those corrections had passed over. The fourth reader had written it at the end of point T12, for one kind of builder only: a cup over a mirror whose glue is fresh keeps the fumes in. The correction for T12 changed how the clamp lies and what covers it. It changed no sentence for the fumes.

**What the fifth read found right.** It confirmed 18 things. With the solids again: the 3 mm and the 5 mm of the pliers step and the 1 mm that a twist of 10 degrees leaves (3.37, 5.57 and 0.90 mm, with contact near 15 degrees). A foot that stands on the post touches only the top of the post, with 0.4 mm between the magnet and the sensor, and the sensor's legs lie 0.7 mm below the foot. The magnet's reach of "about 2 mm" to the side is on the safe side: by the reader's own calculation of the field it is 2.4 to 3.0 mm. The paragraph that follows a missing `hall=1` stands in the right order for all three builders, with and without a second magnet: both sentences that stop the builder come before "take it out". The wall at the end of the foot is 0.4 mm thick and 1.8 mm high, with 1.2 mm of plastic behind the magnet. From the previous build's files: the lid has to leave an old head first, and the slot for the rail is open toward the lid. The print beside J4 stands where the page says. The check of the old board before its first power is sound: the USB end of the ESP32 and the driver's EN pin are both at the edge with the green MOTOR PWR LED, and the board's red STATUS LED is at an edge that neither part can face. The loose clamp lies steady on its back, on the rear edge of the hub and the end of the foot, with the glass 12.9 mm above the table. And on the six pages of the PDF that it looked at nothing is cut off.

**What it did not check.** Nothing was tried with a hand or with real parts: the knife at the foot, the pliers on the hub, the screws of the old head, the plug in J4. Whether the housing slides off its rail under its own weight, and whether the wrist stays where it is turned with the servo power off, is not known. Which side of the old head is up when the arm stands at its zero position was taken from the fourth read, and the page no longer rests on it. That a 3-pin JST XH plug goes into its header one way only is from the previous build's manual, which calls the board's connectors keyed, and from the reader's memory of the part. The strength of the magnet and the switching point of the sensor are from memory as well. The driver module was left open on purpose (section 10.4). The reader did not read this report, and it did not look at the base for the 300 lines/mm grating.

**After the fifth read's corrections.** The nine corrections went into the pages as the two readers wrote them, with the three changes of wording that section 10.4 lists. Each changed step was then read here once more from its first sentence, for each of the three builders, and the guide was laid out again. It keeps its 28 pages, and on the four pages where these changes landed nothing is cut off. No picture and no part changed.

**The reading ends here.** No further reader was set on these nine corrections. That is a decision and not a finding. Every read so far has found faults. The last three each read only the corrections of the read before, and they found 28 points, then 15, then 9, each time with one that a second reader confirmed as major. So these nine cannot be taken to be free of faults either. But the points have become fewer and narrower with each read, the nine changes are short, and what is still wrong in these steps will show sooner with the parts in the hand than in one more reading. If a step does not work on the bench as it is written, the page is what needs correcting.

### 10.6 The tenth revision

On 6 December the printed base, the lid and the motor on its plate were on the bench, and one thing came back from there: the hall sensor could not be put in.

**No hand reaches the post.** The scan chamber is 34 by 41 mm in plan, and the top of the post, where the sensor was to lie in its pocket, is 37.5 mm below the rim. The sensor is 4 mm wide, with three wires on it. It was to be seated in that pocket, pushed against its end, checked for height with a blade and glued, all of it down there. The readers of section 10.5 had come close to this. One found that a finger does not fit beside the hub of the mirror clamp at that depth, and the magnet test got a pair of pliers for it (point H1). That was answered for the clamp only. None of the readers had a base in the hand, and the sensor itself still had to be glued in at the bottom of the chamber. With the printed base on the bench, the report was that this is all but impossible. Two questions came with it. Could the sensor's module come out and go back in with screws? Or could the camera do the homing, so that no sensor is needed?

**The sensor moved onto an arm.** The answer to the first question is a small print that hangs from the motor plate into the scan chamber (section 6.4). The sensor is soldered, glued into the arm's tray and tried against the magnet on the bench, first with the arm in the hand and then with the arm on the plate. The scan head, which is the motor plate with the motor, the mirror clamp and now the arm, goes into the base as one piece and comes out again with three screws. The arm comes off the plate with one.

**What changed in the files.** One print file is new, `hall_arm.stl`. One changed, `motor_plate.stl`: it has one more hole, a six-sided pocket for an M3 nut in its underside, and chamfers on the edges of its notch. The base and the lid, in both grating versions, are byte for byte what they were, so a base that is already printed stays good. Its post and the hole for the wires are still there and are not used. The arm passes the post with 1.4 mm, the foot of the clamp passes 1.0 mm over it, and the hole gets a piece of dark tape from outside. The parts list gained one M3 × 8 screw and one M3 nut. `build.py` lost the lowering of the sensor onto its post and gained four checks: the arm is slid onto the plate, the scan head is lowered in as one piece, the sensor has to sit where the magnet passes, and its joints have to have room (section 10.1). Both grating versions pass.

**Home moved.** On the post the magnet met the sensor 40° before the working position. The arm stands at the back wall, and there the magnet meets the sensor 99.4° before it. The firmware's own `home_pos` of −711 stands for the 40°, so the controller is given the new number once: `CFG home_pos=-1767`, then `SAVE` (section 7). During a scan the mirror turns 10° to each side of its working angle, so the magnet never comes nearer than 89° to the sensor.

**The camera could do the homing, and the sensor stays.** The second question has a yes for an answer, with the firmware as it is. It moves the mirror without a `HOME`, and `ZERO` gives the present position the number 0. A program on the PC can step the mirror round, find in the picture the two positions where the view enters and leaves the scan window, go to the middle between them and send `ZERO`. What that costs: a lit scene in front of the window, a program that has to be written and trusted before anything else works, a search after every power-up, and a mark that is the soft edge of a window. By estimate that mark is good to about half a degree, where the firmware's own page says of the sensor that the middle of its window repeats to a microstep. That is not clearly better than a sensor that now goes in with one screw. So the design keeps the sensor, and the first-light page describes the camera's way as an option for a head without one (part D4).

**The arm was drawn twice.** The first arm went out as a print file in the afternoon. Its trough for the three sleeved joints was 6.4 mm wide. It had been drawn round joints of 2.0 mm, and it passed every check with them. Joints soldered and sleeved by hand can be thicker than that, and three that do not fit side by side ride up on one another into the path of the clamp's foot. So the arm was drawn again that evening. The trough of the second arm and the opening behind it are 8.1 mm wide, for joints of up to 2.6 mm each, and the step gives the limit as something to measure: 7.8 mm across the three. To make that room, the lower part of the web and the tray moved 0.45 mm toward the partition, which leaves 1.0 mm beside the corner post there. The pocket did not move, so the sensor is where it was, and the home angle with it. The flange grew from 3 to 4 mm. An M3 × 8 now ends flush with the underside of the plate, and an M3 × 10 put in by mistake ends about 1.5 mm from the path of the mirror's corner, where under the first arm it ended 0.7 mm from it. And the back of the tower was set forward where the cable tie goes round, so that the wires under the tie do not stand out behind the arm. A first arm that is already printed is good for a sensor whose three joints measure 6.4 mm or less across. The two arms are told apart by the flange ([PRINT_LIST.md](../cad/PRINT_LIST.md)).

**What that taught.** Two things, and both are rules now. Nothing is glued or soldered inside the base (section 6.1, rule 14): a part that needs fingers, glue and a look from the side is put on its carrier on the bench. And a stand-in for something made by hand is drawn at the largest size the builder is allowed, not at a typical one. The build now draws the joints at the 2.6 mm that the step allows, and stops if they do not fit (section 10.1).

**An independent check was started and returned nothing.** In the afternoon four readers were set on the first arm, each with a question of its own: the solids and their tolerances, the builder's hands, the magnet with the firmware and the wiring, and the print. The account's usage ran out before any of them reported, so that run gave no finding and no judgement. Two of them, the reader of the solids and the reader of the hands, had saved their scripts and the numbers those gave, and these were read here afterwards. They are numbers without a reader's judgement, and they are about the first arm. Both found the build's own gaps again, 0.6 mm to the back wall, 1.4 mm to the old post, 0.73 mm to the motor and 1.5 mm under the foot, and no contact while the arm is slid on. Four of their numbers led to a change:

| What the saved numbers show, for the first arm | What was done |
|---|---|
| With the trough printed 0.2 mm narrow, three joints of 2.0 mm lie 0.8 mm below the top of the tray. At 2.2 mm they stand 0.3 mm above it, and at 2.4 mm they touch the foot of the clamp | The second arm, and a limit in the step that calipers can check |
| Under the cable tie, wires 1.0 mm thick keep 0.3 mm from the back wall just under its rim. Wires of 1.3 mm touch it, and wires of 1.5 mm press on it | The back of the tower is set forward under the tie |
| An M3 × 10 in the arm's hole ends 0.7 mm from the turning clamp and mirror, and an M3 × 12 ends 0.5 mm from them | A flange of 4 mm, and "an M3 × 8 and nothing longer" in the step |
| A 2.5 mm hex key on the arm's screw has 2.4 mm to the motor. The holder of a screwdriver bit, 11 mm across, does not fit beside the motor | The step says to tighten the screw with the hex key on its own |

One more of their numbers led to no change. With the scan head pushed 0.3 mm toward the back wall, which is all the play its plate has, the arm still keeps 0.3 mm from that wall. If, on top of that, the walls are printed 0.1 mm inward and the arm 0.1 mm too thick, 0.1 mm is left, and an arm 0.2 mm too thick touches. The arm prints lying on its back, so its thickness there is a count of layers, and the step lowers the head without pushing. Section 12 names the case.

**The second arm and the pages.** The second arm is checked by the build and by measurements of its mesh made here. It is one closed body, and lying on its back it prints with five short bridges, the longest 5.2 mm across the groove, and with nothing that hangs free. It has not been printed, and no independent reader has seen it. The pages for the arm are in the same state. The hall sensor step, the scan head step, the magnet test, the mirror part of the first-light page and the parts list were written again, and each changed step was read here as the three builders of section 10.5, and as a builder who acts on every sentence before reading the next. Fourteen steps for the bench had gone out ahead of the pages, and reading the firmware's page again showed a fault in one of them: it asked for `HOME` without the `ENABLE` that the firmware wants first. Every earlier read of this guide by someone else found more than that, so these pages are to be taken as not yet checked (section 10.4).

**What the bench has shown so far.** The base, the lid, the new motor plate and the first arm are printed. The motor is on its plate, the clamp is on its shaft, and the first arm has been tried on the plate. In the base, the mirror turns to its new home angle without touching the objective. No sensor has been glued to an arm yet, and no mirror has been homed.

## 11. Corrections made along the way

A record of what was wrong at some point and how it was caught. Most of these would have cost a reprint or a confusing first evening.

| What was wrong | How it was caught | What changed |
|---|---|---|
| The 25 mm lens's back focus was guessed at 5.5 mm | Your caliper reading: about 9 mm | The collimator seat and everything behind it moved 3.5 mm |
| The camera's lens holder was assumed tall enough to hold the 16 mm lens firmly | Your caliper reading: 9 mm tall | A lens rest ring was added inside the base |
| The thread cutter silently made a plain bore when the thread length was not a whole number of turns | The objective bore looked smooth in a picture | The cutter now works in whole turns and checks the groove it cut |
| In the first layout the old mirror clamp could not make a full turn without touching a wall | Working out the swing of the clamp before drawing the chamber | The first layout was mirrored, which gave it the same hand as the old head, and a full-turn check was added to the build |
| The slit's seat was first on the collimator side | The 12 mm lens has only 4.0 mm between its barrel and its image | The seat moved to the objective side |
| The scan was planned for 16 microsteps per step | Reading the firmware's defaults: it uses 32 | All scan numbers were recomputed |
| An early hand estimate gave about 340 electrons per pixel | Writing the estimate as a script with named assumptions | The honest figure is 10 to 30 per pixel in 30 ms, and the documents say so |
| The print list said "well under 150 g" | Adding up the part volumes | About 220 g at most |
| A crash in the build script went unnoticed, and the print list stayed stale | The CAD program reports success even when a script fails | The build now ends with `checks passed`, and that line is what counts |
| The core block STLs had open seams at the thread mouths | Loading them in a second program | The lead-in geometry changed, and the build now tests every mesh |
| The filter slot was only 0.3 mm wider than the filter, the port plug only 0.2 mm smaller than its hole, and the opening ahead of the filter clipped the beam slightly | Reading the fits against real tolerances | Slot 0.7 mm wider than the filter, plug 0.4 mm smaller than the port (0.6 mm since the review), opening widened to 12.2 mm and added to the optical model |
| Several statements in the documents were wrong: what the first spectrum looks like, the sign of the home angle, which parts change with the camera standoff height, how even the light is along the line | Reading each document against the model and the CAD | Corrected |

Found by the first round of the independent review (section 10.3). These are the findings that changed a part or a number. Appendix D has all 33.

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

Found by the first half of the second round. Again these are the findings that changed a part or a number. Appendix E has all 29.

| What was wrong | How it was caught | What changed |
|---|---|---|
| The yellow filter was taken to block everything below 495 nm | Figures in the previous build's notes, then SCHOTT's data sheet | Second-order light is counted from 970 nm, not 990 nm. The margin at the red edge is 9 nm, not 29. For 300 lines/mm the usable range is 495 to 970 nm |
| The hall sensor's 12.4 mm board had 12.1 mm between the shelf and the corner post | Moving a model of the old board into place | Shelf 1 mm shorter, which leaves 13.1 mm. The build checks that the piece goes on |
| The gap between the hall sensor and its board was allowed to be "0.9 to 1.2 mm" | Adding up the pocket: at 1.2 mm the sensor's face is 0.2 mm above the shelf | 0.9 to 1.0 mm, and 0.8 to 1.0 mm since the second half |
| The counterbores for the block's hold-down screws let the heads move 0.35 mm, less than the 0.4 mm of the holes | Measuring the solids | Counterbores 6.2 to 6.6 mm |
| The roof of the lens rest ended between two 0.2 mm layers | Cutting the STL into layers | Roof 1.6 mm thick, with its underside on a layer |
| Three cartridge STL files floated 0.03 mm above the bed | Reading the lowest point of each mesh | Each part is dropped by the lowest point of its mesh. All 16 sit on Z = 0 |
| "Under 1%" of the light lost at the ends of the line at 517 nm | A trace with more rays | 1%. The script traces a grid of 400 by 400 rays |
| The beam cleared the hole behind the cartridge "by 0.7 mm" | An independent trace | 1.0 mm. `optics/margins.py` writes the three clearances |
| "This base is a mirror image of the old head" | Working out the hand of both layouts | The same hand. The direction check on the first run stays, for another reason (section 7) |

Found by the second half of the second round. These are the findings that changed a part, a number, or a step that would have gone wrong. Appendix F has all 63.

| What was wrong | How it was caught | What changed |
|---|---|---|
| The first-light page said `HOME` is answered by one more line | Running the firmware's own code against its simulated rig | A table of replies and later events, and the rule to read until `EV HOMED` or `EV HOME_FAILED` |
| No page gave the controller's first power-up | Reading the old firmware's notes: the driver is delivered set for over four times this motor's current | The steps are on the first-light page, and the order of the plugs is on the assembly page |
| The scan loop kept the frame that arrived right after a move | A timing model of a camera that runs freely, and the old protocol's own rule | One frame is thrown away after each move. A scan takes about 40 seconds, not 20 |
| The measure-first page asked for the depth of the slit's foil | Reading the page as a builder with calipers in hand | The request is gone, and "never touch the foil" stands in three places |
| The 970 nm limit was given as if every filter were the same | The tolerance of the filter's edge, ±6 nm, moves the limit by twice that | The limit lies between 958 and 982 nm. The rule is "not beyond 958 nm" |
| The filter was said to pass "about 2%" at 485 nm | The way the table was read between its points did not reproduce the table | About 5%, so 1.5% second-order light at 970 nm, not "under 1%" |
| Smile 4.2 to 8.4 pixels and keystone 2.8, given as if for the whole range | They were worked out 10 nm inside each end | 4.1 to 8.6 and 3.1 at the very ends (2.3 to 4.7 and 1.2 for 300 lines/mm) |
| Pushed home, the hall sensor sat 0.15 mm past its designed place | Probing the pocket in the solid | The closed end of the pocket is the datum, so the base changed. The view is centred once with `CFG home_pos` |
| The hall sensor had 0.2 mm each side in a pocket with a square mouth | Following the step with a solid built from the old CAD | A 45° lead-in at the mouth, 0.75 mm each side. The base changed |
| The hall sensor step glued the board before the sensor's height was checked | Reading the steps in order | The check comes first |
| The spacer for soldering the sensor was "a 1 mm card", the top of the allowed gap | Adding up the pocket | A spacer of 0.8 to 0.9 mm, and a gap of 0.8 to 1.0 mm |
| A failed build left its new STL files on the disk | Running the build with a fault put in on purpose | Every check runs before anything is written |
| "A changed back focus changes the block and the base" | Rebuilding the parts with other values | Four parts change: the base, the core block, the lid and the slit clamp |
| The collimator's rough position was "a 2 mm gap" for any lens | The gap follows the back focus | The measured back focus minus 7 mm |
| "The same shift brings as many columns into use at the blue end" | Working out which wavelengths the sensor then sees | A shift toward the red only loses columns |

Found by the last check. Appendix G has all 21.

| What was wrong | How it was caught | What changed |
|---|---|---|
| The first power-up steps plugged the motor in before the step that needs it unplugged | Reading the two pages in the order a builder would, against the old manual | One order on both pages: motor unplugged, flash, current down, 12 V off, motor in |
| No page gave the wait after the 12 V is switched off | The old manual and the old board's own print | Wait until the green MOTOR PWR LED is dark before touching the motor's plug |
| Setting `HALL_BOARD` did not change the base | Trial builds with a longer and a wider board | The shelf and its ribs follow the board. Up to 13.3 mm long, and up to 17.6 mm wide since the second look |
| `HOME` "takes 3 to 15 seconds" | Runs of the firmware's code with wider hall windows | 3 to about 25 seconds, and a program waits 75 |
| The view was centred with "−711 minus P" every time | The old manual: the present value minus P | The present `home_pos` minus P |
| Cutting the old wall "on the lead side" was said to free the hall sensor | A solid of the old wall: the end of the pocket holds the sensor's body on both sides of the leads | The whole width of the pocket has to go. Unsoldering is the first choice |
| The old wall behind the hall sensor was given as 0.9 mm | The old CAD: 2.5 mm of wall, 1.7 mm of pocket | 0.8 to 0.9 mm between sensor and board, 0.2 to 0.3 mm of play on the shelf |

Found by the second look. Appendix H has all 24.

| What was wrong | How it was caught | What changed |
|---|---|---|
| The tip for unsoldering the hall sensor left a solder bridge from its 5 V lead to ground, and no line said to unplug the sensor first | A literal read-through for a builder whose old head is still wired up, and the old board's design files | Unplug first. The solder is taken off again, and the three joints are tested with a multimeter before the cable goes back in |
| The first power-up sent the reader through the old README "first", and then gave its own steps "in this order" | The old README: another order, and no step that plugs the motor in | The six steps are the order to follow |
| The steps did not say where the meter's ground probe goes | The notes on the old board: the driver module's ground pin is next to its 12 V pin | Ground at pin 3 of J5, and the EN pin is named |
| The rule about the motor's plug stood under a heading that began "Skip this if the controller has already driven this motor" | Reading as that builder | The steps can be skipped, the rule cannot, and the heading says so |
| For a head never assembled, the magnet was to be glued in "working face out" before any page said how to find that face | The old manual: the test needs the flashed controller and the sensor | The scan head step says when and how |
| "Set the clamp 0.5 mm below the plate", with nothing to set it by | The read-through | Two strips of card 0.5 mm thick across the hole in the plate |
| A `HALL_BOARD` with a wrong value ended the build with a Python message, or with no error code at all | Builds with two numbers, with a value in quotes and with a board 23 mm wide | A plain message before any part is made, a limit of 17.6 mm on the width, and an error code for every failure |
| "The top of the shelf comes out 0.1 mm high or low, and the sensor with it" | The solids: the underside of the shelf, which carries the board, is on a whole layer | Only the look across the top changes |

Found by the final check. Appendix I has all 21.

| What was wrong | How it was caught | What changed |
|---|---|---|
| A sensor that still had to be soldered to its board was pointed to the test of the magnet's face, which powers it, before the test for solder bridges | A read-through for that builder | The pointer is gone. The recipe asks for the test first and unplugs the sensor at its end, and the test holds whichever way the sensor was freed |
| "Take the lid off the old head", with no word that on the arm the lid is what holds the head | The old manual's step for mounting the head | Hold the housing while the lid comes away |
| The build's message for a board that is too wide said to file its long edges | Sizes swept through the code: those are always the edges that set the length | The two edges at the ends of the row of leads |
| The measure-first page had calipers on the hall sensor's board before any page said to unplug it | The read-through for a head that is still wired up | The section starts with that line |
| "EN is pin 1 of the socket, and the board's print marks it" | The old board's files: the mark lies under the module | The top pin of the left row, seen from the potentiometer side |
| `HALL_BOARD_LEAD` did not change the shelf, and the build passed with 0.07 mm of board under it | Builds with other values | At least 2 mm, or a plain message |
| A width of 1.4 for 14.0 built a shelf with no wall beside its pocket, and passed | A build with that value | Nothing under 6 mm either way |

Found by the narrow check of those fixes. Section 10.3 has all five.

| What was wrong | How it was caught | What changed |
|---|---|---|
| The warning for a head on the arm ended with the lid off, and the next steps would have been done on a housing loose on the arm | A read-through for a builder whose head is still on the arm | The head comes off the arm first, under the old manual's conditions, and the work is done on the bench |
| The build's message could say "only 2.00 mm" of board under the shelf where 2.0 mm is needed | Trial values just under the 2 mm limit | Rounded down |

Found on the bench on 6 December, and on the way to the tenth revision. Section 10.6 has the whole of it.

| What was wrong | How it was caught | What changed |
|---|---|---|
| The hall sensor was to be glued onto a post 37.5 mm down in a chamber of 34 by 41 mm | The printed base on the bench | The sensor sits on an arm that is made up on the bench and screwed to the motor plate |
| The first hall arm's trough took three joints of 2.1 mm at most, and its checks had passed with joints drawn at 2.0 mm | The numbers that a reader of a cut-off check had saved, and the arm's own mesh | The second arm, with a trough of 8.1 mm. The build draws the joints as thick as the step allows |
| Under the first arm, an M3 × 10 in place of the M3 × 8 ended 0.7 mm from the path of the mirror's corner | The same numbers | A flange of 4 mm, and "nothing longer" in the step |
| The steps for the arm, as they first went out, asked for `HOME` without `ENABLE` | The firmware's protocol page, read again | `ENABLE` stands before `HOME` |

## 12. Risks and open questions

Ordered by how likely each is to matter.

| Risk | What would happen | What is in place |
|---|---|---|
| **Printed M12 × 0.5 threads do not come out usable** | The lenses do not screw in, or wobble | The fit coupon with three clearances, three versions of the core block, PTFE tape for small play, and as a last resort an M12 × 0.5 tap through the tight block |
| **The 25 mm lens's back focus is outside about 8 to 11 mm** | The collimator cannot reach focus | Measure it first. A reading between 8.5 and 10.5 mm means print as it is. Outside that, change one number and rebuild: four parts change, the base, the core block, the lid and the slit clamp. A thread on the lens shorter than 9.0 mm narrows the range from below by as much ([measure_first.md](measure_first.md)) |
| **The signal is weak** | Noisy spectra, long scans | Halogen lamp with a reflector close to the scene, longer exposures, gain, adding pixels. A blazed glass grating would give two to three times more light |
| **The slit's foil sits deeper in its disc than estimated** | The focus positions shift | Any depth from 0 to 1.25 mm is inside the focus travel, and with the face nearer the foil toward the objective that is every depth it can have |
| **The spectrum comes out shifted toward the red, or the filter's edge sits low** | The last columns carry second-order light on top of the signal | The wavelength calibration shows where 958 nm falls. Leave out the columns beyond it (section 5.6). As drawn that costs the last 10 columns or so, and a shift toward the red costs about 3 more for every nm |
| **Stray light from the zero order** | The dark parts of the spectrum look grey | Black print, black flocking or paint inside the camera's lens holder, black tape on the back of the camera board |
| **The lenses cannot hold focus over the whole range at once** | One end of the spectrum is softer than the other | Focus the collimator for the middle of the range. The slit image is 11 pixels wide, so a pixel or two of blur changes little |
| **The film grating is uneven or not flat** | A softer or dimmer spectrum | It is good enough to start with. The glass grating is the upgrade |
| **The camera board differs from its listing** | The camera plate does not fit | Check the hole spacing, board size and component height first. A different hole spacing or board size changes only the camera plate. A different standoff height changes the camera plate, the base and the lid |
| **The motor homes the wrong way round** | The mirror parks facing the wrong way | One setting, `dir_inv`, described in section 7 |
| **`home_pos` is still the firmware's own −711** | After `HOME` the mirror parks about 60° from its working angle, and the picture does not show the scene | The bench test of the scan head ends with `CFG home_pos=-1767` and `SAVE`, and the first-light page asks for it again before the first `HOME` (section 7) |
| **A built old head is opened without its rules** | The lenses for step 1 are inside it, on three plates that slide out of the open side once the lid is off. Its lid carries the motor and the mirror, and on the arm the lid is what holds the head on its rail. A motor unplugged with the 12 V on can kill the driver | The first paragraph of the checklist sends the builder to the three points of the scan head step before the head is opened. The third of them says to have the lid on top before a screw is loosened, and to hold the housing from below |
| **The scan head goes in turned by half a turn** | The motor plate also drops in that way, and two of its three screws still fit. The mirror then strikes the objective | The plate's notched edge, with the hall arm on it, goes toward the back wall, and the step says to check it before the head goes down |
| **The controller has never driven the motor** | With the driver as delivered, the motor gets over four times its current. Plugging the motor in with the 12 V on can destroy the driver | The first power-up steps of section 7 and of the first-light page: current down before the motor is connected for the first time, and 12 V off for ten seconds (on the controller board, until its LED is dark) whenever the motor's leads are touched. On a breadboard the motor's leads get soldered pins, so that none slips out |
| **The driver module has a pin between its two rows, and it goes into a breadboard hole** | In the EN pin's row it holds the driver on while the ESP32 starts. In the VS pin's row it gets the 12 V | Step 2 of the controller: look under the module before it goes in, and bend such a pin outward until it reaches no hole. The first power-up checks that EN reads 3.3 V before the motor is ever connected, and names the pin as a cause if it does not |
| **The frame after a move is not the one to keep** | Neighbouring lines of the picture smear into each other | One frame is thrown away after each move, and a test with one large move shows whether that is enough ([first_light.md](first_light.md#e-what-to-write-yourself), item E6) |
| **A long bridge sags** | Strands hang from the roof of the slit slot where the clamp's nose comes down, or the port is slightly out of round | The nose has 0.6 mm to spare, and the plug is 0.6 mm smaller than the port. The build guide says what to look at after printing and what to scrape |
| **The hall sensor is damaged while its wires are soldered on** | No homing until it is replaced | It is an A3144, a common and cheap part, and the pack of the previous build holds more. The test in section 9 of the assembly page shows whether it switches, and it can be run before the sensor is glued in. A sensor that is already glued in comes out with its arm: three screws for the scan head and one for the arm |
| **A solder bridge or two legs that touch short the hall sensor's wires** | The 5 V of the PC's USB port is shorted as soon as the controller is plugged in | The step spreads the two outer legs, sleeves each joint with heat-shrink, and tests the three wires for a short with a multimeter before they touch the controller ([assembly.md](assembly.md#3-hall-sensor), section 3) |
| **A joint, a drop of glue or the tape stands higher than the tray of the hall arm** | The foot of the mirror clamp passes 1.5 mm over the tray. What stands up into that gap rubs on the foot or stops the mirror | The three joints may measure 7.8 mm across at most, and then lie 0.2 mm below the top of the tray. With the arm on the plate, the mirror is turned a full circle by hand and a bank card has to slide freely between the foot and the tray, before the head goes into the base |
| **The hall arm does not go down beside the back wall** | The scan head stops before its plate is down | As drawn the arm keeps 0.6 mm from the back wall and 1.0 mm from the short post in the corner by the partition, and 0.3 mm from the wall with the plate pushed back as far as it goes. The step says not to push, and what to look for: a wire out of its groove, the tail of the cable tie, a raised spot on the wall (section 10.6) |
| **The hall arm sits a little differently after it has been off the plate** | The middle of the scan moves: a tenth of a millimetre at the sensor is 0.7° of the mirror | The arm is pushed into the corner of the notch every time, and the view is centred again with `home_pos` (section 7) |
| **The lid's key is tight, or comes to stand on something** | The lid does not go down flat. A lid that sits high lets light in over the walls | Every clearance of the key is positive as drawn. The lid step says where the key can come to stand (on the motor plate or on the block, 6 to 9 mm up) and what to scrape. Never pull the lid down with its screws |
| **Light through the slot in the partition** | A faint even haze over the spectrum | A ray trace puts it at less than a millionth of the signal as drawn, and one part in 70 000 at worst (section 10.5). If the dark parts of the spectrum ever look grey, the zero order is still the first suspect |
| **A wire comes out of the breadboard** | A motor lead that slips out with the 12 V on can kill the driver | Pins soldered to the ends of stranded wires, the 12 V taken straight to the driver module's pins, and the motor connected only as the first power-up says |
| **A pad insert goes in crooked, or the iron marks a seat face** | The core block does not sit flat or square | The two pad inserts sit 41 mm down, close to two of the faces the block seats on. The guide asks for a long thin tip and a look at both faces afterwards. The coupon has an insert hole to practise on |

Open questions that only the real parts can answer:

1. Which thread clearance fits your printer.
2. The real back focus of the 25 mm lens and the length of its thread. The depth of the slit's foil does not need to be known, and the foil must not be touched to find out.
3. Whether the camera is the OV9281 the design assumes. The listing's title says so, but its specification table also names a larger sensor. The largest picture size the camera offers settles it: 1280 × 800 is the OV9281.
4. Whether the old scan head was ever assembled, and whether its controller has ever driven the motor (section 7).
5. Where the edge of your filter sits, which decides how much of the far red is clean (section 5.6).
6. The measured wavelength range and resolution, to compare with the model.
7. Whether the three joints of your hall sensor keep to 7.8 mm across, and whether the sensor switches at 1.7 mm from the magnet. Calipers answer the first, and the bench test of the scan head the second (section 10.6).

## 13. What comes next

Your steps, in order, with the page for each:

| Step | Page |
|---|---|
| Measure the 25 mm lens's back focus and thread and the camera board, and check your stock of inserts, screws and the controller's small parts | [measure_first.md](measure_first.md) |
| Order the slit | [bom.md](bom.md) |
| Print the fit coupon, pick the thread, print the parts | [PRINT_LIST.md](../cad/PRINT_LIST.md) |
| Assemble | [assembly.md](assembly.md) |
| First light, then the four focus and alignment steps | [first_light.md](first_light.md) |
| The controller's first power-up, if it has never driven the motor, then the first moves of the mirror | [first_light.md](first_light.md#d-the-scan-mirror) |
| Write the code, one small piece at a time: grab a frame, dark frame, wavelength scale, one line as spectra, move the mirror, scan, white reference, smile | [first_light.md](first_light.md#e-what-to-write-yourself) |

Things worth feeding back into `parameters.py` once the real parts are in hand, so that the model matches the instrument: the measured back focus (`COLL_BFL`) and thread length (`COLL_THREAD_LEN`) of the 25 mm lens, the thread clearance that fitted (`THREAD_CLEARANCE`), and the measured wavelength range.

**Do not skip.** These warnings are on the pages named above. They are repeated here because each one protects a part that is hard to replace, or an evening of work.

- Never let anything touch the slit's foil: no finger, no tool, no caliper rod.
- Never connect or disconnect the motor while the 12 V is on, and wait ten seconds after switching it off (on the old controller board, until the green MOTOR PWR LED is dark). If the controller has never driven this motor, turn its current down before the motor is connected at all (section 7).
- Test the hall sensor's three wires for a short before they touch the controller, and never connect its output wire to 5 V.
- On the breadboard, the 12 V goes straight to the driver module's two pins and never along a long rail.
- Give the controller the hall sensor's place once, before the first `HOME`: `CFG home_pos=-1767`, then `SAVE`.
- After every power-up of the controller: `ENABLE`, then `HOME`, and wait for `EV HOMED` before anything else.
- Use the camera's YUY2 format, not MJPG, and switch its automatic exposure off.
- Set every insert flush with its surface or slightly below, never proud. That matters most for the two in the pad, which the core block sits on.
- Nothing longer than M3 × 10 goes into the slit clamp's insert.
- The hall arm takes an M3 × 8 and nothing longer, and nothing on it may stand higher than the top of its tray.
- The film goes in with its rainbows spreading to the left and right, and the cartridge with the film facing the camera wall.
- Keep the order of the four focus and alignment steps: collimator focus, camera clocking, slit clocking, objective focus.
- Take the lid and the scan head off before the core block is lifted out. The lenses stay in it.
- Print only from the files as they are now, and the base and the lid as a pair from the same set.

Options for later, none of them needed now: the 300 lines/mm glass grating for more light, a 25 µm slit for twice the sharpness at half the light (the same disc, so nothing printed changes), and a galvo in place of the stepper for fast scanning.

## 14. Where everything is

```
parameters.py        every dimension of the design, in one file
optics/              the optical model (Optiland) and its results
  model.py             ray trace: wavelengths on the sensor, resolution, smile, light along the slit
  scan_geometry.py     does the mirror and its window pass the whole beam at every scan angle?
  light_budget.py      how many electrons per pixel to expect
  pupil_sensitivity.py how much the estimated pupil positions of the lenses matter
  margins.py           how much room is left: openings, red edge, focus, depth of field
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
  README.md            the pages in reading order
  img/                 the two hand diagrams of the assembly page
  optics_math/         the math of the optics as a paper, with the scripts for its numbers and figures
  pdf/                 the PDFs: the optics math paper, the assembly guide and this report
tools/               how to set up Python and FreeCAD to rebuild everything
  overhang_survey.py   looks through STL files for plastic with nothing under it
  draw_diagrams.py     draws the two hand diagrams of the assembly page (docs/img/)
  pdf/                 turns the assembly page and this report into the PDFs in docs/pdf/
```

| To read about | Go to |
|---|---|
| Which page to read when | [docs/README.md](README.md) |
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

Distances along the main axis, measured from the slit's foil. Negative is toward the scene. The optical axis is 24 mm above the floor of the base, and the floor is 3 mm thick.

| Where | Position |
|---|---|
| Inside face of the scan chamber's end wall | −53.3 mm |
| Motor shaft | −39.2 mm, and 5.0 mm behind the axis |
| The old post in the base, unused: the middle of its pocket | −39.9 mm, 13.0 mm behind the axis. Its top is 13.5 mm below the axis |
| Centre of the mirror's face | −34.2 mm |
| Hall sensor on its arm, the middle of its body | −32.7 mm, 9.7 mm behind the axis. Its face is 14.2 mm below the axis |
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

## Appendix B. Tools, and the order the work was done in

| For | Tool |
|---|---|
| Optical model | Optiland 0.6.3 on Python 3.13, with NumPy and Matplotlib |
| CAD | FreeCAD 1.1.3, scripted in Python and run from the command line |
| Pictures | PyVista 0.49 |
| Mesh and overhang checks | trimesh, with [`tools/overhang_survey.py`](../tools/overhang_survey.py) |
| The two hand diagrams of the assembly page | Matplotlib, with [`tools/draw_diagrams.py`](../tools/draw_diagrams.py) |
| The PDFs of the assembly guide and of this report | pandoc and headless Chromium, with [`tools/pdf/build.py`](../tools/pdf/build.py) |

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
13. The fixes and this report were reviewed in the first half of a second round. Its findings were checked and fixed, everything was rebuilt and published once more, and this report was revised again.
14. The first half's fixes, the optics, the numbers on the other pages, the mirror instructions and the build pages as a builder reads them were reviewed in the second half. Its findings were checked and fixed, the base and the pictures were rebuilt, and this report was revised a third time.
15. The fixes of the second half were checked once more by three checkers, the last check of section 10.3. Its 21 findings were checked and fixed. The code of the hall sensor's shelf changed, no part did, and this report was revised a fourth time.
16. The fixes for those 21 were given a second look by four checkers. Its 24 findings were checked and fixed. The shelf code, the build script and the picture script changed, no part did, and this report was revised a fifth time.
17. The fixes for those 24 were checked a last time by four checkers, the final check of section 10.3. Its 21 findings were checked and fixed. The shelf code and the build script changed, no part did, and this report was revised a sixth time.
18. The fixes for those 21 were read by two more checkers, the changed lines only: the narrow check of section 10.3. Its five findings, all minor, were checked and corrected. Three messages of the build script changed, no part did, and this report was revised a seventh time.
19. Those five corrections were read by two more readers: the last read of section 10.3. Its eight findings, all minor once the one rated major had its second opinion, were checked and corrected. No code and no part changed, and this report was revised an eighth time.
20. The first parts were printed, and the bench showed two things to change: the block could not be lowered in with its objective, and nothing should have to be sent out to be made. The partition got its slot, the lid its key, and the hall sensor a seat that needs no board. Both grating versions were rebuilt. Three independent readers checked the new base and lid (section 10.5), and the print files were compared with a fresh build. The pictures were drawn again, one for each step of the assembly, the assembly page was written again, the controller moved onto a breadboard, and this report was revised a ninth time.
21. The new assembly instructions were read by two independent readers, one for the hall sensor and the controller and one for the mechanical steps (section 10.5). Their 25 points were checked and corrected. The assembly page, the first-light page, five step pictures, the cut top view for both gratings and the wiring drawing changed, and no part did. A third reader, who was to go through the guide as a first-time builder, was cut off when the account's usage ran out.
22. Two more independent readers went through the corrected guide: one read the PDF from its first page to its last as a builder, the other checked the corrected lines (section 10.5). Their 34 points were checked, and thirty led to a change: in the assembly page, the first-light page, the measuring page, the parts list, the CAD notes and the layout of the PDF. No picture and no part changed.
23. Two readers who had seen none of the earlier work went through the lines that the second check had changed, and nothing else (section 10.5). Their 28 points were checked, and twenty-five led to a change: in the assembly page, the first-light page, the measuring page, the parts list, this report and one rule of the PDF's layout. No picture and no part changed.
24. One more reader went over the corrections of that third check, with the mirror clamp placed in the base as a solid (section 10.5). Its 15 points were checked, and all led to a change in the assembly page or the first-light page. No picture and no part changed.
25. A last reader went over the corrections of that fourth read, with the clamp in the base as a solid once more (section 10.5). Its 9 points were checked, and all led to a change in the assembly page or the first-light page. No picture and no part changed. The reading of corrections ended there.
26. With the printed base on the bench, the hall sensor could not be glued onto its post, and the question came whether the camera could do the homing instead. The sensor moved onto an arm that is screwed to the motor plate, and the camera's way was written down as an option. The motor plate got one more hole, and the base and the lid did not change. An independent check of the first arm was cut off when the account's usage ran out, and returned nothing. From the numbers that two of its readers had saved, the arm was drawn a second time on the same day, with a wider trough for joints made by hand. The build got four checks for the arm, the pictures were drawn again, the hall sensor step, the scan head step, the magnet test and the mirror part of the first-light page were written again, and this report was revised a tenth time (section 10.6).

The code is about 5400 lines of Python, and the scripts of the optics math paper are 1500 more. All the pictures and most of the numbers in the documents are written by those scripts, so they can be reproduced with the commands in the top-level [README](../README.md#changing-something). A few numbers are worked out by hand from those results, such as where the zero order lands (6.2 mm) and the fractions of a turn in the tolerance table of section 5.9.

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
| Long-pass filter | A filter that passes light above a certain wavelength and less and less below it. Here it passes half the light at 495 nm |
| Aperture stop | The opening that limits how much light gets through the whole system |
| Pupil | The stop as it appears when looking into a lens from outside |
| Field lens | An extra lens at the slit that steers light from the ends of the line back toward the axis. Not needed here |
| f-number | Focal length divided by the diameter of the opening. A smaller number is a wider cone of light |
| Smile | The slight curve of a spectral line across the sensor |
| Keystone | A slight change in the length of the slit's picture with wavelength. Here it is longest at both ends of the spectrum |
| Datum | A face that another part is positioned against |
| Heat-set insert | A small brass nut that is pressed into a printed hole with a soldering iron |
| Microstep | A fraction of one step of the stepper motor. Here 32 per step, 6400 per turn |
| Hall sensor | A small part that switches when a magnet comes close. Here it tells the controller where the mirror is, once in every turn |
| Hall arm | The printed part that carries the hall sensor. It hangs from the motor plate into the scan chamber |
| Homing | Finding the one known angle of the mirror after power-up. Every position is counted from it |
| Data cube | The result of a scan: a spectrum for every point of the picture |

## Appendix D. The first round's findings, one by one

All 33 findings of the first round of the independent review (section 10.3), in the reviewers' order. M is assembly and fit, P is printability, V is the second look at the printability findings, O is optics.

| | Rated | Finding | What was done |
|---|---|---|---|
| M1 | major | The build guide said the hall sensor and its board come out of the old housing as one piece. They cannot: the leads pass through a closed slot in the old wall | Guide rewritten with two ways to free the sensor. The floor of the new pocket went from 0.8 to 0.6 mm, so the piece slides on even if the shelf's underside sags |
| M2 | major | Six posts had only 1.0 mm of plastic around their M3 insert | Posts enlarged. Every insert has at least 1.6 mm around it. On the base for 500 lines/mm, the post of one camera-wall insert now shows on the outside of the front wall as a rib 2.2 mm proud |
| M3 | minor | The two inserts in the pad sit 41 mm down, each about 5 mm from a wall the block seats against, and the guide did not mention it | Guide: set these two first, with a long thin tip leaning away from the walls, and look at both wall faces afterwards |
| M4 | minor | The core block had 0.5 mm of room beside the lid post behind the partition | 1.0 mm |
| M5 | minor | The block's hold-down holes left it ±0.2 mm to settle against its three seat faces | Holes widened to 3.8 mm, which is ±0.4 mm. Guide: both screws must start by hand, and what to do if one does not. The counterbores for the screw heads were widened in the second round, so that the heads allow it too (Appendix E, F5) |
| M6 | minor | The table ears had 1.0 mm of plastic past the end of each slot | Ears widened to 20 mm: 3 mm past each slot end, and room for a 16 mm washer |
| M7 | minor | The film was to be cut "no larger than 16 × 16 mm", the exact size of its recess | Guide and parts list: about 15 × 15 mm |
| M8 | minor | The back focus range "7 to 12 mm" left no focus travel at either end | See O1 |
| M9 | minor | "The smallest gap around the mirror is 1.0 mm" left out the 0.5 mm between the clamp and the motor plate. The build measured the gap to three parts only, every 15° | The build now measures the gap to every fixed part every 5°, and the text names both gaps |
| M10 | minor | The guide did not say where on the back wall the hall sensor's cable goes up | It does now: where the motor plate has its notch, which is 3 to 10 mm nearer the partition than the edge of the shelf since the shelf was shortened in the second round (4 to 10 mm since the second look: Appendix H, X4) |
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
| O10 | minor | The second-order margin at the red edge, 29 nm, is smaller than shifts that the tolerance table called harmless | Said in sections 5.6 and 5.9 and on the first-light page: do not use columns beyond 990 nm. The second round moved that limit to 970 nm and the margin to 9 nm (Appendix E, R1), and then to 958 nm for any filter within its tolerance (Appendix F, Q1) |
| O11 | minor | The light table had a row for 500 nm, which is not on the sensor | Replaced by 520 nm |
| O12 | minor | The two scripts place the objective's entrance pupil differently | Neither is wrong for its purpose. The scan window keeps 1.9 mm of spare height at the estimated position and 1.1 mm if the pupil were 5 mm deeper, which the design notes now say |

## Appendix E. The second round's findings, one by one

All 29 findings of the first half of the second round (section 10.3), in the reviewers' order. F is the reviewer of the fixes, R is the reviewer of this report. Where the second half corrected one of these fixes again, the row says so.

| | Rated | Finding | What was done |
|---|---|---|---|
| F1 | minor | Three cartridge STL files floated 0.03 mm above the bed, although the pages say every part sits on Z = 0 | The build drops each part by the lowest point of its mesh. All 16 files have their lowest point at Z = 0 |
| F2 | minor | The build guide allowed a gap of 0.9 to 1.2 mm between the hall sensor and its board. At 1.2 mm the sensor's face stands 0.2 mm above the shelf, 0.8 mm from the magnet's path | Guide: 0.9 to 1.0 mm, and the sensor's face must not stand above the top of the shelf. Since the second half: 0.8 to 1.0 mm (Appendix F, B9) |
| F3 | minor | With the thicker corner post of the first round, the hall sensor's 12.4 mm board had 12.1 mm between the shelf and the post. The piece could not be slid straight on as the guide said | The shelf is 1 mm shorter, which leaves 13.1 mm. A stand-in for the board was added to the model, and the build checks that the piece can be lowered in and slid on. That step of the guide was rewritten |
| F4 | minor | On the base for 500 lines/mm, the enlarged post of one camera-wall insert stands 2.2 mm proud of the outside of the front wall, and no page said so | Said in section 6.4, on the CAD page and in Appendix D |
| F5 | minor | The block's hold-down holes allow ±0.4 mm, but the 6.2 mm counterbores around the 5.5 mm screw heads allowed ±0.35 mm. The guide's advice to open a hole with a 4 mm drill would have gained nothing | Counterbores widened to 6.6 mm. The holes are the limit again, and the advice holds |
| F6 | minor | The underside of the new roof of the lens rest was 35.5 mm above the bed, between two 0.2 mm layers | The roof is 1.6 mm thick, and its underside is at 35.4 mm. The overhang tool of that time printed the middle of the layer, 35.5 mm, so it could not show this. It now prints 35.40 (Appendix F, H7) |
| F7 | minor | A comment in `parameters.py` said an insert in a post sits half a post width from each wall. The lid post beside the core block sits 2.15 mm from the back wall | Comment corrected |
| R1 | major | The second-order margin of 29 nm and the rule "not beyond 990 nm" took the filter to block everything below 495 nm. Its edge is a slope: 20% still passes at 490 nm | The filter's data sheet figures are in `parameters.py`, the model counts second-order light from 970 nm, and `optics/margins.py` estimates how strong it is. Sections 5.4, 5.6 and 5.9, the first-light page, the design notes and the optics page were corrected. The second half found that the limit also moves with the individual filter, 958 to 982 nm, and corrected the strengths (Appendix F, Q1 and Q2) |
| R2 | minor | "This base is laid out as a mirror image of the old head" was wrong. It is the same hand, so that was no reason for the motor's direction to change | Corrected in sections 7 and 11 and on the first-light page. The direction check stays, with its real reason |
| R3 | minor | "It works from the PC as it did from the Jetson" claimed more than is known. The previous repository says its firmware has only been run against a simulated rig | Reworded in section 7, in the README, the design notes and the first-light page |
| R4 | minor | Section 10.4 said the slit's drawing could not be opened, while `parameters.py` tagged five slit dimensions as read from a drawing | The five are tagged as read from the listing: they come from the product page and its dimension figure. Section 10.4 says so |
| R5 | minor | Section 5.3 said that section 10.4 names the six estimates. It named four | It names all six |
| R6 | minor | The beam clears the hole in the grating wall behind the cartridge by 1.0 mm, not 0.7 mm | Corrected. `optics/margins.py` writes the three clearances. The other two changed with it: 1.1 to 1.2 mm at the field mask across the slit, and 1.3 to 1.4 mm at the bore behind the slit |
| R7 | minor | "Under 1%" of light lost at the ends of the line at 517 nm came from tracing too few rays. It is 1.1% | The script traces a grid of 400 by 400 rays, and the tables say 1% |
| R8 | minor | The pupil table left out the script's worst cases, which lose more than "a few percent" | Two rows added, and the text says up to 14% |
| R9 | minor | "The beam walks 1.4 mm across the mirror" is the distance from the middle. From end to end it is 2.6 mm | Both are given |
| R10 | minor | The signal-to-noise column is the square root of the electron count and nothing else | Renamed "best possible", with a sentence on read noise and 8-bit output |
| R11 | minor | "The resolution is now exactly 4.0 nm" read like a figure to expect on the bench. It is what the slit sets with perfect lenses | Reworded in section 1 |
| R12 | minor | The previous build's slit was made of two pieces of snap-off knife blade, not of razor blades | Corrected in sections 3 and 8, and in the design notes since the second half |
| R13 | minor | At a back focus of 12 mm the collimator is stopped by the grating wall, not by the end of its thread | Corrected in section 5.9 and in the design notes |
| R14 | minor | "All the numbers in the documents are written by the scripts" said too much, and the README's commands left out three runs | `optics/margins.py` now writes most of what had been worked out by hand: the clearances, the second-order margin, the depth of field and the focus travel. Appendix B says "most", and the README lists every run |
| R15 | minor | The mesh and overhang checks could not be repeated, because their script was not in the repository. The firmware row of section 10.2 named "default limits", which the first-light page does not give | The script is in the repository as `tools/overhang_survey.py`. The row was corrected |
| R16 | minor | "Checks that run on every build" claimed more than `build.py` does: the scan check is another script, 16 STL files take two builds, and the mirror sweep tests named parts and fails on overlap only | Section 10.1 renamed and rewritten, with the script named in each row |
| R17 | minor | The caption of the exploded view named the wrong colours | Corrected |
| R18 | minor | The summary said all five adjustments are locked once made. The objective's focus is set again when the working distance changes | Corrected |
| R19 | minor | The design notes placed the collimator's aperture "in the middle of the lens". The model has it 5 mm behind the lens's front | Corrected |
| R20 | minor | The first-light page called `EV MOVED` a reply. It is an event that comes after the `OK MOVE` reply | Corrected |
| R21 | minor | The insert count left none for the practice holes in the fit coupon | One more M3 and one more M2 insert in section 6.6 and in the parts list |
| R22 | minor | In the PDF, the scan-geometry figure was too small to read, one sentence of Appendix A stood alone on a page, a third of page 1 was empty, and three labels of the exploded view lay over parts | The figure is nearly twice as large, the sentence was moved, the summary table may start on page 1, and the labels were moved |

## Appendix F. The findings of the second half of the second round, one by one

All 63 findings of the second half of the second round (section 10.3), in the reviewers' order. H is the reviewer of the first half's fixes, Q the optics after the fixes, N the numbers on the other pages, C the mirror instructions against the controller's firmware, and B the read-through from the builder's side. Where a reviewer rated a finding major, the second opinion's rating follows.

| | Rated | Finding | What was done |
|---|---|---|---|
| H1 | minor | The check that the hall sensor's piece goes on took the gap between the sensor and its board from the new shelf, so it tested the fit along the path only | The stand-in has the gap the old CAD draws, 0.9 mm (a sensor pushed home in the old pocket has 0.8 mm: Appendix G, S2). The check runs at two heights and also fails with less than 0.2 mm of play up and down. There is 0.3 mm |
| H2 | minor | A build that failed a check had already written every STL and STEP file and the print list. With its output sent to a file it printed none of its own lines | Every check runs before anything is written, and a failed check writes no part file. Each line is printed at once |
| H3 | minor | The sensor has 0.2 mm each side in its pocket. The guide named only the room along the path, and its one remedy was for a different surface | The mouth of the pocket widens by 0.75 mm each side at 45° (the base changed). The step names the 0.2 mm and both places to scrape |
| H4 | minor | The base depends on the old board being 12.4 mm long, with 0.7 mm of room in all, and the measure-first page did not ask for it | New section 3 on that page: measure the board. Up to 12.8 mm fits. The rebuild it offered for a larger board did not work until the last check (Appendix G, V1) |
| H5 | minor | The overhang tool called a bridge a cantilever unless it ran along X or Y of the STL | It also tries the direction that the carrying plastic lies along, so a bridge at any angle is found |
| H6 | minor | The tool's size filter drops a narrow steep overhang completely, however tall it is, although the page said it lists every unsupported patch | Said in the tool's own help and on the tools page. `--all` lists the small patches too |
| H7 | minor | The tool printed spans two cells short, heights at the middle of a layer, and a lowest point of "-0.000" | It prints the height of each underside, spans that count both ends, and 0.000 |
| H8 | minor | "The bridge under the hall sensor's shelf is shorter": it is narrower, and spans the same 15.2 mm | Reworded in section 10.3 |
| H9 | minor | Widening the counterbores thinned the plastic beside them from 1.4 to 1.2 mm and the lip at the top chamfer from 0.6 to 0.4 mm, and no page said so | Said in section 6.4. No part change: 1.2 mm is three printed lines |
| H10 | minor | The caption of the scan chamber picture did not explain the green board and the black sensor that the picture now shows | Caption extended |
| Q1 | major, minor on the second opinion | The 970 nm limit and its 9 nm margin depend on the individual filter. The tolerance of its edge, ±6 nm, moves the limit by ±12 nm, more than the margin | `optics/margins.py` works the limit out for filters at both ends of the tolerance: 958 to 982 nm. The rule on every page is "not beyond 958 nm" (section 5.6) |
| Q2 | minor | `margins.py` read between the points of the filter's table in a way that did not reproduce the table's own points. "About 2% at 485 nm" and "under 1% at 970 nm" were about half the right figures | Read on the double logarithm of the transmission. About 5% at 485 nm and 1.5% at 970 nm |
| Q3 | minor | "The same shift brings as many columns into use at the other end" is wrong. A shift toward the red only loses columns | Corrected in sections 5.9 and 12 and in the design notes |
| Q4 | minor | The measure-first page still gave the old clean range, "495 to 990 nm" | Corrected |
| Q5 | minor | Smile and keystone were said to be for the whole usable range, and were worked out 10 nm inside each end | `model.py` gives both at the very ends: smile 4.1 to 8.6 pixels and keystone 3.1 (2.3 to 4.7 and 1.2 for 300 lines/mm) |
| Q6 | minor | "Any one of the three can use that up" is not true of the collimator row (8 nm against 9), and other shifts of the same size were not named | Section 5.9: the first two rows alone, the third nearly, and also a camera lens 4% short in focal length or a film 1% coarser |
| Q7 | minor | The assembly page gave "a 2 mm gap" as the collimator's rough position whatever back focus was measured | The gap is the measured back focus minus 7 mm |
| Q8 | minor | The collimator's 2 mm of inward travel is stopped by the lens's shoulder as well as by the end of the thread, so it depends on the roughly measured length of that thread | Said in section 5.9, on the measure-first page and in the result file: each 0.1 mm less thread takes 0.1 mm off. A trial build with an 8.6 mm thread passes |
| Q9 | minor | The how-it-works page said the light of a 16 mm objective would miss the collimator. It is lost at the camera lens | Corrected |
| Q10 | minor | "Traces 400 rays" understated the script: it traces a grid of 400 by 400 | Corrected here and on the optics page |
| Q11 | minor | Two clearances changed in the first half without a record, against "no optical number changed" | Recorded in section 10.3 and in Appendix E, R6. The sentence now reads "no result of `model.py` changed" |
| Q12 | minor | A few statements still treated the filter as a wall | Section 5.1, Appendix C and the design notes reworded |
| N1 | major, minor on the second opinion | A changed back focus changes the lid and the slit clamp too, not only the core block and the base | The measure-first page and section 12 name all four parts |
| N2 | minor | Two pages disagreed on which parts change with the standoff height of the camera board, and both left out the lid | The camera plate, the base and the lid, on both pages and in section 12 |
| N3 | minor | The same as Q4 | See Q4 |
| N4 | minor | The design notes still said the previous build's slit was made of razor blades | Corrected: pieces of snap-off knife blade |
| N5 | minor | "Three lenses and the slit in one printed block": the block holds two lenses | Corrected in section 2 and in the README |
| N6 | minor | Appendix B's example of numbers worked out by hand was one that `model.py` writes | Replaced by two that are worked out by hand |
| N7 | minor | The how-it-works page still said every number on it comes from `model.py` | "Most", with the other scripts named |
| N8 | minor | The legend in `parameters.py` listed five tags while eight were in use, 17 values had none, and the height of the motor's boss was a guess that no page named | Legend completed, the 17 values tagged, and the counts in section 5.3 redone. Nothing rests on the boss height (section 10.4) |
| N9 | minor | The overhang tool printed heights at the middle of a layer and called the roof of the lens rest a cantilever, against what the pages say | See H5 and H7. The roof is now listed as a bridge with its underside at 35.40 mm |
| N10 | minor | Section 1 said only the base and the core block changed in the second round. The three cartridge files moved too | Said in section 1 |
| N11 | minor | "One README per folder" did not hold for `docs/` | `docs/README.md` added: the pages in reading order, and three warnings (four since the second look) |
| N12 | minor | The CAD page's table of what the build writes left out the report of the 300 lines/mm build and the meshes kept for the pictures | Added |
| N13 | minor | Three pages of the PDF were more than a third empty | Long tables may now break across pages |
| C1 | major, also on the second opinion | `HOME` is not followed by "a second line". Several `EV HALL` lines come first, it takes 3 to 15 seconds (up to about 25: Appendix G, K3), and it can end in `EV HOME_FAILED` | The mirror part of the first-light page was rewritten: what each command answers at once, what comes later, and the rule to read until `EV HOMED` or `EV HOME_FAILED` (section 7) |
| C2 | major, minor on the second opinion | The scan loop kept the frame that was being exposed during the move, and "about 20 seconds" for a scan was the least it can take, not what to expect | The frame that was on its way is thrown away and the next one kept, with a test. About 40 seconds (section 5.8) |
| C3 | major, minor on the second opinion | No page pointed to the controller's first power-up: flashing it, turning the motor current down, never plugging the motor with the 12 V on | New part D1 on the first-light page, the order of the plugs on the assembly page, and section 7. The order was put right by the last check (Appendix G, K1) |
| C4 | minor | Pushing the hall sensor against the end of its pocket put it 0.15 mm past its designed place, so position 0 ended about 2° of view off, and no page said how to trim it | The closed end of the pocket is the datum (the base changed). "Centre the view once" on the first-light page gives the trim |
| C5 | minor | The pages did not say that `ENABLE` must come first, or that homing is lost on `DISABLE` and on a reset | Said, with what `STATUS` shows |
| C6 | minor | Windows needs that the pages left out: the driver for the board's USB chip, the `pyserial` package, and how to keep DTR and RTS released | New part D2, and a `pip install` line at the top of the page |
| B1 | major, minor on the second opinion | The hall sensor step glued the board before the only check of the sensor's height | The look across the top of the shelf comes before the glue |
| B2 | major, also on the second opinion | The same as C3, and the pages took for granted a scan head that the previous repository says had not been built | See C3. The assembly page says what to do if the sensor or the scan head was never put together, with links to the previous build's manual |
| B3 | major, minor on the second opinion | The first spectrum asks for a long exposure and some gain before any program exists that can set them | The page says to write that piece first: a live picture with the exposure and gain set by hand |
| B4 | major, also on the second opinion | The measure-first page invited measuring the depth of the slit's foil, with no warning that the foil must not be touched | The request is gone. "Never let anything touch the slit foil" is on that page, in the plan and in the index of the documents |
| B5 | major, minor on the second opinion | The target for camera clocking had no distance, and a thread is too thin to show well | A strip of dark tape 15 to 20 mm wide on white paper, about 1 m away |
| B6 | major, also on the second opinion | The same as C2 | See C2 |
| B7 | minor | The hall sensor step had no picture, and no picture named the features of the base that the text uses | New picture `hall_shelf.png`, and names on the cut top view |
| B8 | minor | "Cut the old wall" is harder than described, and the text stopped before the sensor and board were free | Rewritten: a small saw, which side to nibble away, and how the last strip slides out (rewritten again after the last check, which found that this does not free the sensor: Appendix G, S1) |
| B9 | minor | The "1 mm card" used as a spacer aims at the top of the allowed gap, and this report said "1 mm" | A spacer that the calipers read as 0.8 to 0.9 mm, and a gap of 0.8 to 1.0 mm |
| B10 | minor | The step did not say what to hold the piece with or where the glue goes | Tweezers or long-nose pliers, and glue in the corner between the edge of the shelf and the board |
| B11 | minor | The parts list called PTFE tape optional although every lens step uses it, left out several tools, and listed an item that no step uses | The tape is needed. The tool list is complete, and the unused item is marked as such |
| B12 | minor | The stand-in slit was offered as the way to build before the slit arrives, and no page said how to make or fit it | Four steps on the assembly page. The two blade pieces need square ends |
| B13 | minor | The same as N4 | See N4 |
| B14 | minor | The same as N2, in this report | See N2 |
| B15 | minor | A reader of only this report would miss the warnings that stand on the other pages | New list in section 13, "Do not skip" |
| B16 | minor | The summary said all 62 findings were dealt with. That the latest fixes had not been reviewed was said only in 10.3 and 10.4 | Said in section 1 |
| B17 | minor | Two pictures appeared on no page, and the README's opening picture had no names | Both pictures are on the assembly page, and the opening picture carries names |
| B18 | minor | The mirror part left out the failure event and the lines a program has to skip | See C1. A program skips every line that does not start with `OK`, `ERR` or `EV` |
| B19 | minor | Measuring the back focus: the calipers cannot rest on the lens while the image is being judged | The image is found on a card, and a strip cut to fit the gap is measured |
| B20 | minor | The rough position of the objective was given as a distance, with nothing to rest the calipers on | Three and a half turns back from where its head stops against the block |
| B21 | minor | The two clocking steps gave no "good enough", and one did not repeat the advice on the lid and on shading | Within 2 or 3 rows, and within 2 or 3 pixels. The advice stands at the head of part C |
| B22 | minor | The free-turn check of the mirror was made before the scan head goes into its chamber, where the small clearances are | A second check through the scan window once the head is in |

## Appendix G. The findings of the last check, one by one

All 21 findings of the last check (section 10.3), in the checkers' order. K is the checker of the mirror and controller instructions, S the checker of the hall sensor step, V the checker of the numbers of this report.

| | Rated | Finding | What was done |
|---|---|---|---|
| K1 | major, minor on the second opinion | The assembly page plugged the motor in and switched the 12 V on, and only in its next line pointed to the first power-up steps. The first of those needs the motor unplugged with the 12 V on, so a reader who took the lines in order would have pulled the motor's plug under power | The pointer comes first on the assembly page. Part D1 of the first-light page runs in one order: motor unplugged, flash, current down, 12 V off, motor in, first commands |
| K2 | major, minor on the second opinion | "12 V off first, then the motor's plug" left out the wait that the old manual asks for: until the supply has drained and the green MOTOR PWR LED is dark | The wait is on both pages, with ten seconds as a rule of thumb where there is no LED |
| K3 | minor | `HOME` can take longer than "3 to 15 seconds": about 20 seconds with a wide hall window in runs of the firmware's code. The firmware itself gives up after 60 | "From 3 to about 25 seconds", and a program waits 75 seconds before it gives up, as the old client does |
| K4 | minor | For a scan head that was never assembled, the page pointed to steps 2 to 4 of the old manual. Step 4 puts the clamp on the shaft, and the clamp does not pass through the motor plate | Steps 2 and 3 only. The clamp's pinch screw and its nut are named in the step here, and the old manual's note on motor screws that are too long is carried over |
| K5 | minor | The short list of first power-up steps left out where the voltage is measured, the check of the driver's EN pin, that only one program can hold the port, and `REBOOT` after the 12 V has come on | All four are on the page, and a multimeter is on the list of tools |
| K6 | minor | "Send nothing else" while `HOME` runs was wrong for `STATUS`, `STOP` and `DISABLE`, and no page named a way to stop the mirror | The page says what is refused while homing, that `STATUS` still answers, and that `DISABLE` stops the mirror at any moment. `STOP`, `SAVE`, `REBOOT` and the changing of a setting are in the table of commands |
| K7 | minor | The page said that `wait_for()` in the old client does all the reading rules. It does not stop when the board restarts | The page says what `readline()` and `wait_for()` do, and that your own loop has to stop on `EV BOOT` |
| K8 | minor | Centring the view by "−711 minus P" is right the first time only. The template also held a typographic minus sign, which the firmware rejects if it is pasted | The present `home_pos` minus P. The only command left in that passage is the worked example, in plain characters |
| K9 | minor | A scan made of single moves loses the full motor current that the firmware's own `SCAN` keeps between lines: the current eases down to half after 0.44 s at rest | Said in part D4, with the setting that prevents it, `ihold` |
| S1 | minor | Cutting the old wall away below the leads does not free the sensor. The end of the old pocket holds the sensor's body on both sides of the leads, 0.3 mm from them | The wall has to go across the whole width of the pocket, and it can only be reached from the inside face. Unsoldering is now the first choice |
| S2 | minor | The old wall behind the sensor is 0.8 mm thick, not 0.9. The 0.9 mm is how the old CAD draws the sensor, 0.1 mm off the floor of its pocket | "0.8 to 0.9 mm" between sensor and board, and 0.2 to 0.3 mm of play on the shelf. The comment in `parameters.py` is corrected |
| S3 | minor | The top of the shelf, which the height check looks across, is 13.5 mm above the bed, between two 0.2 mm layers. Printed 0.1 mm low, it makes a correct sensor look proud | The step allows a hair, and lets the gap between sensor and board decide |
| S4 | minor | "12.4 mm long, measured the way the sensor's leads run" can be read as the 14.0 mm direction, along the row of leads | Both dimensions are named by the board's edges |
| S5 | minor | The old sensor is about 10 mm from the nearest edge of the old housing, not 14 | Corrected |
| V1 | major, also on the second opinion | The measure-first page said to set `HALL_BOARD` and rebuild for a larger board. The base did not read that value, so the build failed its own check and wrote nothing | The end of the shelf and its ribs follow `HALL_BOARD`. A board up to 13.3 mm long can be given room, and a longer one stops the build with a message. The build now also ends with an error in that case (up to 17.6 mm wide as well since the second look: Appendix H, X5) |
| V2 | minor | The same as K1, found from the side of this report | See K1 |
| V3 | minor | The same as S2 | See S2 |
| V4 | minor | The measure-first page still gave 970 nm for the extra red columns of the larger sensor, while this report said that every page has the 958 nm rule | "They start at 961 nm, beyond the 958 nm limit" |
| V5 | minor | The foil warning was not in the plan, although this report said in three places that it stood there | It is in the plan, at the step that orders the slit |
| V6 | minor | The index of the documents said that the base and the core block had changed during the reviews. Every part but two had | Corrected |
| V7 | minor | Rule 11 on the design-notes page listed three of the build's four checks | The sentence of section 6.1 |

Three smaller points that the numbers checker noted without counting them were put right as well: the tables of results now give the 958 nm limit beside the range of a filter at exactly 495 nm, the parts list and the how-it-works page say 3.85 mm of slit in use where they had 3.8, and the diameter of the motor's boss is tagged as measured in the last build, which is where it comes from.

The last fixes also made five additions that came from no finding: the note on `EV FAULT code=drv_reset` after every `ENABLE`, the note on the order of USB and 12 V on later days, the names J3 and J4 for the two plugs on the assembly page, a new caption for the picture of the hall sensor step, and the tip to melt the hall sensor's three joints under one blob of solder. The second look found the first four right, and the fifth harmful as it was written (Appendix H, L1 and X1).

## Appendix H. The findings of the second look, one by one

All 24 findings of the second look at the last check's fixes (section 10.3), in the checkers' order. T is the checker of the controller instructions, L the literal read-through, X the checker of the shelf code and the hall sensor step, and W the checker of this report.

| | Rated | Finding | What was done |
|---|---|---|---|
| T1 | minor | Part D1 of the first-light page sent the reader through three sections of the old firmware README "first" and then gave its own list "in this order". The README runs in another order and has no step that plugs the motor in | The six steps are the order to follow. The README is named for more detail, with the two differences |
| T2 | minor | The assembly page gave only the green LED as the sign that the 12 V supply has drained. A controller on a breadboard has no such LED | Both places give the ten seconds for a breadboard, as part D1 does |
| T3 | minor | The step that turns the motor current down did not say where the meter's ground probe goes. The driver module's own ground pin is next to its 12 V pin, and the step is done with the 12 V on | Ground is taken at pin 3 of J5, or at the ground rail of a breadboard, and the step says why not at the module |
| L1 | major, also on the second opinion | The hall sensor step never said to unplug the sensor, so a builder whose old head is still wired up would cut and solder on a part connected to 5 V. Its tip for unsoldering, one blob of solder across the three joints, joins the sensor's 5 V lead to ground, and no line said to take it off again | The step starts by taking the controller off USB and 12 V and unplugging the sensor and the motor. The blob is taken off with desoldering braid or a solder sucker, the leads are soldered back one at a time, and the three joints are tested with a multimeter before the cable is plugged in again |
| L2 | minor | For a head that was never assembled, the magnet was to be glued into the clamp "with its working face out" before any page said how that face is found. The old manual's test needs the flashed controller and the sensor | The scan head step says when to find the face and how, and the hall sensor step points to it |
| L3 | minor | The same as T3. Also, the check of the driver's EN pin did not say where that pin is or what a wrong reading means | EN is pin 1 of the driver's socket. A reading near 0 V means that the resistor which holds the driver off is missing |
| L4 | minor | The assembly page plugged the motor and the sensor in with the 12 V off, and part D1 with the USB cable out as well. For the wait, the same as T2 | The assembly page pulls the USB cable too |
| L5 | minor | The rule about the motor's plug and two notes for every later day stood under a heading that began "Skip this if the controller has already driven this motor" | The heading says that the six steps can be skipped, and that the rule and the notes are for everyone |
| L6 | minor | Part D1 has the reader flash the controller and send commands before part D2 says how to find the port, and it did not name the program to send them with | D1 points ahead to D2 and names the two programs |
| L7 | minor | "Set the clamp on the shaft so that its top is 0.5 mm below the plate" gave no way to set half a millimetre | Two strips of card 0.5 mm thick, laid across the hole in the plate, for both kinds of head |
| L8 | minor | The lists of tools and screws lacked what the rewritten steps ask for: a small screwdriver for the potentiometer, a file, and the nut and the screw of the clamp for a head that was never assembled | Added, together with the braid, the magnifier and the card strips of the new steps |
| X1 | major, also on the second opinion | The solder bridge of L1, found from the old board's design files: pads 1.05 mm wide and 1.27 mm apart from centre to centre, so 0.22 mm between them, 5 V on one and ground on the next, and no fuse between the USB port and the sensor | See L1 |
| X2 | minor | A `HALL_BOARD` typed with two numbers built every part and then stopped with a Python message. A value in quotes ended the build with no error code. The limit quoted for a board that is too long was rounded up to the length that had just been refused | `HALL_BOARD` is checked before any part is made, with a plain message. Any error ends the build with an error code. Limits are quoted rounded down. The measure-first page says which of the three numbers to change |
| X3 | minor | The script that draws the picture of the hall sensor step did not follow the new rule for the end of the shelf. After a rebuild for a longer board it would have drawn the lowered piece inside the corner post | It uses the same rule. For the old board the picture is as before |
| X4 | minor | After a rebuild for a longer board the numbers of the assembly step no longer hold: the piece slides 2.2 mm onto the shelf, not 3, and the notch for the cable lies further from the shelf's edge | The cable goes up 4 to 10 mm from the edge, which is right for every board, and the measure-first page gives the other numbers |
| X5 | minor | No limit was given for a wider board. At 18 mm a rib stands in the back wall, and at 23 mm the build fails with a clash, not with a message about the board | A limit of 17.6 mm, where a rib would reach the back wall, on the pages and in the code |
| X6 | minor | Section 10.4 of this report said that the sensor comes out high or low together with the top of the shelf. The underside of the shelf, which carries the board, lies on a whole layer | Corrected: only the look across the top changes |
| X7 | minor | `HALL_BOARD` holds the board's size only. The shelf also takes for granted that the sensor sits in the middle of the board's width and at a set distance from its end | The measure-first page asks for both, and names the setting for the second, `HALL_BOARD_LEAD` |
| W1 | minor | The same as X6 | See X6 |
| W2 | minor | Row B8 of Appendix F and one line of section 10.3 still described fixes that the last check had overturned | Row B8 has a note, and the line gives the 0.9 mm as the old CAD's |
| W3 | minor | The order of work in Appendix B stopped at the third revision of this report | Steps 15 and 16 |
| W4 | minor | The last fixes made five additions that came from no finding, and this report did not say so | Listed at the end of Appendix G |
| W5 | minor | The same as X3 and X4 | See X3 and X4 |
| W6 | minor | "The four rows that became findings" of the numbers checker are five rows and four findings | Corrected in section 10.3 |

Six smaller points that the checkers noted without counting them were taken up as well. The `DISABLE` row of the table of commands names the `EV STOPPED` line that follows when the mirror was moving. The unsoldering tip says which of the sensor's leads goes to the square pad, so that it can be told after the board is off. The hall sensor step says that the old head has to be opened. The pen mark on the shaft has only half a millimetre to land on, which the card strips make up for. The measure-first page says that the gap between sensor and board cannot be measured while the sensor sits in the old housing, and that a pin header on the board has to come off.

The second look's fixes again added lines that came from no finding: a close photo before unsoldering, the reading that counts as a bridge ("a few ohms or less"), the screws of the old head's lid, the test of the magnet's face on the controller board, and the order in which the 12 V and the USB cable are taken away in the hall sensor step. The lid's screws and the test of the magnet's face are the old manual's. The final check read all five (Appendix I). It found the reading and the order sound, and the other three in need of more: U1 and J2 there, and a second photo.

## Appendix I. The findings of the final check, one by one

All 21 findings of the final check of the second look's fixes (section 10.3), in the checkers' order. U is the checker of the facts about the old build, J the read-through at the bench, Y the checker of the code and the solids, and Z the checker of this report.

| | Rated | Finding | What was done |
|---|---|---|---|
| U1 | major, also on the second opinion | The hall sensor step said to take the lid off the old head and named its screws, with no word that on the arm the lid is what keeps the housing on the arm's rail | The step says to hold the housing while the lid comes away, and why |
| U2 | minor | The test for solder bridges was asked for only "if you soldered", though cutting the old wall works a knife between the same bare leads | The test is for every way of freeing the sensor, and for a sensor that was never fitted |
| U3 | minor | The recipe for the magnet's face pointed to steps 1 and 2 of the first power-up only, and those do not say how to open the monitor | The recipe gives the command, and says how `STATUS` is sent |
| U4 | minor | "The controller board's print marks" the driver's EN pin: the mark lies between the rows of the socket, under the module | The pin is given by its place: the top pin of the left row, seen from the potentiometer side. The 12 V pin is named as the one to keep off |
| U5 | minor | The step that flashes the firmware pointed to the part on the port, which says neither how to give the port to PlatformIO nor what to do when the upload stops at `Connecting...` | Both are in the step |
| J1 | major, minor on the second opinion | The measure-first page has the reader measure the hall sensor's board, three pages before the line that says to unplug it. On a head that is still wired up and powered, the calipers lie across 5 V and ground | The section starts with that line, and the index of the documents says "measure, cut or solder" |
| J2 | major, also on the second opinion | For a sensor that was never fitted, the step pointed ahead to the test of the magnet's face before the test for solder bridges, and the recipe never unplugged the sensor again | The pointer is gone. The recipe asks for the test for a short first, and ends by unplugging the sensor |
| J3 | major, minor on the second opinion | The same as U1, with the arm's servo power and the Jetson named as well | See U1. Those two rest on other steps of the old manual and were not taken up then. The narrow check took them up (A1, section 10.3) |
| J4 | minor | The test never said what a good reading looks like, and a first-timer can take the meter's sign for "open" for one ohm. A capacitor sits about 1 mm from the joints | The test says to touch the probes together first and what open looks like, and points to the capacitor. The unsoldering tip says to keep off it |
| J5 | minor | The check of the driver's EN pin needs two probes and a held button. No side cutters were listed for the leads of a sensor that was never fitted | A jumper wire on pin 3 of J5 holds the ground probe. The leads are cut as the old manual says. Both tools are on the list |
| J6 | minor | The same as U3 | See U3 |
| Y1 | major, also on the second opinion | The build's message for a board that is too wide said to file "the board's long edges". On any board that gets the message, those set the length | The message and the measure-first page name the two edges at the ends of the row of leads |
| Y2 | minor | `HALL_BOARD_LEAD` moves the stand-in board and not the shelf. The build passed with 0.07 mm of board under the shelf | The build stops with a message unless 2 mm of the board lie under the shelf, and gives the least distance for the lead holes |
| Y3 | minor | "File the board until" the sensor sits in the middle of it: no tolerance, and a way that needs no filing was overlooked | Up to 0.6 mm needs nothing. Beyond that the width in `HALL_BOARD` is set to twice the distance to the farther edge |
| Y4 | minor | A size of zero in another parameter ended with "BUILD STOPPED: height of box too small" and no traceback, as if it were a message about the board | Only an error in the board's size ends that way. Every other error shows the traceback |
| Y5 | minor | `HALL_BOARD` had no lower limit: a width of 1.4 for 14.0 built a shelf with no wall beside its pocket, and passed | Nothing under 6 mm either way |
| Y6 | minor | Section 10.3 said a board 13.37 mm long gave a valid base. The build refuses that length | 13.36 mm |
| Z1 | minor | The same as Y1 | See Y1 |
| Z2 | minor | The same as Y6 | See Y6 |
| Z3 | minor | Three older rows of this report still gave numbers the second look had changed: 3 to 10 mm for the cable, three warnings in the index, and a limit on the board's length alone | Each has a note |
| Z4 | minor | The second look's fixes again added lines that came from no finding, and the report named only the board notes as their source | Listed at the end of Appendix H |

Four smaller points that the checkers noted without counting them were taken up as well. Two photos are taken before unsoldering, because one from outside cannot show the sensor. The first-light page says "the notes" where it had counted two and there are three. No bead of solder may stay on a lead, since the leads go back through a slit 1.1 mm wide. And this report gives the 12 V and the USB cable in the order the pages take them away.

The final check's fixes added three things that came from no finding. Where J5 is on the controller board and which of its pins is pin 3 comes from the old board's files. Ctrl+C to leave the monitor is the old manual's. The two limits in the code, 6 mm for the smallest board and 2 mm of board under the shelf, are choices made here: the second is just under the 2.1 mm that the longest allowed board leaves.
