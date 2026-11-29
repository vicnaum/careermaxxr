"""Split data/books/<slug>.md into extraction units of <= MAX words, cutting at chapter-like lines when possible.
Writes build/units/books/<slug>--NN.md (each starts with a one-line provenance header) and build/units/books.tsv.
Usage: python3 -I build/split_books.py [--max 20000] [--skip slug,slug]
"""
import argparse, csv, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser()
ap.add_argument("--max", type=int, default=20000)
ap.add_argument("--skip", default="how-to-win-friends-classic")
args = ap.parse_args()
skip = set(filter(None, args.skip.split(",")))

CHAPTER = re.compile(r"^(#{1,3} |\*\*)?(CHAPTER|Chapter|PART|Part [IVX\d]|LAW \d|Law \d|=== page)\b|^#{1,2} ")
out_dir = root / "build/units/books"
out_dir.mkdir(parents=True, exist_ok=True)
books = {r["slug"]: r for r in csv.DictReader(open(root / "build/books.tsv"), delimiter="\t")}
index = []

def words(s):
    return len(s.split())

for slug, meta in books.items():
    if slug in skip:
        continue
    text = (root / "data/books" / f"{slug}.md").read_text()
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    lines = text.split("\n")
    # sections = runs of lines starting at chapter-like lines
    sections, cur = [], []
    for ln in lines:
        if CHAPTER.match(ln) and words("\n".join(cur)) > 1500:
            sections.append(cur); cur = []
        cur.append(ln)
    sections.append(cur)
    # further split oversize sections at blank lines
    pieces = []
    for sec in sections:
        buf = []
        for ln in sec:
            buf.append(ln)
            if ln.strip() == "" and words("\n".join(buf)) >= args.max:
                pieces.append(buf); buf = []
        if buf:
            pieces.append(buf)
    # greedily pack pieces into units <= max
    units, cur = [], []
    for p in pieces:
        if cur and words("\n".join(cur + p)) > args.max:
            units.append(cur); cur = []
        cur += p
    if cur:
        units.append(cur)
    for i, u in enumerate(units, 1):
        uid = f"{slug}--{i:02d}"
        head = f"<!-- unit {uid} | {meta['title']} | {meta['author']} | {meta['year']} | part {i} of {len(units)} -->\n"
        body = "\n".join(u).strip() + "\n"
        (out_dir / f"{uid}.md").write_text(head + body)
        index.append((uid, slug, i, len(units), words(body)))

with open(root / "build/units/books.tsv", "w") as f:
    f.write("unit\tslug\tpart\tof\twords\n")
    for row in index:
        f.write("\t".join(map(str, row)) + "\n")
print(len(index), "units;", sum(r[4] for r in index), "words; max", max(r[4] for r in index))
