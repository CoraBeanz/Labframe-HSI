# Setup: rebuilding the optics and the CAD

You only need this to change the design. To print and build the instrument as it is, the files in [`cad/stl/`](../cad/stl/) are ready.

Two programs are involved:

| For | Needs | Tested with |
|---|---|---|
| The optics scripts and the pictures | Python with Optiland, NumPy, Matplotlib and PyVista | Python 3.12 and 3.13, Optiland 0.6.3, PyVista 0.49 |
| The CAD build | FreeCAD's own command-line Python | FreeCAD 1.1 |
| The overhang survey of the STL files, optional | Python with NumPy, SciPy and trimesh | trimesh 5.2, SciPy 1.18 |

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

It takes about a minute, most of it on the lens threads, and ends with `checks passed`.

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

## Looking for overhangs in the STL files

[`overhang_survey.py`](overhang_survey.py) cuts each STL into small cubes and lists every patch of plastic that has nothing under it: where it is, how large, and whether it is a bridge held at both ends or hangs from one side. It also says whether each file is one closed body and where its lowest point is.

```
pip install trimesh scipy
python tools/overhang_survey.py cad/stl/*.stl
python tools/overhang_survey.py --cell 0.1 cad/stl/core_block.stl
```

The second line is for the core block, which prints at 0.1 mm layers. The script finds the places worth looking at. It does not replace a slicer's preview.
