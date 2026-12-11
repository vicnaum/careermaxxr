#!/bin/bash
# careermaxxr setup: build the local search index and link the skill into Claude Code.
#   bash setup.sh            core index (downloaded from the release, or ~4 min to build) + book layer if books are present (~10 min more)
#   bash setup.sh --no-books skip the book layer even if books are present
# Requires uv (https://docs.astral.sh/uv/). Books are optional and never committed — see README "Plugging in the books".
set -e
cd "$(dirname "$0")"
command -v uv >/dev/null || { echo "Install uv first: https://docs.astral.sh/uv/"; exit 1; }

echo "1/4 core index: prebuilt download from the GitHub release, if one matches these inputs..."
if bash scripts/fetch_index.sh; then
  echo "2/4 core index downloaded; skipping the embedding step"
else
  echo "    embedding cases and phrasings (bge-base-en-v1.5, downloaded once)..."
  uv run build/embed.py cases phrasings
  echo "2/4 building the core search index..."
  uv run build/index.py
fi

echo "3/4 book layer (optional)..."
if [ "${1:-}" = "--no-books" ]; then
  echo "    skipped (--no-books)"
else
  if [ -d books-src ] && ls books-src/* >/dev/null 2>&1; then
    echo "    converting ebooks in books-src/ -> data/books/ (already-converted ones are kept)"
    bash build/convert_books.sh
  fi
  if ls data/books/*.md >/dev/null 2>&1; then
    echo "    indexing $(ls data/books/*.md | wc -l | tr -d ' ') books into passages..."
    uv run build/index_books.py
  else
    echo "    no books on this machine — the skill works without them (canon already distils them)."
  fi
fi

echo "4/4 linking the skill..."
mkdir -p ~/.claude/skills
LINK=~/.claude/skills/careermaxxr
if [ -L "$LINK" ] || [ -e "$LINK" ]; then
  target="$(readlink "$LINK" 2>/dev/null || echo "$LINK (not a symlink)")"
  if [ "$target" = "$(pwd)" ]; then echo "    skill link OK -> $target"
  else echo "    NOTE: $LINK already exists -> $target (left alone; /careermaxxr uses THAT copy). To use this one: ln -sfn \"$(pwd)\" $LINK"; fi
else
  ln -s "$(pwd)" "$LINK" && echo "    linked $LINK -> $(pwd)"
fi
echo "Done. Optional: export CAREERMAXXR_HOME=~/path/to/private/folder (default ~/.careermaxxr). Then run /careermaxxr in Claude Code."
