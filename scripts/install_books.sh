#!/bin/bash
# Install the optional book layer from a zip (or a folder) of converted books, then index it.
# Accepts careermaxxr-books.zip (any layout: every *.md inside is used) or a folder containing *.md files.
# Usage: bash scripts/install_books.sh /path/to/careermaxxr-books.zip [--copy-only]
#   --copy-only   just put the files in data/books/ (setup.sh will index them) — use when running setup.sh next
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SRC="${1:?usage: bash scripts/install_books.sh <books.zip | folder> [--copy-only]}"
[ -e "$SRC" ] || { echo "not found: $SRC"; exit 1; }
mkdir -p "$ROOT/data/books"
if [ -d "$SRC" ]; then
  find "$SRC" -type f -name '*.md' ! -iname 'readme*' -exec cp {} "$ROOT/data/books/" \;
else
  # extract only the .md files, flattened, straight into data/books (no temp folder)
  unzip -joq "$SRC" '*.md' -x '__MACOSX/*' -d "$ROOT/data/books" 2>&1 | grep -v '^caution: excluded' || true
fi
n=$(ls "$ROOT/data/books"/*.md 2>/dev/null | wc -l | tr -d ' ')
[ "$n" -gt 0 ] || { echo "no .md files found in $SRC"; exit 1; }
known="$(tail -n +2 "$ROOT/build/books.tsv" | cut -f1)"
for f in "$ROOT/data/books"/*.md; do
  s="$(basename "$f" .md)"
  echo "$known" | grep -qx "$s" || echo "note: $s.md is not listed in build/books.tsv (indexed anyway)"
done
echo "data/books/ now has $n book files"
[ "${2:-}" = "--copy-only" ] && { echo "copied only; run 'bash setup.sh' to index them"; exit 0; }
command -v uv >/dev/null || { echo "uv not found — install it, then run: uv run build/index_books.py"; exit 1; }
cd "$ROOT" && uv run build/index_books.py
echo "Book layer installed. Search now shows a 'books' group (uv run scripts/search.py \"...\" --only books)."
