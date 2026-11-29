# /// script
# requires-python = ">=3.11"
# dependencies = ["sentence-transformers>=3", "numpy", "rank-bm25"]
# ///
"""Evaluate canon retrieval on build/eval/scenarios.json under several ranking variants.
Metrics per variant: recall@8 of 'expected', hit@8 (any expected), relevant@8 (expected+acceptable share), MRR.
Usage: uv run build/eval/run.py [--show]
"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "scripts"))
from searchlib import Index, ROOT

S = json.loads((ROOT / "build/eval/scenarios.json").read_text())
idx = Index()
VARIANTS = {
    "hybrid": {},
    "vec only": {"w_bm": 0},
    "bm25 only": {"w_vec": 0},
    "hybrid+tier.002": {"tier_boost": 0.002},
    "hybrid+tier.004": {"tier_boost": 0.004},
    "vec2:bm1+tier.003": {"w_vec": 2, "tier_boost": 0.003},
    "hybrid+situation": {"use_sit": True},
}
qvs = {s["id"]: idx.embed(s["query"]) for s in S}
for name, p in VARIANTS.items():
    p = dict(p); use_sit = p.pop("use_sit", False)
    rec = hit = rel = mrr = 0
    for s in S:
        res = [r["id"] for r in idx.search(s["query"], k=8, qv=qvs[s["id"]],
                                           situation=s.get("situation") if use_sit else None, **p)]
        exp, acc = set(s["expected"]), set(s["expected"]) | set(s.get("acceptable", []))
        rec += len(exp & set(res)) / len(exp)
        hit += bool(exp & set(res))
        rel += len(acc & set(res)) / 8
        rank = next((i + 1 for i, r in enumerate(res) if r in exp), None)
        mrr += 1 / rank if rank else 0
        if "--show" in sys.argv and name == "hybrid+tier.004":
            print(s["id"], "miss:", sorted(exp - set(res)), "| got:", res)
    n = len(S)
    print(f"{name:20s} recall@8 {rec/n:.2f}  hit@8 {hit/n:.2f}  relevant@8 {rel/n:.2f}  MRR {mrr/n:.2f}")

# --- multi-query: raw query + agent rewrites, fused by reciprocal rank across queries ---
RW = ROOT / "build/eval/rewrites.json"
if RW.exists():
    rw = json.loads(RW.read_text())
    for tb in (0.0, 0.004):
        for K in (8, 12, 16):
            rec = hit = rel = 0
            for s in S:
                qs = [s["query"]] + rw.get(s["id"], [])
                fused = {}
                for q in qs:
                    for r, row in enumerate(idx.search(q, k=20, tier_boost=tb)):
                        fused[row["id"]] = fused.get(row["id"], 0) + 1 / (60 + r)
                res = sorted(fused, key=fused.get, reverse=True)[:K]
                exp, acc = set(s["expected"]), set(s["expected"]) | set(s.get("acceptable", []))
                rec += len(exp & set(res)) / len(exp); hit += bool(exp & set(res)); rel += len(acc & set(res)) / K
            n = len(S)
            print(f"multi-query tier={tb} @{K:<3d} recall {rec/n:.2f}  hit {hit/n:.2f}  relevant {rel/n:.2f}")
