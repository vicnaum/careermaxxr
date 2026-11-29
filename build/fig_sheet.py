"""Contact sheet of figure images for one or more slugs (from build/figures/inventory.tsv).
Usage: python3 -I build/fig_sheet.py <out.png> <slug> [slug...]
"""
import csv, io, pathlib, sys, zipfile
from PIL import Image

root = pathlib.Path(__file__).resolve().parent.parent
out, slugs = sys.argv[1], set(sys.argv[2:])
books = {b["slug"]: b for b in csv.DictReader(open(root / "build/books.tsv"), delimiter="\t")}
rows = [r for r in csv.DictReader(open(root / "build/figures/inventory.tsv"), delimiter="\t")
        if r["slug"] in slugs and r["figure"] == "1"]
tiles = []
for r in rows:
    z = zipfile.ZipFile(root / "books-src" / books[r["slug"]]["source"])
    im = Image.open(io.BytesIO(z.read(r["image"]))).convert("RGB")
    im.thumbnail((220, 220))
    tiles.append(im)
cols = 8
rws = (len(tiles) + cols - 1) // cols
sheet = Image.new("RGB", (cols * 230, max(1, rws) * 230), "white")
for i, t in enumerate(tiles):
    sheet.paste(t, ((i % cols) * 230 + 5, (i // cols) * 230 + 5))
sheet.save(out)
print(len(tiles), "tiles ->", out)
