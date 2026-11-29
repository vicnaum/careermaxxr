"""Prepend YAML front matter (from build/books.tsv) to data/books/<slug>.md files that lack it.
Usage: python3 -I build/add_headers.py   (from project root)
"""
import csv, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
with open(root / "build/books.tsv") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        p = root / "data/books" / f"{row['slug']}.md"
        text = p.read_text()
        if text.startswith("---\n"):
            continue
        head = (f"---\ntitle: \"{row['title']}\"\nauthor: \"{row['author']}\"\n"
                f"year: {row['year']}\nsource: \"{row['source']}\"\n---\n\n")
        p.write_text(head + text.lstrip())
        print("header added:", row["slug"])
