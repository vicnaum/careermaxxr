"""Extract figure images (inventory figure==1) with surrounding text context, per book.
Also adds Minto exhibit pages (OCR pages mentioning 'Exhibit') from the page-image epub.
Writes build/figures/<slug>/NNN.<ext> and build/figures/<slug>/manifest.json:
  [{"file": "...", "context_before": "...", "context_after": "...", "heading": "..."}]
Usage: python3 -I build/extract_figures.py   (from project root)
"""
import csv, html, io, json, pathlib, re, zipfile
from PIL import Image

root = pathlib.Path(__file__).resolve().parent.parent
books = {b["slug"]: b for b in csv.DictReader(open(root / "build/books.tsv"), delimiter="\t")}
import sys
EXTRA = "--extra" in sys.argv
def wanted(r):
    if not EXTRA:
        return r["figure"] == "1"
    return r["figure"] == "0" and int(r["w"]) >= 150 and int(r["h"]) >= 60 and int(r["bytes"]) >= 2500
inv = [r for r in csv.DictReader(open(root / "build/figures/inventory.tsv"), delimiter="\t") if wanted(r)]

def clean(s):
    s = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()

by_slug = {}
for r in inv:
    by_slug.setdefault(r["slug"], []).append(r)

for slug, rows in by_slug.items():
    z = zipfile.ZipFile(root / "books-src" / books[slug]["source"])
    out = root / "build/figures" / (slug + ("-extra" if EXTRA else ""))
    out.mkdir(parents=True, exist_ok=True)
    manifest = []
    for i, r in enumerate(rows, 1):
        data = z.read(r["image"])
        ext = pathlib.Path(r["image"]).suffix.lower()
        f = out / f"{i:03d}{ext}"
        if ext == ".gif":
            f = out / f"{i:03d}.png"
            Image.open(io.BytesIO(data)).convert("RGB").save(f)
        else:
            f.write_bytes(data)
        before = after = heading = ""
        if r["ref"]:
            page = z.read(r["ref"]).decode("utf8", "ignore")
            name = pathlib.PurePosixPath(r["image"]).name
            pos = page.find(name)
            if pos >= 0:
                b, a = page[:pos], page[pos:]
                before, after = clean(b)[-700:], clean(a)[:700]
                hs = re.findall(r"<h[1-4][^>]*>(.*?)</h[1-4]>", b, flags=re.S)
                heading = clean(hs[-1]) if hs else ""
        manifest.append({"file": str(f.relative_to(root)), "context_before": before,
                         "context_after": after, "heading": heading})
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1))
    print(f"{slug}: {len(manifest)}")

if EXTRA:
    raise SystemExit(0)
# Minto: exhibit pages from the OCR text
md = (root / "data/books/pyramid-principle.md").read_text()
pages = re.split(r"^=== page (\d+)\s*$", md, flags=re.M)
src = root / "books-src" / "The Minto Pyramid Principle (3rd ed, scanned) - Barbara Minto.epub"
z = zipfile.ZipFile(src)
imgs = {}
for n in z.namelist():
    m = re.search(r"index-(\d+)_\d+\.png$", n)
    if m:
        p = int(m.group(1))
        if p not in imgs or z.getinfo(n).file_size > z.getinfo(imgs[p]).file_size:
            imgs[p] = n
out = root / "build/figures/pyramid-principle"
out.mkdir(parents=True, exist_ok=True)
manifest = []
for k in range(1, len(pages) - 1, 2):
    p, text = int(pages[k]), pages[k + 1]
    if re.search(r"\bExhibit\b", text) and p in imgs:
        f = out / f"page-{p:03d}.png"
        f.write_bytes(z.read(imgs[p]))
        manifest.append({"file": str(f.relative_to(root)), "context_before": "",
                         "context_after": re.sub(r"\s+", " ", text)[:900], "heading": f"book page image {p}"})
(out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1))
print(f"pyramid-principle: {len(manifest)}")
