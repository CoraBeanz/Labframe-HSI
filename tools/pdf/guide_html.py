"""Turn docs/assembly.md into a print-ready HTML file: landscape pages, the pictures across the page
and the steps in two columns under them. build.py runs this and prints the result.

usage: python guide_html.py <repo> <out.html> <date>
"""
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops

repo = Path(sys.argv[1]).resolve()
out = Path(sys.argv[2]).resolve()
src = repo / "docs" / "assembly.md"
GITHUB = "https://github.com/CoraBeanz/Labframe-HSI/blob/claude/project-thread-l4vshu/"
MADE = ('Made on %s from <a href="%sdocs/assembly.md">docs/assembly.md</a> of the repository. '
        "The other pages it points to open on GitHub." % (sys.argv[3], GITHUB))

PAGE_W = 279.4 - 2 * 15.0        # mm of text width on a landscape letter page
SIDE_MIN = 45.0                  # a caption goes beside its picture if this much width is left
GAP = 7.0

body = subprocess.run(
    ["pandoc", "--from", "gfm", "--to", "html5", "--wrap=none", str(src)],
    check=True, capture_output=True, text=True).stdout
body = re.sub(r"<colgroup>.*?</colgroup>", "", body, flags=re.S)

# picture + the italic paragraph after it -> figure with a caption
body = re.sub(
    r'<p>(<img [^>]*?/?>)</p>\s*<p><em>(.*?)</em></p>',
    r'<figure>\1<figcaption>\2</figcaption></figure>', body, flags=re.S)
# a picture with no caption of its own
body = re.sub(r'<p>(<img [^>]*?/?>)</p>', r'<figure>\1</figure>', body)


def fix_link(m):
    href = m.group(1)
    if href.startswith(("http://", "https://", "#", "mailto:")):
        return m.group(0)
    path, _, frag = href.partition("#")
    target = (repo / "docs" / path).resolve().relative_to(repo).as_posix()
    return 'href="%s%s%s"' % (GITHUB, target, ("#" + frag) if frag else "")


# height each picture may take, in mm. The two drawings and the pictures with names in them get the most
MAX_H = {"exploded.png": 140, "section_top.png": 108, "fit_coupon.png": 84, "step_inserts.png": 122,
         "hall_make.png": 152, "hall_sensor.png": 110, "step_core_block.png": 104, "core_block_section.png": 78,
         "step_block_in.png": 90, "step_filter_grating.png": 112, "step_camera.png": 102, "wiring.png": 152,
         "step_scan_head.png": 118, "step_head_in.png": 118, "scan_chamber_top.png": 88, "step_lid.png": 108, "section_side.png": 96,
         "assembly.png": 96}
TRIM_DIR = out.parent / "img"
TRIM_DIR.mkdir(exist_ok=True)


def trimmed(path):
    """Copy of a picture with its white border cut off (a small margin is kept)."""
    im = Image.open(path).convert("RGB")
    diff = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255)))
    box = diff.point(lambda v: 255 if v > 8 else 0).getbbox()
    if box:
        pad = 12
        box = (max(box[0] - pad, 0), max(box[1] - pad, 0), min(box[2] + pad, im.width), min(box[3] + pad, im.height))
        im = im.crop(box)
    dst = TRIM_DIR / path.name
    im.save(dst)
    return dst, im.width / im.height


def fix_figure(m):
    path = (repo / "docs" / m.group(1)).resolve()
    assert path.exists(), path
    assert path.name in MAX_H, path.name
    dst, aspect = trimmed(path)
    h = min(MAX_H[path.name], PAGE_W / aspect)
    w = h * aspect
    side = PAGE_W - w - GAP >= SIDE_MIN
    return '<figure class="%s"><img src="%s" alt="" style="width:%.1fmm; height:%.1fmm"/>' % (
        "side" if side else "below", dst.as_uri(), w, h)


body = re.sub(r'href="([^"]+)"', fix_link, body)
body = re.sub(r'<figure><img src="([^"]+)"[^>]*?/?>', fix_figure, body)

