#!/bin/bash
# Download the prebuilt core search index (canon, cases, phrasings; bge-base-en-v1.5 vectors) from the GitHub release
# whose tag matches the current inputs, so setup.sh can skip embedding. Exit 1 if no matching release exists.
#   bash scripts/fetch_index.sh           download and unpack into data/
#   bash scripts/fetch_index.sh --tag     print the tag the current inputs map to (used when publishing)
#   bash scripts/fetch_index.sh --pack    write .scratch/index-core.tar.gz from the local build (for publishing)
# The book layer is never published: its index holds book passages. It is always built locally.
set -e
cd "$(dirname "$0")/.."
INPUTS="build/embed.py build/index.py data/atoms/cases.jsonl data/atoms/phrasings.jsonl data/canon/canon.json data/cases.jsonl data/phrasings.jsonl $(ls data/canon/D*.md | sort)"
TAG="index-$(cat $INPUTS | shasum -a 256 | cut -c1-12)"
FILES="data/atoms/cases.npy data/atoms/phrasings.npy data/index/canon.npy data/index/cases.npy data/index/phrasings.npy data/index/meta.json"
case "${1:-}" in
  --tag) echo "$TAG"; exit 0 ;;
  --pack) mkdir -p .scratch && tar -czf .scratch/index-core.tar.gz $FILES && echo ".scratch/index-core.tar.gz for release $TAG"; exit 0 ;;
esac
mkdir -p .scratch
URL="https://github.com/vicnaum/careermaxxr/releases/download/$TAG/index-core.tar.gz"
curl -fsSL "$URL" -o .scratch/index-core.tar.gz || { echo "    no prebuilt index for these inputs ($TAG)"; rm -f .scratch/index-core.tar.gz; exit 1; }
tar -xzf .scratch/index-core.tar.gz && rm .scratch/index-core.tar.gz
echo "    downloaded prebuilt index $TAG"
