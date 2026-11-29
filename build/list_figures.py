"""Inventory images inside the source epubs to see which are real figures (not covers/ornaments).
Usage: python3 -I build/list_figures.py   (from project root)
Writes build/figures/inventory.tsv: slug, image path in epub, width, height, bytes, referenced-by (xhtml file).
Heuristic "figure": width>=300 and height>=150 and bytes>=8000, not the cover.
"""
import csv, io, pathlib, re, zipfile
from PIL import Image

root = pathlib.Path(__file__).resolve().parent.parent
books = list(csv.DictReader(open(root / "build/books.tsv"), delimiter="\t"))
out = root / "build/figures"; out.mkdir(parents=True, exist_ok=True)
rows, summary = [], []
for b in books:
    src = b["source"]
    if not src.endswith(".epub") or src.startswith("(OCR)") or b["slug"] == "how-to-win-friends-classic":
        continue
    z = zipfile.ZipFile(root / "books-src" / src)
    names = z.namelist()
    refs = {}
    for n in names:
        if re.search(r"\.x?html?$", n, re.I):
            for m in re.finditer(r'(?:src|href)="([^"]+\.(?:jpe?g|png|gif|svg))"', z.read(n).decode("utf8", "ignore"), re.I):
                refs.setdefault(pathlib.PurePosixPath(m.group(1)).name, n)
    figs = 0
    for n in names:
        if not re.search(r"\.(jpe?g|png|gif)$", n, re.I) or "cover" in n.lower():
            continue
        data = z.read(n)
        try:
            w, h = Image.open(io.BytesIO(data)).size
        except Exception:
            continue
        is_fig = w >= 300 and h >= 150 and len(data) >= 8000
        figs += is_fig
        rows.append((b["slug"], n, w, h, len(data), refs.get(pathlib.PurePosixPath(n).name, ""), int(is_fig)))
    summary.append((b["slug"], figs))
with open(out / "inventory.tsv", "w") as f:
    f.write("slug\timage\tw\th\tbytes\tref\tfigure\n")
    for r in rows:
        f.write("\t".join(map(str, r)) + "\n")
for s, n in sorted(summary, key=lambda x: -x[1]):
    if n:
        print(f"{n:4d}  {s}")
print("total figures:", sum(n for _, n in summary))
