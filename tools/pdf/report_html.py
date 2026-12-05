"""Turn docs/design_report.md into a print-ready HTML file: letter pages, one column.
build.py runs this and prints the result.

usage: python report_html.py <repo> <out.html>
"""
import re
import subprocess
import sys
from pathlib import Path

repo = Path(sys.argv[1]).resolve()
out = Path(sys.argv[2]).resolve()
src = repo / "docs" / "design_report.md"
GITHUB = "https://github.com/CoraBeanz/Labframe-HSI/blob/claude/project-thread-l4vshu/"

body = subprocess.run(
    ["pandoc", "--from", "gfm", "--to", "html5", "--wrap=none", str(src)],
    check=True, capture_output=True, text=True).stdout

# browser sizes the table columns itself
body = re.sub(r"<colgroup>.*?</colgroup>", "", body, flags=re.S)

# image + the italic paragraph after it -> figure with a caption
body = re.sub(
    r'<p>(<img [^>]*?/?>)</p>\s*<p><em>(.*?)</em></p>',
    r'<figure>\1<figcaption>\2</figcaption></figure>', body, flags=re.S)


def keep_short(m):
    """A short paragraph stays with the figure it introduces. A long one may stand at the foot of the
    page before: kept with a tall figure, it leaves a third of that page empty."""
    text = re.sub(r"<[^>]+>", "", m.group(1))
    return ('<p class="keepnext">' if len(text) < 300 else "<p>") + m.group(1) + "</p>" + m.group(2)


body = re.sub(r"<p>((?:(?!</p>).)*)</p>(\s*<figure>)", keep_short, body, flags=re.S)


def fix_link(m):
    href = m.group(1)
    if href.startswith(("http://", "https://", "#", "mailto:")):
        return m.group(0)
    path, _, frag = href.partition("#")
    target = (repo / "docs" / path).resolve().relative_to(repo).as_posix()
    return 'href="%s%s%s"' % (GITHUB, target, ("#" + frag) if frag else "")


MAX_H = {"section_top.png": "112mm", "exploded.png": "128mm", "assembly_open.png": "78mm",
         "core_block_section.png": "74mm", "scan_geometry.png": "132mm", "layout_500.png": "66mm",
         "throughput_500.png": "74mm", "spectrum_map_500.png": "62mm"}
TRIM_DIR = out.parent / "img"
TRIM_DIR.mkdir(exist_ok=True)


def trimmed(path):
    """Copy of a picture with its white border cut off (a small margin is kept)."""
    from PIL import Image, ImageChops
    im = Image.open(path).convert("RGB")
    diff = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255)))
    box = diff.point(lambda v: 255 if v > 8 else 0).getbbox()
    if box:
        pad = 12
        box = (max(box[0] - pad, 0), max(box[1] - pad, 0), min(box[2] + pad, im.width), min(box[3] + pad, im.height))
        im = im.crop(box)
    dst = TRIM_DIR / path.name
    im.save(dst)
    return dst


def fix_img(m):
    path = (repo / "docs" / m.group(1)).resolve()
    assert path.exists(), path
    return 'src="%s" style="max-height:%s"' % (trimmed(path).as_uri(), MAX_H.get(path.name, "90mm"))


body = re.sub(r'href="([^"]+)"', fix_link, body)
body = re.sub(r'src="([^"]+)"', fix_img, body)

TABLES = [0]


def fix_table(m):
    table = m.group(0)
    TABLES[0] += 1
    head = re.search(r"<thead>.*?</thead>", table, flags=re.S)
    cls = []
    if head and not re.sub(r"<[^>]+>|\s", "", head.group(0)):
        table = table.replace(head.group(0), "")
        cls.append("kv")
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", table))
    # only short tables are kept whole. A long one that may not break leaves a third of a page empty
    # (rows never break, and the header row is repeated on the next page). The first table, the summary,
    # may always run over onto the next page
    if table.count("<tr") <= 9 and len(text) <= 1000 and TABLES[0] > 1:
        cls.append("keep")
    return table.replace("<table", '<table class="%s"' % " ".join(cls), 1) if cls else table


body = re.sub(r"<table.*?</table>", fix_table, body, flags=re.S)

