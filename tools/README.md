# Setup: rebuilding the optics and the CAD

You only need this to change the design. To print and build the instrument as it is, the files in [`cad/stl/`](../cad/stl/) are ready.

Two programs are involved:

| For | Needs | Tested with |
|---|---|---|
| The optics scripts and the pictures | Python with Optiland, NumPy, Matplotlib and PyVista | Python 3.12 and 3.13, Optiland 0.6.3, PyVista 0.49 |
| The CAD build | FreeCAD's own command-line Python | FreeCAD 1.1 |
| The overhang survey of the STL files, optional | Python with NumPy, SciPy and trimesh | trimesh 5.2, SciPy 1.18 |
| The drawings that are not views of the CAD model, optional | Python with Matplotlib | Matplotlib 3.11 |
| The PDFs of the assembly guide and the design report, optional | pandoc, Node.js with Playwright, Python with Pillow | pandoc 3.1, Node.js 22, Playwright 1.63, Pillow 13 |

Running the instrument itself needs neither of them. For the camera and the mirror, `pip install opencv-python pyserial numpy` is enough: see [docs/first_light.md](../docs/first_light.md).

## Windows

### Python

In an Anaconda prompt (or any Python 3.10 or newer):

```
conda create -n hsi python=3.12
conda activate hsi
pip install optiland numpy matplotlib pyvista
```

Then, from the repository folder:

```
python optics\model.py
python optics\scan_geometry.py
python optics\light_budget.py
python optics\margins.py
```

### FreeCAD

FreeCAD 1.1 installs a command-line program next to the normal one. Run the build with it:

```
"C:\Program Files\FreeCAD 1.1\bin\freecadcmd.exe" cad\build.py
```

It takes about a minute, most of it on the lens threads, and ends with `checks passed`. If a check fails it says which one, writes no part file, and leaves the files of the last good build where they are.

Then the pictures, with the Python environment from above:

```
python cad\render.py
```

### The two build options

Both are environment variables. In PowerShell:

```
$env:HSI_GRATING = "300"            # base and lid for a 300 lines/mm grating
$env:HSI_THREAD_CLEARANCE = "0.35"  # lens thread clearance in mm
Remove-Item Env:HSI_GRATING         # back to the default
```

In the old command prompt it is `set HSI_GRATING=300`, and `set HSI_GRATING=` to clear it.

With `HSI_GRATING=300` set, run `optics\model.py`, `optics\margins.py`, `cad\build.py` and `cad\render.py` again. Only `base_300` and `lid_300` are written.

## Linux, including a headless machine

```
python -m venv .venv && . .venv/bin/activate
pip install optiland numpy matplotlib pyvista
python optics/model.py
```

FreeCAD 1.1 from conda-forge (`conda install -c conda-forge freecad=1.1`) or an AppImage both provide `freecadcmd`:

```
QT_QPA_PLATFORM=offscreen freecadcmd cad/build.py
xvfb-run -a python cad/render.py        # the pictures need a display; xvfb provides a virtual one
HSI_GRATING=300 freecadcmd cad/build.py
```

## The order to run things in

```
optics/model.py            writes the light path that render.py draws
optics/scan_geometry.py
optics/light_budget.py     reads model.py's summary
optics/margins.py          reads model.py's summary, and uses the light budget's assumptions
cad/build.py               writes the meshes that render.py draws
cad/render.py
```

After a change to `parameters.py`, run all six. `optics/pupil_sensitivity.py` is a seventh, optional one: it only feeds the last table in [optics/README.md](../optics/README.md), takes a minute or two, and is worth re-running after a change to a lens or to the grating. `build.py` and `scan_geometry.py` are the two that refuse a design that does not work.

The paper in [docs/optics_math/](../docs/optics_math/README.md) takes its numbers from `parameters.py` and from `optics/results/`. To bring it up to date after a change, run its two scripts and typeset it again, as its README describes.

## Looking for overhangs in the STL files

[`overhang_survey.py`](overhang_survey.py) cuts each STL into small cubes and lists every patch of plastic that has nothing under it. It also says whether each file is one closed body and where its lowest point is.

```
pip install trimesh scipy
python tools/overhang_survey.py cad/stl/*.stl
python tools/overhang_survey.py --cell 0.1 cad/stl/core_block.stl
python tools/overhang_survey.py --all cad/stl/base.stl
```

The second line is for the core block, which prints at 0.1 mm layers. A line of the list looks like this one, the top of the scan window in `base.stl`:

```
underside at  38.00  bridge         70.8 mm2  reach 12.00 mm  span  24.0 mm  along   0 deg  x [-55.4, -32.0]  y [27.2, 30.0]
```

