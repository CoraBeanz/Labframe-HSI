# The optics, derived step by step

**Read this: [Labframe-HSI_optics_math.pdf](../pdf/Labframe-HSI_optics_math.pdf)** (32 pages). It is kept in [docs/pdf/](../pdf/README.md) with the project's other PDFs. This folder holds its source.

It follows the light through the instrument one part at a time and derives every number of the optical design from first principles: which line of the scene the camera sees, which wavelength lands on which pixel, how sharp the spectrum is, how the picture is distorted (smile and keystone), which rays get through, how many electrons a pixel collects, where second-order light begins, and what a small error in the build does. Each result is derived first and then worked out for this build in a grey box. Nothing beyond trigonometry and a first derivative is needed.

[how_it_works.md](../how_it_works.md) is the short version in words. This paper is the long version with the math.

| Section | What it derives |
|---|---|
| 1 to 2 | What the instrument does, and the three facts about lenses that everything rests on |
| 3 | Scan mirror: why the view turns by twice the mirror's angle, step size, number of lines, beam walk on the mirror |
| 4 | Objective and slit: thickness and length of the line of sight, depth of field, diffraction at the slit |
| 5 | Collimator: position on the slit becomes direction |
| 6 | Grating: the grating equation from path differences, dispersion, the change in beam width, other orders |
| 7 | Camera lens and sensor: wavelength of every column, the range on the sensor, nm per pixel |
| 8 | Spectral resolution: why it is slit width × groove spacing ÷ collimator focal length |
| 9 | Along the slit: scale, smile, keystone, and the exact map from a pixel back to wavelength and scene direction |
| 10 | Stops and pupils: which opening limits the light, and why no field lens is needed |
| 11 | Light budget: from the lamp to electrons per pixel |
| 12 | Second order and the long-pass filter |
| 13 | Tolerances |
| 14 | Everything on one page, the comparison with the ray trace, and what to expect in the first frames |

## How it is made

No number of the design is typed into the text. They all come from [`parameters.py`](../../parameters.py).

| File | What it does |
|---|---|
| [`derivations.py`](derivations.py) | Every formula of the paper as a short Python function. Computes the numbers, checks them (122 checks, most of them against the Optiland results in [`optics/results/`](../../optics/results/)), and writes `numbers.tex`. Stops with a message if a check fails. Needs only NumPy |
| [`figures.py`](figures.py) | Draws the 12 figures into `figures/` from those functions. Needs NumPy and Matplotlib |
| `optical_design_math.tex`, `sec_*.tex` | The text. It reads every number from `numbers.tex` |
| `numbers.tex`, `figures/` | Written by the two scripts. Kept in the repository so the paper can be typeset without running them |
| [`build.py`](build.py) | Runs the two scripts and LaTeX in turn, and copies the finished PDF to `docs/pdf/` |

The functions in `derivations.py` are also a starting point for your own code. `wavelength_at(Y, X)` and `slit_point_at(X, Y)`, for example, are the exact map from a place on the sensor to a wavelength and a height on the slit (equation 9.11).

## Rebuilding it

After a change to `parameters.py`, first run the optics scripts as the [main README](../../README.md#changing-something) describes, so that `optics/results/` is up to date. Then, from the repository root:

```
python docs/optics_math/build.py
```

That runs `derivations.py`, `figures.py` and LaTeX, and copies the result to `docs/pdf/Labframe-HSI_optics_math.pdf`. After a change to the text alone, `python docs/optics_math/build.py --text` only typesets. A build with nothing changed writes the same PDF, byte for byte.

The three steps can also be run one at a time from this folder: `python derivations.py`, `python figures.py` (or `python figures.py smile pupils` to redraw only the figures named) and `latexmk -pdf optical_design_math.tex`.

The typesetting needs a LaTeX installation, with `latexmk` or at least `pdflatex`: [MiKTeX](https://miktex.org/) or [TeX Live](https://tug.org/texlive/) on Windows, or on Ubuntu

```
sudo apt-get install texlive-latex-base texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended texlive-science lmodern latexmk
```

The paper is written for the 500 lines/mm film, and `derivations.py` refuses to run with `HSI_GRATING=300` set. The 300 lines/mm option is covered in its appendix A.
