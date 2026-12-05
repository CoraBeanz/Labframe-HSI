# PDFs

The documents of this project that are meant to be read or printed as a PDF. Each one is made from a source elsewhere in the repository. Change the source and make the PDF again: do not edit a PDF.

| PDF | What it is | Pages | Made from | Last made |
|---|---|---|---|---|
| [Labframe-HSI_optics_math.pdf](Labframe-HSI_optics_math.pdf) | The math of the optical design as a paper: every number derived step by step and compared with the ray trace | 32 | [docs/optics_math/](../optics_math/README.md) | 5 December 2026 |
| [Labframe-HSI_design_report.pdf](Labframe-HSI_design_report.pdf) | The whole design in one document: what was decided and why, how it was checked, what is still open | 63 | [docs/design_report.md](../design_report.md) | 3 December 2026 |

The design report PDF is older than the newest changes to the base, the lid and the hall sensor. Until it is made again, the pages in [docs/](../README.md) and the files in `cad/` are the ones to go by.

## Making them again

**Optics math paper.** One command does the numbers, the figures and the typesetting, and puts the result here:

```
python docs/optics_math/build.py
```

It needs NumPy, Matplotlib and a LaTeX installation. [docs/optics_math/README.md](../optics_math/README.md) has the details. A build with nothing changed writes the same file, byte for byte, so git only shows a change when the paper really changed.

**Design report.** It is [docs/design_report.md](../design_report.md) turned into one HTML page with pandoc and printed to a letter-size PDF with headless Chromium.

## Adding a PDF

Put it in this folder, name it `Labframe-HSI_<what it is>.pdf`, and add a row to the table above that says what it is made from.
