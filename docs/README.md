# The documents

Read them in this order the first time. After that each one stands on its own.

| Page | What it is for |
|---|---|
| [how_it_works.md](how_it_works.md) | The light path, one part at a time, with the few formulas behind the numbers |
| [measure_first.md](measure_first.md) | Two things to measure and one stock check before a long print, and what to look at when the slit arrives |
| [bom.md](bom.md) | What to order (one slit), what is reused from the previous build, the screws, the tools |
| [PRINT_LIST.md](../cad/PRINT_LIST.md) | What to print and how. Written by `cad/build.py` |
| [assembly.md](assembly.md) | From printed parts to an instrument that scans, in twelve steps with a picture for each. It has the hall sensor (made by hand, no circuit board) and the controller on a breadboard. The PDF for the bench is [pdf/Labframe-HSI_assembly_guide.pdf](pdf/Labframe-HSI_assembly_guide.pdf) |
| [first_light.md](first_light.md) | The first spectrum, the four focus and alignment steps, the scan mirror and its controller, and the list of code to write |
| [design_notes.md](design_notes.md) | Why each choice was made, the numbers, the tolerances |
| [optics_math/](optics_math/README.md) | The math of the optical design as a paper: every number derived step by step and compared with the ray trace. The PDF is [pdf/Labframe-HSI_optics_math.pdf](pdf/Labframe-HSI_optics_math.pdf) |
| [plan.md](plan.md) | The steps of the project and where each one stands |
| [design_report.md](design_report.md) | Everything in one document: the design, how it was checked, what the reviews found, and what is still open. The PDF is [pdf/Labframe-HSI_design_report.pdf](pdf/Labframe-HSI_design_report.pdf) |

The figures of the optics are in [optics/results/](../optics/results/), the pictures of the assembly in [cad/renders/](../cad/renders/), and the two drawings of the assembly page in [img/](img/). Documents that are meant to be read or printed as a PDF are collected in [pdf/](pdf/README.md).

Four things on these pages are easy to skip and costly to get wrong:

- **Never touch the slit foil**, and never measure on it ([measure_first.md](measure_first.md), section 4).
- **Turn the motor current down before the motor is connected to the controller for the first time, and never connect or disconnect the motor while its 12 V supply is on** ([first_light.md](first_light.md), section D1).
- **Test the hall sensor's three wires for a short before they touch the controller** ([assembly.md](assembly.md#3-hall-sensor), section 3), **and never connect its output wire to 5 V** ([section 9](assembly.md#9-controller-on-a-breadboard)).
- **Print only from the files as they are now.** Every part except the camera plate and the blade slit disc changed during the reviews, and the base and the lid changed once more on 5 December 2026. A base and a lid belong together: print both from the same set of files. On 6 December 2026 the motor plate changed and the hall arm was added: [PRINT_LIST.md](../cad/PRINT_LIST.md) says what to print if your parts are older.
