# The optics, derived step by step

**Read this: [optical_design_math.pdf](optical_design_math.pdf)** (32 pages).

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

The functions in `derivations.py` are also a starting point for your own code. `wavelength_at(Y, X)` and `slit_point_at(X, Y)`, for example, are the exact map from a place on the sensor to a wavelength and a height on the slit (equation 9.11).

## Rebuilding it

After a change to `parameters.py`, first run the optics scripts as the [main README](../../README.md#changing-something) describes, so that `optics/results/` is up to date. Then, from this folder:

```
python derivations.py
python figures.py
latexmk -pdf optical_design_math.tex
```

`python figures.py smile pupils` redraws only the figures named. The last step needs a LaTeX installation with `latexmk`: [MiKTeX](https://miktex.org/) or [TeX Live](https://tug.org/texlive/) on Windows, or on Ubuntu

```
sudo apt-get install texlive-latex-base texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended texlive-science lmodern latexmk
```

The paper is written for the 500 lines/mm film, and `derivations.py` refuses to run with `HSI_GRATING=300` set. The 300 lines/mm option is covered in its appendix A.
