"""Contact sheets of the PDF pages, and how much of each page is blank.
usage: python sheets.py <pages dir> [page height mm] [top margin mm] [bottom margin mm] [pages per row] [rows]"""
import glob, sys
from PIL import Image
import numpy as np
d = sys.argv[1]
H, TOP, BOT = (float(v) for v in (sys.argv[2:5] + ["279.4", "19", "20"][len(sys.argv[2:5]):]))
NX, NY = (int(v) for v in (sys.argv[5:7] + ["3", "2"][len(sys.argv[5:7]):]))
files = sorted(glob.glob(d + "/p-*.png"))
blank = []
for i, f in enumerate(files):
    a = np.asarray(Image.open(f).convert("L"))
    h = a.shape[0]
    top, bot = int(h * TOP / H), int(h * (H - BOT) / H)       # the text area between the margins
    rows = np.where((a[top:bot] < 200).any(axis=1))[0]
    last = rows.max() if len(rows) else 0
    blank.append(round(100 * (1 - (last + 1) / (bot - top))))
print("blank % of the text area per page:", {i + 1: b for i, b in enumerate(blank) if b >= 20})
per = NX * NY
for k in range(0, len(files), per):
    ims = [Image.open(f).convert("RGB") for f in files[k:k + per]]
    w, h = ims[0].size
    sheet = Image.new("RGB", (w * NX + 10 * (NX - 1), h * NY + 10 * (NY - 1)), (120, 120, 120))
    for j, im in enumerate(ims):
        sheet.paste(im, ((j % NX) * (w + 10), (j // NX) * (h + 10)))
    sheet.save(d + "/sheet_%02d.png" % (k // per + 1))
print(len(files), "pages,", (len(files) + per - 1) // per, "sheets")
