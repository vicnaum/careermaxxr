# /// script
# requires-python = ">=3.11"
# dependencies = ["sentence-transformers>=3", "numpy"]
# ///
"""Embed atoms with BAAI/bge-base-en-v1.5 (MPS if available).
Writes data/atoms/<kind>.npy (float32, L2-normalized, row order = jsonl order).
Usage: uv run build/embed.py [principles cases phrasings]
"""
import json, pathlib, sys
import numpy as np
from sentence_transformers import SentenceTransformer

root = pathlib.Path(__file__).resolve().parent.parent
kinds = sys.argv[1:] or ["principles", "cases", "phrasings"]
text_of = {
    "principles": lambda r: f"{r.get('claim','')} {r.get('mechanism','')}",
    "cases": lambda r: f"{r.get('situation','')} {r.get('lesson','')}",
    "phrasings": lambda r: f"{r.get('use_when','')}: {r.get('line','')}",
}
model = SentenceTransformer("BAAI/bge-base-en-v1.5")
for k in kinds:
    rows = [json.loads(l) for l in open(root / f"data/atoms/{k}.jsonl")]
    vecs = model.encode([text_of[k](r) for r in rows], batch_size=64, normalize_embeddings=True, show_progress_bar=False)
    np.save(root / f"data/atoms/{k}.npy", vecs.astype(np.float32))
    print(k, vecs.shape)
