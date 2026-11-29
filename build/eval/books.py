# /// script
# requires-python = ">=3.11"
# dependencies = ["sentence-transformers>=3", "numpy", "rank-bm25"]
# ///
"""Book-layer eval: for each scenario (raw query + rewrites, fused), take the top 5 book passages and check whether
they come from a book that is a source of the scenario's expected canon entries (a proxy for relevance), and print the
top passage per scenario for eyeballing.
Usage: uv run build/eval/books.py
"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "scripts"))
from searchlib import Index, ROOT

S = json.loads((ROOT / "build/eval/scenarios.json").read_text())
RW = json.loads((ROOT / "build/eval/rewrites.json").read_text())
canon = {e["id"]: e for e in json.loads((ROOT / "data/canon/canon.json").read_text())}
idx = Index()
if "books" not in idx.X:
    sys.exit("no book layer")
hit = share = 0
for s in S:
    srcbooks = {b for i in s["expected"] for b in canon[i]["sources"] if not b.startswith("YouTube")}
    fused, rows = {}, {}
    for q in [s["query"]] + RW.get(s["id"], []):
        for r, row in enumerate(idx.search(q, coll="books", k=20)):
            fused[row["id"]] = fused.get(row["id"], 0) + 1 / (60 + r); rows[row["id"]] = row
    top = [rows[i] for i in sorted(fused, key=fused.get, reverse=True)[:5]]
    good = [t for t in top if any(t["book"].split(":")[0][:25] in b or b.split(":")[0][:25] in t["book"] for b in srcbooks)]
    hit += bool(good); share += len(good) / 5
    print(f"{s['id']} {len(good)}/5 · top: {top[0]['book'][:40]} › {top[0]['ctx'][:50]} | {top[0]['text'][:110]}")
print(f"\nscenarios with a passage from an expected entry's source book in top 5: {hit/len(S):.2f}; "
      f"share of top-5 passages from those books: {share/len(S):.2f}")
