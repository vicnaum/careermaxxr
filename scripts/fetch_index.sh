#!/bin/bash
# Download the prebuilt vectors of the public texts (canon, cases, phrasings; never the books) from the GitHub release, so that
# setup embeds only what changed since the release. build/index.py merges them into the store (data/index/vectors/).
#   bash scripts/fetch_index.sh    does nothing when the store already holds every public text
# Publishing a new one: uv run build/index.py --pack, then the gh command it prints.
set -e
cd "$(dirname "$0")/.."
REL=index-bge-base-v1   # the GitHub release with index-core.tar.gz
missing=$(python3 -I build/public_missing.py)
[ "$missing" = 0 ] && { echo "    the index already holds all public texts"; exit 0; }
OUT=data/index/import/release
mkdir -p "$OUT"
curl -fsSL "https://github.com/vicnaum/careermaxxr/releases/download/$REL/index-core.tar.gz" -o "$OUT.tar.gz" ||
  { echo "    could not download release $REL"; rm -f "$OUT.tar.gz"; exit 1; }
tar -xzf "$OUT.tar.gz" -C "$OUT" vectors.npy keys.json meta.json && rm "$OUT.tar.gz"
echo "    downloaded the prebuilt vectors of release $REL ($missing public texts were missing)"
