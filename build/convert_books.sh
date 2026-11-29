#!/bin/bash
# Convert books-src/ ebooks listed in build/books.tsv to data/books/<slug>.md (the optional, local-only book layer).
# epub -> pandoc gfm (images dropped); mobi -> calibre ebook-convert to epub first; "(OCR) X" -> tesseract on page images.
# Books whose source file is missing, or whose converter isn't installed, are skipped with a message.
# Skips books whose .md already exists. Usage: bash build/convert_books.sh   (from anywhere)
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$ROOT/books-src"; OUT="$ROOT/data/books"; TMP="$ROOT/build/tmp"
mkdir -p "$OUT" "$TMP"
have() { command -v "$1" >/dev/null 2>&1; }
missing_tools=""
have pandoc || missing_tools="$missing_tools pandoc"
have ebook-convert || missing_tools="$missing_tools calibre(ebook-convert)"
have tesseract || missing_tools="$missing_tools tesseract"
[ -n "$missing_tools" ] && echo "note: not installed:$missing_tools — books needing them are skipped (macOS: brew install pandoc tesseract; brew install --cask calibre)"

ok=0; skipped=0
while IFS=$'\t' read -r slug source title author year; do
  dest="$OUT/$slug.md"
  [ -s "$dest" ] && { ok=$((ok+1)); continue; }
  file="${source#(OCR) }"
  if [ ! -f "$SRC/$file" ]; then echo "skip $slug: not found in books-src/: $file"; skipped=$((skipped+1)); continue; fi
  header="---\ntitle: \"$title\"\nauthor: \"$author\"\nyear: $year\nsource: \"$source\"\n---\n"
  case "$source" in
    "(OCR) "*)
      have tesseract || { echo "skip $slug: needs tesseract"; skipped=$((skipped+1)); continue; }
      pages="$TMP/$slug-pages"; mkdir -p "$pages"
      unzip -oq "$SRC/$file" -d "$pages"
      echo "OCR $slug (several minutes)..."
      bash "$ROOT/build/ocr_pages.sh" "$pages" "$TMP/$slug.txt" >/dev/null
      { printf "%b\n" "$header"; cat "$TMP/$slug.txt"; } > "$dest" ;;
    *.mobi)
      { have ebook-convert && have pandoc; } || { echo "skip $slug: needs calibre + pandoc"; skipped=$((skipped+1)); continue; }
      ebook-convert "$SRC/$source" "$TMP/$slug.epub" >/dev/null 2>&1
      { printf "%b\n" "$header"; pandoc "$TMP/$slug.epub" -t gfm-raw_html --wrap=none --lua-filter "$ROOT/build/noimg.lua"; } > "$dest" ;;
    *.epub)
      have pandoc || { echo "skip $slug: needs pandoc"; skipped=$((skipped+1)); continue; }
      { printf "%b\n" "$header"; pandoc "$SRC/$source" -t gfm-raw_html --wrap=none --lua-filter "$ROOT/build/noimg.lua"; } > "$dest" ;;
  esac
  echo "ok   $slug  $(wc -w < "$dest") words"; ok=$((ok+1))
done < <(tail -n +2 "$ROOT/build/books.tsv")
echo "books: $ok converted/present, $skipped skipped"
