# /// script
# requires-python = ">=3.11"
# dependencies = ["sentence-transformers>=3", "numpy"]
# ///
"""Optional book layer: chunk data/books/*.md into ~1,200-char passages (split on chapter/section headings and
paragraphs, with "Book › Chapter" context and line numbers) and embed them for search.
Writes data/index/books.npy and data/index/books.json; vectors come from the store (build/vectors.py). Skips quietly if data/books/ has no .md files.
Usage: uv run build/index_books.py
"""
import json, pathlib, re
import numpy as np

root = pathlib.Path(__file__).resolve().parent.parent
books = sorted((root / "data/books").glob("*.md")) if (root / "data/books").exists() else []
if not books:
    print("no data/books/*.md — book layer skipped (see README: 'Plugging in the books')")
    raise SystemExit(0)

TARGET, MAX = 1200, 2000
HEAD = re.compile(r"^(#{1,4}) (.+)|^\*\*(CHAPTER|PART|Chapter|Part) ?(.*?)\*\*\s*$|^(CHAPTER|PART|Chapter|Part|LAW) [\w ]{1,40}$|^=== page (\d+)")

def clean(s):
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)          # links -> text
    return re.sub(r"\s+", " ", s.replace("*", "")).strip()

chunks = []
for p in books:
    lines = p.read_text().split("\n")
    meta = {}
    if lines and lines[0] == "---":
        end = lines.index("---", 1)
        for l in lines[1:end]:
            k, _, v = l.partition(":"); meta[k.strip()] = v.strip().strip('"')
        start = end + 1
    else:
        start = 0
    title, author = meta.get("title", p.stem), meta.get("author", "")
    ctx, buf, b0, n = "", [], None, 0
    def flush(end):
        global buf, b0, n
        text = clean(" ".join(buf))
        digits = sum(ch.isdigit() for ch in text) / max(1, len(text))
        backmatter = digits > 0.05 or text.count("ibid") > 1 or text.count(" pp.") > 2
        if len(text) > 200 and not backmatter:
            chunks.append({"file": str(p.relative_to(root)), "book": title, "author": author, "ctx": ctx,
                           "l0": b0 + 1, "l1": end + 1, "text": text})
        buf, b0, n = [], None, 0
    for i in range(start, len(lines)):
        ln = lines[i]
        m = HEAD.match(ln.strip())
        if m:
            if buf:
                flush(i - 1)
            h = m.group(2) or (" ".join(x for x in (m.group(3), m.group(4)) if x)) or m.group(0)
            ctx = ("page " + m.group(6)) if m.group(6) else clean(h)[:90]
            continue
        if not ln.strip():
            if n >= TARGET:
                flush(i)
            continue
        if b0 is None:
            b0 = i
        buf.append(ln); n += len(ln)
        if n >= MAX:
            flush(i)
    if buf:
        flush(len(lines) - 1)
for i, c in enumerate(chunks, 1):
    c["id"] = f"B{i:05d}"
print(f"{len(books)} books -> {len(chunks)} passages")

import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vectors import embed  # unchanged passages and those from the books zip are not embedded again
X = embed([f"{c['book']}. {c['ctx']}. {c['text']}" for c in chunks])
out = root / "data/index"; out.mkdir(parents=True, exist_ok=True)
np.save(out / "books.npy", X.astype(np.float32))
(out / "books.json").write_text(json.dumps(chunks, ensure_ascii=False))
print("written data/index/books.npy + books.json")
