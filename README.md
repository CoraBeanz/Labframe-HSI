# Labframe-HSI

A small, 3D-printable hyperspectral line-scan camera that sits on the bench and looks at a robot arm (an SO-101) and the things around it. It records a spectrum from 507 to 961 nm for every point of the scene.

It is built to be easy to put together. Two lenses and the slit sit in one printed bore, every part has one face it seats on, and only five things are ever adjusted. It reuses the lenses, the filter, the grating film, the mirror and its motor of the [previous build](https://github.com/CoraBeanz/linescan-hyperspectral-splatting), and the parts and the firmware of its controller. The only part that has to be bought is a 50 µm slit, and nothing is sent out to be made: the hall sensor gets three wires soldered on by hand, and the controller is built on a breadboard.

![Top view cut through the optical axis, with the light path drawn in and the parts named](cad/renders/section_top.png)

*The instrument cut open at the height of the optical axis, seen from above, with its parts and walls named. Light comes in at the top left, turns at the scan mirror, and ends on the camera sensor at the right. Green is 517 nm, red is 740 nm and dark red is 951 nm: both ends and the middle of the range.*

## Status

| Step | State |
|---|---|
| Optical design, modelled in Optiland | done |
| Printable parts, modelled in FreeCAD, with a clearance check | done |
| Order list, print list, assembly and alignment notes | done |
| Independent review in two rounds, with the findings fixed: the geometry, the printability and the optics, then the fixes, the numbers, the mirror's firmware and a builder's read-through. Then five checks of the newest fixes, each of the fixes the one before it led to | done: 204 findings, none a blocker. The last two checks found five and eight, all minor |
| Changes asked for with the first prints in hand: the core block goes in with both lenses in it, the hall sensor needs no circuit board, the controller is built on a breadboard. The new base and lid were checked by three independent readers | done: 13 points, none asks for a reprint |
| The new assembly instructions, checked three times by independent readers: first the hall sensor and the controller, and the mechanical steps, then the corrected guide as a builder reads it, and the corrected lines, then the lines changed after that, and twice more the corrections that the read before had led to | done: 25 points, then 34, then 28, then 15, then 9, none a blocker, none changes a part. All corrected but seven: six need no change, and the small labels inside the step pictures were left as they are. The reading ends there, so no reader has seen the corrections for the last 9 |
| The hall sensor moves from the post inside the base onto a printed arm that is screwed to the motor plate. Asked for from the bench: by hand, nobody can glue the sensor at the bottom of the scan chamber. Two small prints, `hall_arm.stl` and a new `motor_plate.stl`. The base and the lid stay as printed | done: the parts, their checks in CAD ([cad/PRINT_LIST.md](cad/PRINT_LIST.md)) and the assembly pages. A first print of the arm has been tried on its plate. Two independent readers then checked the second arm and the pages: 17 points, none a blocker, none changes a part, all corrected ([docs/design_report.md](docs/design_report.md#106-the-tenth-revision), section 10.6) |
| Printed and assembled | printing has started |
| First light, calibration and scanning code | not yet (yours to write, step by step) |

The plan and what comes next are in [docs/plan.md](docs/plan.md). The whole design in one document, with how it was checked and what is still open, is in [docs/design_report.md](docs/design_report.md).

## What it does

| | |
|---|---|
| Type | push-broom imaging spectrograph with a scan mirror |
| Wavelengths | 507 to 961 nm on the sensor, 0.36 nm per pixel |
| Spectral resolution | about 4 nm (set by the 50 µm slit) |
| One line of sight | 18.2° long and 0.24° thick: 320 mm by 4.2 mm at 1 m |
| Scan | the mirror swings the line ±20°, 179 lines for a full picture |
| Full picture | 40° wide and 18.2° tall: about 730 mm by 320 mm at 1 m |
| Sensor | Arducam B0332 (OV9281, mono, global shutter, 1280 × 800, plain USB camera) |
| Computer | a PC with two USB ports: one for the camera, one for the mirror controller |
| Size | 137 × 65 × 73 mm with the motor and camera on (the base alone is 131 × 65 × 51 mm), about 220 g of filament at most |
| To buy | one slit, about $130 |

## Where to start

1. **Understand it.** [docs/how_it_works.md](docs/how_it_works.md) walks through the light path one part at a time, with the handful of formulas behind the numbers above.
2. **Measure two things** before printing: [docs/measure_first.md](docs/measure_first.md).
3. **Order the slit**: [docs/bom.md](docs/bom.md) lists what to buy and what you already own.
4. **Print**: [cad/PRINT_LIST.md](cad/PRINT_LIST.md), starting with the small fit coupon.
5. **Assemble**: [docs/assembly.md](docs/assembly.md), twelve steps with a picture for each. The same as a PDF for the bench: [docs/pdf/Labframe-HSI_assembly_guide.pdf](docs/pdf/Labframe-HSI_assembly_guide.pdf).
6. **First light, focus and scanning**: [docs/first_light.md](docs/first_light.md).

The reasons behind each design choice are in [docs/design_notes.md](docs/design_notes.md). The math behind the optics, derived step by step, is a paper: [docs/pdf/Labframe-HSI_optics_math.pdf](docs/pdf/Labframe-HSI_optics_math.pdf).

![Exploded view with every part named](cad/renders/exploded.png)

## What is in this repository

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
  build.py             builds every part, checks clearances, writes the files below
  parts/               one script per part
  stl/                 print these
  step/                the same parts as STEP, and the whole assembly
  labframe_hsi.FCStd   the assembly, to open in FreeCAD
  PRINT_LIST.md        what to print and how (written by build.py)
  renders/             pictures (written by render.py)
docs/                plan, explanation, order list, assembly, first light, design report (index in docs/README.md)
  img/                 the drawings that are not views of the CAD model: the hall sensor, the controller's wiring, the glass grating in its cartridge
  optics_math/         the math of the optics as a paper: its source, and the scripts that make its numbers and figures
  pdf/                 the documents that are kept as a PDF: the optics math paper, the assembly guide and the design report
tools/               how to set up Python and FreeCAD to rebuild everything
  overhang_survey.py   looks through STL files for plastic with nothing under it
  draw_diagrams.py     draws the drawings in docs/img/
  pdf/                 turns the assembly page and the design report into the PDFs in docs/pdf/
```

Each folder has its own README: [docs/](docs/README.md), [optics/](optics/README.md), [cad/](cad/README.md), [tools/](tools/README.md).

## Changing something

All dimensions live in [`parameters.py`](parameters.py). Each one is marked with where it came from: a vendor's drawing, listing or data sheet, a caliper measurement, the previous build's CAD or firmware, an estimate, or a design choice. Change a number there and rebuild:

```
python optics/model.py
python optics/scan_geometry.py
python optics/light_budget.py
python optics/pupil_sensitivity.py
python optics/margins.py
freecadcmd cad/build.py
python cad/render.py
```

For the 300 lines/mm version, set `HSI_GRATING=300` and run `model.py`, `margins.py`, `build.py` and `render.py` once more.

`build.py` stops with an error if any two parts overlap, if the scan mirror cannot turn freely, if the hall arm cannot be slid onto the motor plate, if the scan head or the core block with its two lenses cannot be lowered into place, or if an STL is not a closed surface. It runs those checks before it writes anything, so the files in `cad/stl/` are always those of a build that passed. `scan_geometry.py` stops with an error if the mirror or its window clips the beam. Setup instructions for Windows are in [tools/README.md](tools/README.md).

## What this is not

There is no acquisition or analysis software here. The mirror controller's firmware from the previous build is reused as it is. It talks plain text over USB, so a PC can drive it. According to its own repository it has so far only been run against a simulated rig. Reading the camera, calibrating wavelengths and stacking lines into a data cube are left to write step by step, with pointers in [docs/first_light.md](docs/first_light.md).

## License

MIT, see [LICENSE](LICENSE).