| Word | Meaning |
|---|---|
| `underside at` | How high the underside of the patch is above the bed, in mm |
| `bridge` | Straight lines in one direction cross the whole patch and end on supported plastic at both ends, so a printer can lay its threads along them. `span` is the longest of those lines and `along` is their direction, as an angle from the X axis of the STL |
| `cantilever` | The patch hangs from one side only |
| `partial` | Neither of the two: for example a corner that is held on two adjacent sides |
| `reach` | How far the farthest point of the patch is from the plastic that carries it |

How to read the list. The top of a round hole that prints lying on its side shows as a run of short cantilevers, one per layer, each reaching less than about 1.5 mm, and ends in a small bridge. That is the hole's stepped roof, and it prints. What deserves a second look is a cantilever with a long reach, or a bridge with a long span. On the files as they are, the longest bridge is 26.8 mm (in the core block), no cantilever reaches more than 1.0 mm, and the four `partial` patches are the corners of the core block's 9 mm bore, 1.4 mm.

Two limits to know:

- A span that runs at a slant across the cubes can read up to 0.4 mm too long. The roof of the lens rest stands on the angled camera arm: it is 4.2 mm across and is listed with 4.6 mm.
- Single-layer patches under 1 mm² that reach less than 0.6 mm are left out, because the staircase of an ordinary chamfer makes thousands of them. That also hides an overhang that is steeper than 45° but narrow (under about 5 mm wide), however tall it is. `--all` lists those too.

The script finds the places worth looking at. It does not replace a slicer's preview.

## The drawings that are not views of the CAD model

[`draw_diagrams.py`](draw_diagrams.py) draws the two pictures of [docs/assembly.md](../docs/assembly.md) and the one of [docs/glass_grating.md](../docs/glass_grating.md) that are not views of the CAD model, and writes them to [`docs/img/`](../docs/img/):

| File | What it shows |
|---|---|
| `hall_make.png` | How the hall sensor is made from the bare part and three wires, and how it lies in the tray of the hall arm |
| `wiring.png` | The controller on a breadboard, pin by pin |
| `glass_grating.png` | A glass grating in its cartridge, and a cut that shows what touches it |

```
python tools/draw_diagrams.py                  # all three
python tools/draw_diagrams.py glass_grating    # only the ones named
```

It needs Matplotlib only. The sizes in the first drawing come from the `HALL_` values in `parameters.py` and those in the third from its `CART_` and `GLASS_` values, so run it again after a change to one of them. The pins and the wire colours of the second are written into the script. They are those of the wiring table in section 9 of the assembly page, which is the previous build's: change one and the other with it.

## Making the PDFs

Two pages are also kept as a PDF in [`docs/pdf/`](../docs/pdf/README.md): the assembly page, as a guide for the bench, and the design report. [`pdf/build.py`](pdf/build.py) makes both:

```
python tools/pdf/build.py                              # both
python tools/pdf/build.py guide                        # only the assembly guide
python tools/pdf/build.py report --date "5 December 2026"
python tools/pdf/build.py --keep pdf_work              # keeps the HTML and a picture of every page
```

It needs [pandoc](https://pandoc.org), Pillow (`pip install pillow`), and Node.js with Playwright and its browser (`npm install playwright`, then `npx playwright install chromium`). With `--keep` it also needs `pdftoppm` from Poppler, and NumPy.

| Script | What it does |
|---|---|
| `pdf/guide_html.py` | Lays out `docs/assembly.md` for landscape pages: each picture across the page, the steps in two columns under it, the checklists in three |
| `pdf/report_html.py` | Lays out `docs/design_report.md` for upright pages in one column, with a list of contents |
| `pdf/print.js` | Prints an HTML file to a letter-size PDF with headless Chromium, with a footer and page numbers |
| `pdf/sheets.py` | Puts the pictures of the pages on contact sheets, and lists the pages that are more than a fifth empty |

The date goes into the footer, and for the guide also under its title. The links in both PDFs lead to the pages on GitHub.

**Look through the pages before a PDF is published.** Run it with `--keep`, and open the contact sheets in `<folder>/guide_pages/` and `<folder>/report_pages/`. A picture that no longer fits beside its text moves to the next page and leaves a gap. The height each picture may take is set near the top of the two layout scripts (`MAX_H`), and `guide_html.py` also lists which sections and which subsections start a new page (`NEWPAGE` and `NEWPAGE_SUB`). After a change to a page, give the table in [`docs/pdf/README.md`](../docs/pdf/README.md) the new date and number of pages.
