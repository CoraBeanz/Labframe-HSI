# Plan

The goal: a very simple, reliable, 3D-printable hyperspectral camera that sits on the bench and views the SO-101 arm and its surroundings, built from the parts of the previous build, easy to assemble, with well-defined mating surfaces.

The finished design is written up in one place in [design_report.md](design_report.md).

## Steps

| # | Step | Who | State |
|---|---|---|---|
| 1 | Go through the previous build and its parts list. Decide what to reuse | Design | done |
| 2 | Confirm the parts on hand: 500 lines/mm film, the three lenses, the Arducam B0332 USB camera, the NEMA 8 scan mirror | You | done |
| 3 | Optical design in Optiland: which lens goes where, wavelength range, resolution, light along the slit | Design | done |
| 4 | Printable parts in FreeCAD, with an automatic clearance check | Design | done |
| 5 | Scan geometry check: mirror and window sizes over the whole scan | Design | done |
| 6 | Order list, print list, assembly, alignment and first-light notes | Design | done |
| 7 | Independent review in two rounds, with the findings fixed: first the geometry, the printability and the optics, then the fixes, the numbers, the mirror's firmware and a builder's read-through. Then five checks of the newest fixes, each of the fixes the one before it led to ([design_report.md](design_report.md#103-independent-review), section 10.3) | Design | done: 204 findings, none a blocker. The last two checks found five and eight, all minor |
| 8 | Changes asked for with the first prints in hand: the core block goes in with both lenses in it, the hall sensor has no circuit board, and the controller is built on a breadboard. The new base and lid were checked by three independent readers, and the new assembly instructions five times, by eight ([design_report.md](design_report.md#105-the-ninth-revision), section 10.5) | Design | done: 13 points on the base and lid, none asks for a reprint. 25 points on the instructions, then 34 on the corrected guide, then 28 on the lines changed after that, then 15 on the corrections of those, then 9 on the corrections of those 15, none a blocker, none changes a part. All corrected but seven: six need no change, and the small labels inside the step pictures were left as they are. The reading ends there, so no reader has seen the corrections for the last 9 |
| 9 | A change asked for from the bench: the hall sensor moves from a post at the bottom of the scan chamber onto a printed arm that is screwed to the motor plate, so that it is glued, wired and tried on the bench. Two small prints, the arm and a new motor plate. The base and the lid stay as printed ([design_report.md](design_report.md#106-the-tenth-revision), section 10.6) | Design | done: the parts, their checks in CAD and the assembly pages. No independent reader has checked them yet |
| 10 | Measure the 25 mm lens's back focus and thread, and check the camera board ([measure_first.md](measure_first.md)) | You | next |
| 11 | Order the slit ([bom.md](bom.md)). When it arrives: never let anything touch its foil ([measure_first.md](measure_first.md), section 4) | You | next |
| 12 | Print the fit coupon, pick the thread fit, print the parts ([PRINT_LIST.md](../cad/PRINT_LIST.md)) | You | started |
| 13 | Assemble ([assembly.md](assembly.md)). The printed blade slit allows this before the real slit arrives | You | |
| 14 | First light, focus and alignment, and the first power-up of the mirror controller ([first_light.md](first_light.md)) | You | |
| 15 | Basic code: grab frames, wavelength scale, drive the mirror, scan a cube | You | |

## What was decided along the way

| Question | Decision |
|---|---|
| Stepper mirror or galvo for the scan? | The stepper mirror of the previous build, reused whole. The galvo needs its own supply and an analog drive. It can replace the stepper later if speed matters. |
| Which sensor? | The Arducam B0332: mono, global shutter, plain USB. No Jetson. |
| Which lens where? | 12 mm as objective, 25 mm as collimator, 16 mm on the camera. The model shows the 12 mm is the one that works as an objective without a field lens. |
| Buy a slit? | Yes, the one purchase: a 50 µm Thorlabs S50LK. |
| Buy a grating? | No. The 500 lines/mm film is the default. A 300 lines/mm glass grating is a ready option for later. |
| Lens threads: printed or bought holders? | Printed, in one block with the slit seat, so the three are concentric. A fit coupon and three block versions cover printer differences. |
| How does the core block go in? | Whole, with both lenses, the slit and its clamp in it. The head of the objective comes down a slot in the partition, and a key on the lid closes the slot above it. |
| Hall sensor: on a board, or bare? | Bare. Three wires are soldered to its legs by hand, and it is glued into a pocket in a printed arm that is screwed to the motor plate. Nothing is sent out to be made. |
| Controller: a made board, or a breadboard? | A breadboard, with the ESP32, the driver module and the firmware of the previous build. The previous build's own board works as well. |

## After the first build

Things to feed back into `parameters.py` once the real parts are in hand, so the model matches the instrument:

- The measured back focus of the 25 mm lens (`COLL_BFL`).
- The gap between the core block and the collimator's shoulder once it is focused. With the back focus it tells how deep the slit foil sits in its disc, without anything touching the foil: `SLIT_FOIL_DEPTH` is that gap, minus the back focus, plus 7.6 mm.
- Which thread clearance fitted (`THREAD_CLEARANCE`).
- The measured wavelength range and resolution, to compare with [`optics/results/summary_500.json`](../optics/results/summary_500.json).

## Not part of this plan

The longer-term aim, real-time inference of objects and materials from the data, is background only. Nothing here is designed around it or works toward it.
