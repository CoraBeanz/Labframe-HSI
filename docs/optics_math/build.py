"""Rebuild the paper in one go: numbers, figures, PDF.

    python docs/optics_math/build.py           everything
    python docs/optics_math/build.py --text    typeset only (after editing the .tex files)

The finished PDF is copied to docs/pdf/Labframe-HSI_optics_math.pdf, which is
the copy kept in the repository. Run the scripts in optics/ first if
parameters.py changed, so that optics/results/ is up to date.

Needs NumPy and Matplotlib, and a LaTeX installation (see README.md here).
"""
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAIN = "optical_design_math"
PDF_OUT = HERE.parent / "pdf" / "Labframe-HSI_optics_math.pdf"


def run(cmd):
    print(">", " ".join(cmd), flush=True)
    subprocess.run(cmd, cwd=HERE, check=True)


def typeset():
    if shutil.which("latexmk"):
        run(["latexmk", "-pdf", "-silent", "-interaction=nonstopmode", "-halt-on-error", f"{MAIN}.tex"])
    elif shutil.which("pdflatex"):
        for _ in range(3):                      # three passes settle the cross-references
            run(["pdflatex", "-interaction=batchmode", "-halt-on-error", f"{MAIN}.tex"])
    else:
        raise SystemExit("No LaTeX found. Install MiKTeX or TeX Live: see README.md in this folder.")


def main():
    if "--text" not in sys.argv[1:]:
        run([sys.executable, "derivations.py"])
        run([sys.executable, "figures.py"])
    typeset()
    PDF_OUT.parent.mkdir(exist_ok=True)
    shutil.copyfile(HERE / f"{MAIN}.pdf", PDF_OUT)
    print("wrote", PDF_OUT)


if __name__ == "__main__":
    main()