# the title of the PDF, and where it was made from
title = '<h1>Labframe-HSI assembly guide</h1>\n<p class="dateline">%s</p>' % MADE
body, n = re.subn(r'<h1 id="assembly">Assembly</h1>', lambda m: title, body)
assert n == 1

VOID = {"img", "br", "input", "hr", "col", "meta", "link"}


def top_blocks(html):
    """The top-level elements of an HTML fragment, as (tag, text)."""
    blocks, depth, start, tag0 = [], 0, None, None
    for m in re.finditer(r"<(/?)([a-zA-Z][a-zA-Z0-9]*)\b[^>]*?(/?)>", html):
        closing, tag, selfclose = m.group(1), m.group(2).lower(), m.group(3)
        if tag in VOID or selfclose:
            continue
        if not closing:
            if depth == 0:
                start, tag0 = m.start(), tag
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                blocks.append((tag0, html[start:m.end()]))
    assert depth == 0
    return blocks


def text_len(html):
    return len(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html)))


# a section starts a new page where it opens with a large picture. The others follow on
NEWPAGE = ("the-build-at-a-glance", "what-to-have-on-the-bench", "names-used-on-this-page", "1-print",
           "2-heat-set-inserts", "4-core-block", "5-core-block-into-the-base", "6-filter-and-grating",
           "7-camera", "8-first-light-and-alignment", "10-scan-head", "11-lid")
WIDE_TABLES = ("the-build-at-a-glance", "2-heat-set-inserts")     # sections whose own table runs across the page
# subsections that start a page: the one after the wiring drawing
NEWPAGE_SUB = ("build-it",)
def keep_short(m):
    return m.group(0).replace("<table", '<table class="keep"', 1) if m.group(0).count("<tr") <= 6 else m.group(0)


body = re.sub(r"<table.*?</table>", keep_short, body, flags=re.S)
parts, run, sec = [], [], [None]


def flush():
    """The text between two pictures or headings: in two columns if there is enough of it."""
    if not run:
        return
    html = "\n".join(run)
    n = text_len(html)
    if sec[0] == "what-to-have-on-the-bench":
        # what stands before the first list runs across the page. Then the short checklists: three columns,
        # each list kept whole under its heading
        lead = []
        while run and not run[0].startswith("<p><strong>"):
            lead.append(run.pop(0))
        if lead:
            parts.append('<div class="narrow">%s</div>' % "\n".join(lead))
        groups, cur = [], []
        for block in run:
            if block.startswith("<p>") and cur:
                groups.append(cur)
                cur = []
            cur.append(block)
        groups.append(cur)
        html = "\n".join('<div class="group">%s</div>' % "\n".join(g) for g in groups)
        parts.append('<div class="cols3">%s</div>' % html)
    elif n < 520:
        parts.append('<div class="narrow">%s</div>' % html)
    else:
        parts.append('<div class="cols">%s</div>' % html)
    run.clear()


for tag, html in top_blocks(body):
    if tag == "h2":
        flush()
        if sec[0] is not None:
            parts.append("</section>")
        sec[0] = re.search(r'id="([^"]+)"', html).group(1)
        parts.append('<section class="%s" data-sec="%s">' % ("newpage" if sec[0] in NEWPAGE else "flow", sec[0]))
        parts.append(html)
    elif tag in ("h1", "h3", "figure") or (tag == "table" and sec[0] in WIDE_TABLES):
        flush()
        parts.append(html)
    else:
        run.append(html)
flush()
parts.append("</section>")
body = "\n".join(parts)
# a paragraph that ends with a colon leads into what follows it: the two stay in one column
body = re.sub(r"<p>((?:(?!</p>).)*:)</p>", r'<p class="leadin">\1</p>', body, flags=re.S)
for s in NEWPAGE:
    assert 'data-sec="%s"' % s in body, s
for s in NEWPAGE_SUB:
    assert '<h3 id="%s"' % s in body, s

