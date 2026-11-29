#!/bin/bash
# OCR a page-image epub unpacked by pdftohtml naming (index-<page>_<n>.png):
# takes the largest image per page, OCRs pages in order into one text file with page markers.
DIR="$1"; OUT="$2"
: > "$OUT"
last=$(ls "$DIR"/index-*_*.png | sed -E 's/.*index-([0-9]+)_.*/\1/' | sort -n | tail -1)
for p in $(seq 1 "$last"); do
  img=$(ls -S "$DIR"/index-${p}_*.png 2>/dev/null | head -1)
  [ -z "$img" ] && continue
  echo "=== page $p" >> "$OUT"
  tesseract "$img" - 2>/dev/null >> "$OUT"
done
echo "done: $last pages"
