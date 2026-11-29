# /// script
# requires-python = ">=3.11"
# dependencies = ["sentence-transformers>=3", "numpy", "rank-bm25"]
# ///
"""Build the search index: canon entries (new embeddings) + cases + phrasings (reuse atom embeddings).
Writes data/index/{canon,cases,phrasings}.npy and data/index/meta.json (row metadata per collection).
Usage: uv run build/index.py
"""
import json, pathlib, re
import numpy as np
from sentence_transformers import SentenceTransformer

root = pathlib.Path(__file__).resolve().parent.parent
out = root / "data/index"; out.mkdir(parents=True, exist_ok=True)
canon = json.loads((root / "data/canon/canon.json").read_text())
files = {p.name.split("-")[0]: p for p in (root / "data/canon").glob("D*.md")}

# line numbers of each entry heading in its domain file, for Read hints
lines = {}
for dom, p in files.items():
    ids = [(i + 1, m.group(1)) for i, l in enumerate(p.read_text().splitlines())
           if (m := re.match(r"^### (D\d+\.\d+) ", l))]
    for k, (ln, cid) in enumerate(ids):
        end = ids[k + 1][0] - 1 if k + 1 < len(ids) else ln + 25
        lines[cid] = (str(p.relative_to(root)), ln, end)

model = SentenceTransformer("BAAI/bge-base-en-v1.5")
texts = [f"{e['title']}. {e['claim']} {e['mechanism']} {e['staff_eng']}" for e in canon]
np.save(out / "canon.npy", model.encode(texts, batch_size=64, normalize_embeddings=True).astype(np.float32))
meta = {"canon": [{"id": e["id"], "tier": e["tier"], "title": e["title"], "claim": e["claim"],
                   "audience": e.get("audience"), "dup": e.get("duplicate_of"), "see_also": e.get("see_also") or [],
                   "n_cases": len(e.get("cases") or []), "n_phr": len(e.get("phrasings") or []),
                   "situations": e.get("situations") or [], "section": e["section"],
                   "file": lines.get(e["id"], ("", 0, 0))[0], "l0": lines.get(e["id"], ("", 0, 0))[1],
                   "l1": lines.get(e["id"], ("", 0, 0))[2], "text": texts[i] + " " + (e.get("how") or "")}
                  for i, e in enumerate(canon)]}
# cases / phrasings: the deduped, canon-linked files from build/link.py; embeddings reused from atoms by row
for kind in ("cases", "phrasings"):
    atom_ids = [json.loads(l)["id"] for l in open(root / f"data/atoms/{kind}.jsonl")]
    pos = {a: i for i, a in enumerate(atom_ids)}
    A = np.load(root / f"data/atoms/{kind}.npy")
    rows = [json.loads(l) for l in open(root / f"data/{kind}.jsonl")]
    np.save(out / f"{kind}.npy", A[[pos[r["id"]] for r in rows]])
    m = []
    for r in rows:
        base = {"id": r["id"], "src": r["source"], "where": r.get("where") or "", "situations": r.get("situations") or [],
                "canon": r.get("canon") or []}
        if kind == "cases":
            base["text"] = (f"{r.get('situation') or ''} {r.get('what_happened') or ''} Lesson: {r.get('lesson') or ''}"
                            + (f" Mistake: {r['mistake']}" if r.get("mistake") else "")
                            + (f" Better: {r['better_move']}" if r.get("better_move") else "")
                            + (f" At work: {r['workplace_analog']}" if r.get("workplace_analog") else ""))
        else:
            base["text"] = (f"When: {r.get('use_when') or ''} — \"{r.get('line') or ''}\""
                            + (" (AVOID" + (f"; instead: {r['instead']}" if r.get("instead") else "") + ")" if r.get("avoid") else "")
                            + f" Why: {r.get('why') or ''}")
        m.append(base)
    meta[kind] = m
(out / "meta.json").write_text(json.dumps(meta, ensure_ascii=False))
print({k: len(v) for k, v in meta.items()})