css = """
@page { size: Letter landscape; margin: 13mm 15mm 15mm 15mm; }
* { box-sizing: border-box; }
html { font-family: "Inter", "Liberation Sans", sans-serif; font-size: 10pt; line-height: 1.43; color: #1c1f24; }
body { margin: 0; }
h1 { font-size: 26pt; line-height: 1.15; margin: 0 0 5pt; letter-spacing: -0.01em; }
p.dateline { color: #555b66; font-size: 9.6pt; margin-bottom: 10pt; }
h2 { font-size: 17pt; line-height: 1.2; margin: 0 0 8pt; padding-bottom: 3pt; border-bottom: 1.4pt solid #1c1f24; break-after: avoid; }
section.newpage { break-before: page; }
section.flow h2 { margin-top: 15pt; }
.narrow:has(+ figure) { break-after: avoid; }
.narrow p { break-inside: avoid; }
NEWPAGE_SUB { break-before: page; margin-top: 0; }
p:has(+ ol), p:has(+ ul), p.leadin { break-after: avoid; }
h3 { font-size: 12.5pt; margin: 11pt 0 5pt; break-after: avoid; }
.cols + h3 { border-top: 0.6pt solid #c9ccd2; padding-top: 7pt; }   /* a rule under two columns: what follows is a new part */
p { margin: 0 0 6.5pt; orphans: 2; widows: 2; }
a { color: #1a4f9c; text-decoration: none; }
ul, ol { margin: 0 0 7pt; padding-left: 17pt; }
li { margin-bottom: 4pt; }
li > p { margin-bottom: 4pt; }
.cols > ol > li, .cols > ul > li { break-inside: avoid; }
/* a step of two or more paragraphs may run on into the next column or page: kept whole, it can leave half a page empty */
.cols > ol > li:has(> p + p) { break-inside: auto; }
li:has(table) { break-inside: auto !important; }
.cols { columns: 2; column-gap: 9mm; }
.cols3 { columns: 3; column-gap: 9mm; font-size: 9.4pt; line-height: 1.38; }
.narrow { max-width: 178mm; }
.group { break-inside: avoid; margin-bottom: 9pt; }
.group p { margin-bottom: 4pt; }
code { font-family: "JetBrains Mono", "DejaVu Sans Mono", monospace; font-size: 8.8pt; background: #f0f1f3; padding: 0.5pt 2.5pt; border-radius: 2pt; }
table { border-collapse: collapse; width: 100%; margin: 4pt 0 9pt; font-size: 9.3pt; line-height: 1.36; }
th, td { border-bottom: 0.6pt solid #d3d6db; padding: 3.2pt 8pt 3.2pt 0; text-align: left; vertical-align: top; }
th { border-bottom: 1pt solid #1c1f24; font-weight: 650; }
tr { break-inside: avoid; }
table.keep { break-inside: avoid; }
li table { font-size: 9pt; margin-top: 5pt; }
li table th:nth-child(1):nth-last-child(3) { width: 24%; }
li table th:nth-child(2):nth-last-child(2) { width: 30%; }
td:first-child { font-weight: 500; }
figure { margin: 3pt 0 9pt; break-inside: avoid; }
figure.below { text-align: center; }
figure img { display: inline-block; }
figcaption { font-size: 9.2pt; color: #4a505a; font-style: italic; text-align: left; margin-top: 3pt; }
figure.side { display: flex; gap: 7mm; align-items: flex-start; }
figure.side img { flex: 0 0 auto; }
figure.side figcaption { flex: 1 1 0; margin-top: 4pt; font-size: 9.8pt; line-height: 1.45; }
ul.task-list { list-style: none; padding-left: 0; }
ul.task-list li { margin-bottom: 3.2pt; padding-left: 16pt; text-indent: -16pt; break-inside: avoid; }
ul.task-list input { appearance: none; -webkit-appearance: none; width: 8.6pt; height: 8.6pt; border: 0.9pt solid #30343b; border-radius: 1.5pt; margin: 0 7.4pt 0 0; vertical-align: -1pt; }
""".replace("NEWPAGE_SUB", ", ".join("#" + s for s in NEWPAGE_SUB))

html = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Labframe-HSI assembly guide</title>
<style>%s</style></head>
<body>
%s
</body></html>
""" % (css, body)
out.write_text(html)
print("wrote", out, len(html))
