#!/bin/bash
# Install the optional book layer from a zip (or a folder) of converted books, then index it.
# Accepts: careermaxxr-books.zip (any layout — every *.md inside is used), or a folder containing *.md files.
# Usage: bash scripts/install_books.sh /path/to/careermaxxr-books.zip
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SRC="${1:?usage: bash scripts/install_books.sh <books.zip | folder>}"
[ -e "$SRC" ] || { echo "not found: $SRC"; exit 1; }
if [ -d "$SRC" ]; then
  DIR="$SRC"
else
  DIR="$(mktemp -d)"
  unzip -q "$SRC" -d "$DIR"
fi
mkdir -p "$ROOT/data/books"
known="$(tail -n +2 "$ROOT/build/books.tsv" | cut -f1)"
n=0; unknown=0
while IFS= read -r f; do
  base="$(basename "$f")"
  case "$base" in README*|readme*) continue ;; esac
  slug="${base%.md}"
  echo "$known" | grep -qx "$slug" || { echo "note: $base is not in build/books.tsv (indexed anyway)"; unknown=$((unknown+1)); }
  cp "$f" "$ROOT/data/books/$base"
  n=$((n+1))
done < <(find "$DIR" -type f -name '*.md' -not -path '*/__MACOSX/*')
[ "$n" -gt 0 ] || { echo "no .md files found in $SRC"; exit 1; }
echo "copied $n book files into data/books/ ($unknown not listed in books.tsv)"
command -v uv >/dev/null || { echo "uv not found — install it, then run: uv run build/index_books.py"; exit 1; }
cd "$ROOT" && uv run build/index_books.py
echo "Book layer installed. Search now shows a 'books' group (uv run scripts/search.py \"...\" --only books)."
