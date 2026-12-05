# The documents

Read them in this order the first time. After that each one stands on its own.

| Page | What it is for |
|---|---|
| [how_it_works.md](how_it_works.md) | The light path, one part at a time, with the few formulas behind the numbers |
| [measure_first.md](measure_first.md) | Three things to measure and one stock check before a long print |
| [bom.md](bom.md) | What to order (one slit), what is reused from the previous build, the screws, the tools |
| [PRINT_LIST.md](../cad/PRINT_LIST.md) | What to print and how. Written by `cad/build.py` |
| [assembly.md](assembly.md) | From printed parts to an instrument ready for first light |
| [first_light.md](first_light.md) | The first spectrum, the four focus and alignment steps, the scan mirror and its controller, and the list of code to write |
| [design_notes.md](design_notes.md) | Why each choice was made, the numbers, the tolerances |
| [optics_math/](optics_math/README.md) | The math of the optical design as a paper: every number derived step by step and compared with the ray trace. The PDF is [pdf/Labframe-HSI_optics_math.pdf](pdf/Labframe-HSI_optics_math.pdf) |
| [../optics/walkthrough.ipynb](../optics/walkthrough.ipynb) | The same optics as a Jupyter notebook to run and change: the design one part at a time, its tests against the ray tracer, and what the sensor should show |
| [plan.md](plan.md) | The steps of the project and where each one stands |
| [design_report.md](design_report.md) | Everything in one document: the design, how it was checked, what the reviews found, and what is still open |

The figures of the optics are in [optics/results/](../optics/results/) and the pictures of the assembly in [cad/renders/](../cad/renders/). Documents that are meant to be read or printed as a PDF are collected in [pdf/](pdf/README.md).

Four things on these pages are easy to skip and costly to get wrong:

- **Never touch the slit foil**, and never measure on it ([measure_first.md](measure_first.md), section 5).
- **Turn the motor current down before the motor is plugged into the controller for the first time, and never plug or unplug the motor while its 12 V supply is on** ([first_light.md](first_light.md), section D1).
- **Unplug the hall sensor from the controller before you measure, cut or solder on it, and test its three lines for a short before it is plugged in again** ([assembly.md](assembly.md#3-hall-sensor), section 3).
- **Print only from the files as they are now.** Every part except the camera plate and the blade slit disc changed during the reviews.
