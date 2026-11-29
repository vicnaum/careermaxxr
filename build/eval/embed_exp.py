# /// script
# requires-python = ">=3.11"
# dependencies = ["sentence-transformers>=3", "numpy"]
# ///
"""Experiment: which canon text + embedding model gives the best vector recall on the eval set?
Usage: uv run build/eval/embed_exp.py
"""
import json, pathlib
import numpy as np
from sentence_transformers import SentenceTransformer

root = pathlib.Path(__file__).resolve().parents[2]
canon = json.loads((root / "data/canon/canon.json").read_text())
S = json.loads((root / "build/eval/scenarios.json").read_text())
ok = np.array([not e.get("duplicate_of") and e.get("audience") != "manager" for e in canon])
ids = [e["id"] for e in canon]
TEXTS = {
    "base": lambda e: f"{e['title']}. {e['claim']} {e['mechanism']} {e['staff_eng']}",
    "rich": lambda e: (f"{e['section']}: {e['title']}. {e['claim']} {e['how']} {e['staff_eng']} "
                       f"Situations: {', '.join(e.get('situations') or [])}. {' '.join(e.get('terms') or [])}"),
    "short": lambda e: f"{e['title']}. {e['claim']} {e['staff_eng']}",
}
MODELS = {"bge-base": ("BAAI/bge-base-en-v1.5", "Represent this sentence for searching relevant passages: "),
          "bge-large": ("BAAI/bge-large-en-v1.5", "Represent this sentence for searching relevant passages: ")}
for mname, (mid, pre) in MODELS.items():
    model = SentenceTransformer(mid)
    Q = model.encode([pre + s["query"] for s in S], normalize_embeddings=True)
    for tname, f in TEXTS.items():
        X = model.encode([f(e) for e in canon], batch_size=32, normalize_embeddings=True)
        rec = hit = 0
        for qi, s in enumerate(S):
            sc = X @ Q[qi]; sc[~ok] = -9
            top = {ids[i] for i in np.argsort(-sc)[:8]}
            exp = set(s["expected"])
            rec += len(exp & top) / len(exp); hit += bool(exp & top)
        print(f"{mname:9s} {tname:6s} recall@8 {rec/len(S):.2f} hit@8 {hit/len(S):.2f}", flush=True)
