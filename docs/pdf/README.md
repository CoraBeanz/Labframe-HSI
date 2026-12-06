# PDFs

The documents of this project that are meant to be read or printed as a PDF. Each one is made from a source elsewhere in the repository. Change the source and make the PDF again: do not edit a PDF.

| PDF | What it is | Pages | Made from | Last made |
|---|---|---|---|---|
| [Labframe-HSI_optics_math.pdf](Labframe-HSI_optics_math.pdf) | The math of the optical design as a paper: every number derived step by step and compared with the ray trace | 32 | [docs/optics_math/](../optics_math/README.md) | 5 December 2026 |
| [Labframe-HSI_assembly_guide.pdf](Labframe-HSI_assembly_guide.pdf) | The assembly in twelve steps for the bench: a one-page overview, a checklist of parts and tools, and a picture for each step. Landscape pages | 28 | [docs/assembly.md](../assembly.md) | 6 December 2026 |
| [Labframe-HSI_design_report.pdf](Labframe-HSI_design_report.pdf) | The whole design in one document: what was decided and why, how it was checked, what is still open | 80 | [docs/design_report.md](../design_report.md) | 6 December 2026 |

## Making them again

**Optics math paper.** One command does the numbers, the figures and the typesetting, and puts the result here:

```
python docs/optics_math/build.py
```

It needs NumPy, Matplotlib and a LaTeX installation. [docs/optics_math/README.md](../optics_math/README.md) has the details. A build with nothing changed writes the same file, byte for byte, so git only shows a change when the paper really changed.

**Assembly guide and design report.** Each is a Markdown page turned into one HTML page with pandoc and printed to letter-size pages with headless Chromium. One command makes both and puts them here:

```
python tools/pdf/build.py
```

It needs pandoc, Pillow, and Node.js with Playwright. [tools/README.md](../../tools/README.md#making-the-pdfs) has the details, and how to look through the pages before a PDF is published. These two files come out a little different on every build, because the PDF carries the time it was made: make them again only when their page changed, and give the table above the new date and number of pages.

## Adding a PDF

Put it in this folder, name it `Labframe-HSI_<what it is>.pdf`, and add a row to the table above that says what it is made from.