# a short list of contents at the end of the summary
heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
toc = '<div class="toc newpage"><h3>Contents</h3><ol>%s</ol></div>' % "".join(
    '<li><a href="#%s">%s</a></li>' % (i, re.sub(r"^\d+\.\s*", "", h)) for i, h in heads if not h.startswith("Appendix"))
toc = toc.replace("</ol></div>", "</ol><p>%s</p></div>" % " &nbsp;·&nbsp; ".join(
    '<a href="#%s">%s</a>' % (i, h) for i, h in heads if h.startswith("Appendix")))
body = re.sub(r'(<h2 id="2-what-was-asked-for)', lambda m: toc + m.group(1), body, count=1)

# the first italic paragraph is the dateline
body = re.sub(r"(<h1[^>]*>.*?</h1>)\s*<p><em>(.*?)</em></p>",
              r'\1<p class="dateline">\2</p>', body, count=1, flags=re.S)

css = """
@page { size: Letter; margin: 19mm 18mm 20mm 18mm; }
* { box-sizing: border-box; }
html { font-family: "Inter", "Liberation Sans", sans-serif; font-size: 9.6pt; line-height: 1.48; color: #1c1f24; }
body { margin: 0; }
h1 { font-size: 23pt; line-height: 1.15; margin: 0 0 6pt; letter-spacing: -0.01em; }
h2 { font-size: 14.5pt; margin: 20pt 0 6pt; padding-bottom: 3pt; border-bottom: 1.2pt solid #1c1f24; break-after: avoid; }
h3 { font-size: 11pt; margin: 14pt 0 4pt; break-after: avoid; }
p { margin: 0 0 7pt; orphans: 3; widows: 3; }
p.dateline { color: #555b66; font-style: italic; margin-bottom: 12pt; }
a { color: #1a4f9c; text-decoration: none; }
ul, ol { margin: 0 0 7pt; padding-left: 16pt; }
li { margin-bottom: 2.5pt; }
code { font-family: "JetBrains Mono", "DejaVu Sans Mono", monospace; font-size: 8.4pt; background: #f0f1f3; padding: 0.5pt 2.5pt; border-radius: 2pt; }
pre { background: #f5f6f7; border: 0.6pt solid #d9dce1; border-radius: 3pt; padding: 7pt 9pt; margin: 0 0 8pt; break-inside: avoid; }
pre code { background: none; padding: 0; font-size: 7.7pt; line-height: 1.4; }
table { border-collapse: collapse; width: 100%; margin: 4pt 0 10pt; font-size: 8.5pt; line-height: 1.38; }
th, td { border-bottom: 0.6pt solid #d3d6db; padding: 3.2pt 6pt 3.2pt 0; text-align: left; vertical-align: top; }
th { border-bottom: 1pt solid #1c1f24; font-weight: 650; }
tr { break-inside: avoid; }
td:first-child { font-weight: 500; }
figure { margin: 8pt 0 10pt; break-inside: avoid; text-align: center; }
figure img { max-width: 100%; }
figcaption { font-size: 8.3pt; color: #4a505a; font-style: italic; text-align: left; margin-top: 3pt; }
h2.newpage { break-before: page; margin-top: 0; }
table.keep { break-inside: avoid; }
p:has(+ table), p.keepnext, p:has(+ ul), p:has(+ ol), p:has(+ pre) { break-after: avoid; }
table.kv td:first-child { width: 27%; }
.toc.newpage { break-before: page; margin-top: 0; }
.toc { margin-top: 14pt; padding: 8pt 12pt 4pt; background: #f5f6f7; border-radius: 4pt; break-inside: avoid; }
.toc h3 { margin: 0 0 4pt; }
.toc ol { columns: 2; column-gap: 24pt; margin-bottom: 5pt; }
.toc p { font-size: 8.8pt; margin-bottom: 4pt; }
"""

# start a few major sections on a new page
# (section 2 follows the contents box, which starts the page. Forcing more page breaks than that
# leaves pages nearly empty whenever the text before them grows by a few lines)
for sec in ():
    body, n = re.subn(r'<h2 id="(%s[^"]*)"' % re.escape(sec), r'<h2 class="newpage" id="\1"', body)
    assert n == 1, (sec, n)

html = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Labframe-HSI design report</title>
<style>%s</style></head>
<body>
%s
</body></html>
""" % (css, body)
out.write_text(html)
print("wrote", out, len(html))
