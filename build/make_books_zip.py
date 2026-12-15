"""Pack the private book layer: careermaxxr-books.zip in the repo folder (git-ignored, never publish it).

Contents: books/*.md and vectors/ (the whole vector store, books included), so the other machine embeds nothing.
Run build/index_books.py first. Install elsewhere with: bash scripts/install_books.sh careermaxxr-books.zip
"""
import pathlib, zipfile
ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "careermaxxr-books.zip"
books = sorted((ROOT / "data/books").glob("*.md"))
if not books:
    raise SystemExit("no data/books/*.md on this machine")
README = f"""careermaxxr - book layer (private, do not publish)

Converted text of the {len(books)} books the careermaxxr knowledge base was distilled from (one .md per book, YAML header with
title/author/year), plus their search vectors (vectors/). It adds searchable original passages to the skill; the skill works
without it.

Install (or ask your agent: "install the careermaxxr books from this zip"):
    cd ~/github/careermaxxr && bash scripts/install_books.sh /path/to/careermaxxr-books.zip
This copies the .md files into data/books/ (git-ignored) and merges the vectors, so nothing is embedded: about a minute.
"""
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("careermaxxr-books/README.txt", README)
    for p in books:
        z.write(p, f"careermaxxr-books/books/{p.name}")
    for name in ("vectors.npy", "keys.json", "meta.json"):
        z.write(ROOT / "data/index/vectors" / name, f"careermaxxr-books/vectors/{name}")
print(f"{OUT}: {len(books)} books, {OUT.stat().st_size / 1e6:.1f} MB")
