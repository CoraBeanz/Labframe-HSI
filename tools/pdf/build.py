"""Make the PDFs in docs/pdf/ that come from a Markdown page of this repository.

    python tools/pdf/build.py              both
    python tools/pdf/build.py guide        docs/assembly.md       ->  docs/pdf/Labframe-HSI_assembly_guide.pdf
    python tools/pdf/build.py report       docs/design_report.md  ->  docs/pdf/Labframe-HSI_design_report.pdf

Each page is turned into HTML with pandoc, laid out by guide_html.py or report_html.py, and printed by
print.js with headless Chromium. Needs pandoc, Pillow, and Node.js with Playwright and its Chromium.

    --date "5 December 2026"    the date in the footer (default: today)
    --keep <folder>             keep the HTML there, and a picture of every page with contact sheets
                                (needs pdftoppm and NumPy). Look at them before a PDF is published
"""
import argparse
import datetime
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "docs", "pdf")

# name: (layout script, PDF, footer, orientation, [page height, top and bottom margin in mm, sheets across and down])
DOCS = {
    "guide": ("guide_html.py", "Labframe-HSI_assembly_guide.pdf", "Labframe-HSI assembly guide", "landscape",
              ["215.9", "13", "15", "3", "3"]),
    "report": ("report_html.py", "Labframe-HSI_design_report.pdf", "Labframe-HSI design report", "portrait",
               ["279.4", "19", "20", "4", "2"]),
}


def run(cmd):
    print(" ".join(cmd))
    subprocess.run(cmd, check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("which", nargs="*", choices=sorted(DOCS), help="default: all of them")
    today = datetime.date.today()
    ap.add_argument("--date", default="%d %s" % (today.day, today.strftime("%B %Y")))
    ap.add_argument("--keep", metavar="FOLDER")
    args = ap.parse_args()
    work = os.path.abspath(args.keep) if args.keep else tempfile.mkdtemp(prefix="labframe_pdf_")
    os.makedirs(work, exist_ok=True)
    for name in args.which or sorted(DOCS):
        script, pdf, footer, orient, sheet = DOCS[name]
        html = os.path.join(work, name + ".html")
        out = os.path.join(work, pdf)
        run([sys.executable, os.path.join(HERE, script), ROOT, html] + ([args.date] if name == "guide" else []))
        run(["node", os.path.join(HERE, "print.js"), html, out, "%s, %s" % (footer, args.date), orient])
        if args.keep:
            pages = os.path.join(work, name + "_pages")
            shutil.rmtree(pages, ignore_errors=True)
            os.makedirs(pages)
            run(["pdftoppm", "-r", "60", "-png", out, os.path.join(pages, "p")])
            run([sys.executable, os.path.join(HERE, "sheets.py"), pages] + sheet)
        shutil.copyfile(out, os.path.join(OUT, pdf))
        print("wrote", os.path.join(OUT, pdf))
    if not args.keep:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
