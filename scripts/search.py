# /// script
# requires-python = ">=3.11"
# dependencies = ["sentence-transformers>=3", "numpy", "rank-bm25"]
# ///
"""Hybrid multi-query search over the careermaxxr knowledge base (canon, cases, phrasings).

Usage:
  uv run scripts/search.py "query 1" ["query 2" ...] [--k 10] [--only canon|cases|phrasings|books]
                           [--situation tag] [--tier core] [--for ic|all]
  uv run scripts/search.py --id D7.002      # where an entry lives (file + line range)

Give the user's situation in their own words AND 3-4 focused rephrasings (core situation, the user's own gap, the other
party's dynamics, the next move). Rankings from each query are fused (reciprocal rank) with a small boost for core
entries; measured on build/eval this raises 'at least one ideal entry in top 8' from ~55% (one raw query) to ~90%.
Default --for ic hides manager-only entries and always hides entries marked as duplicates of another.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

args = sys.argv[1:]
def opt(name, default=None):
    if name in args:
        i = args.index(name); v = args[i + 1]; del args[i:i + 2]; return v
    return default

k = int(opt("--k", 10)); only = opt("--only"); sit = opt("--situation"); tier = opt("--tier")
aud = opt("--for", "ic"); cid = opt("--id")
if cid:
    import json
    from searchlib import ROOT
    meta = json.loads((ROOT / "data/index/meta.json").read_text())
    e = next((x for x in meta["canon"] if x["id"] == cid), None)
    print(f"{cid}: {e['file']} lines {e['l0']}-{e['l1']}" if e else "not found"); sys.exit()
queries = [a for a in args if a.strip()]
if not queries:
    print(__doc__); sys.exit(1)

from searchlib import Index
idx = Index()
qvs = [idx.embed(q) for q in queries]
colls = [only] if only else ["canon", "cases", "phrasings"] + (["books"] if "books" in idx.X else [])
if only == "books" and "books" not in idx.X:
    print("No book layer on this machine (see README: 'Plugging in the books')."); sys.exit()
for coll in colls:
    n = k if coll == "canon" else (max(3, k // 3) if coll == "books" else max(4, k // 2))
    fused, rows = {}, {}
    for q, qv in zip(queries, qvs):
        for r, row in enumerate(idx.search(q, coll=coll, k=25, situation=sit, tier=tier, audience=aud,
                                           tier_boost=0.004 if coll == "canon" else 0, qv=qv)):
            fused[row["id"]] = fused.get(row["id"], 0) + 1 / (60 + r)
            rows[row["id"]] = row
    top = sorted(fused, key=fused.get, reverse=True)[:n]
    print(f"\n== {coll} ==")
    for i in top:
        r = rows[i]
        if coll == "canon":
            extra = (f" · {r['n_cases']} cases" if r.get("n_cases") else "") + (f" · {r['n_phr']} lines" if r.get("n_phr") else "") \
                + (f" · see also {', '.join(r['see_also'])}" if r.get("see_also") else "")
            print(f"{r['id']} [{r['tier']}] {r['title']} — {r['claim'][:170]}\n    Read {r['file']} lines {r['l0']}-{r['l1']}{extra}")
        elif coll == "books":
            print(f"{r['book']} › {r['ctx'] or '-'}\n    Read {r['file']} lines {r['l0']}-{r['l1']}\n    {r['text'][:260]}")
        else:
            link = f" → canon {', '.join(r['canon'])}" if r.get("canon") else ""
            print(f"{r['id']} ({r['src']}, {r['where']}){link}\n    {r['text'][:320]}")
