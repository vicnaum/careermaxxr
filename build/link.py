# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "sentence-transformers>=3"]
# ///
"""Dedupe cases and phrasings, link them to canon entries, and write the public data files.
- cases: near-duplicates (cos >= 0.93, e.g. skits re-cut into compilations) collapse to the longest; canon links from the
  extractor's principle_refs (via atom2canon), else nearest canon entries by meaning (top-2, cos >= 0.62).
- phrasings: near-duplicates (cos >= 0.95) collapse; each linked to the nearest canon entry (cos >= 0.55).
Writes data/cases.jsonl, data/phrasings.jsonl and adds "cases"/"phrasings" id lists to data/canon/canon.json.
Usage: uv run build/link.py   (needs data/index/canon.npy from build/index.py)
"""
import json, pathlib
import numpy as np

root = pathlib.Path(__file__).resolve().parent.parent
canon = json.loads((root / "data/canon/canon.json").read_text())
cids = [e["id"] for e in canon]
CV = np.load(root / "data/index/canon.npy")
a2c = json.loads((root / "data/canon/atom2canon.json").read_text())
p2a = {}
for l in open(root / "data/atoms/principles.jsonl"):
    r = json.loads(l); p2a[(r["unit"], r["local_index"])] = r["id"]

def dedupe(X, thr, length):
    S = X @ X.T
    parent = list(range(len(X)))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]; i = parent[i]
        return i
    ii, jj = np.where(np.triu(S, 1) >= thr)
    for i, j in zip(ii, jj):
        a, b = find(i), find(j)
        if a != b:
            parent[b] = a
    groups = {}
    for i in range(len(X)):
        groups.setdefault(find(i), []).append(i)
    keep = {}
    for g in groups.values():
        best = max(g, key=length)
        keep[best] = [k for k in g if k != best]
    return keep

def nearest(v, k, thr):
    s = CV @ v
    top = np.argsort(-s)[:k]
    return [cids[t] for t in top if s[t] >= thr]

src = lambda r: f"YouTube: {r['channel']}" if r.get("channel") else r.get("src_title", "")
by_canon_c, by_canon_f = {}, {}

rows = [json.loads(l) for l in open(root / "data/atoms/cases.jsonl")]
X = np.load(root / "data/atoms/cases.npy")
keep = dedupe(X, 0.93, lambda i: len(rows[i].get("what_happened") or ""))
with open(root / "data/cases.jsonl", "w") as f:
    for i in sorted(keep):
        r = rows[i]
        refs = sorted({a2c[p2a[(r["unit"], j)]] for j in (r.get("principle_refs") or [])
                       if (r["unit"], j) in p2a and p2a[(r["unit"], j)] in a2c})
        link = refs or nearest(X[i], 2, 0.62)
        out = {"id": r["id"], "source": src(r), "where": r.get("where"), "domain": r.get("domain"),
               "situations": r.get("situations") or [], "situation": r.get("situation"), "roles": r.get("roles"),
               "what_happened": r.get("what_happened"), "lesson": r.get("lesson"), "mistake": r.get("mistake"),
               "better_move": r.get("better_move"), "workplace_analog": r.get("workplace_analog"),
               "canon": link, "link": "refs" if refs else ("meaning" if link else None),
               "duplicates": [rows[k]["id"] for k in keep[i]]}
        f.write(json.dumps(out, ensure_ascii=False) + "\n")
        for c in link:
            by_canon_c.setdefault(c, []).append(r["id"])
print("cases", len(rows), "->", len(keep), "kept;",
      sum(1 for i in keep if not by_canon_c), "")

rows = [json.loads(l) for l in open(root / "data/atoms/phrasings.jsonl")]
X = np.load(root / "data/atoms/phrasings.npy")
# canon entries per source unit (via member principles), to prefer same-source links
unit_canon = {}
cpos = {c: i for i, c in enumerate(cids)}
for (unit, _), aid in p2a.items():
    if aid in a2c:
        unit_canon.setdefault(unit, set()).add(a2c[aid])
def link_phrasing(r, v):
    cand = [cpos[c] for c in unit_canon.get(r["unit"], ()) if c in cpos]
    if cand:
        s = CV[cand] @ v
        j = int(np.argmax(s))
        if s[j] >= 0.55:
            return [cids[cand[j]]], "same-source"
    best = nearest(v, 1, 0.68)
    return best, ("meaning" if best else None)
keep = dedupe(X, 0.95, lambda i: len(rows[i].get("why") or ""))
with open(root / "data/phrasings.jsonl", "w") as f:
    for i in sorted(keep):
        r = rows[i]
        link, how = link_phrasing(r, X[i])
        out = {"id": r["id"], "source": src(r), "where": r.get("where"), "domain": r.get("domain"),
               "situations": r.get("situations") or [], "use_when": r.get("use_when"), "line": r.get("line"),
               "avoid": r.get("avoid", False), "instead": r.get("instead"), "why": r.get("why"),
               "canon": link, "link": how, "duplicates": [rows[k]["id"] for k in keep[i]]}
        f.write(json.dumps(out, ensure_ascii=False) + "\n")
        for c in link:
            by_canon_f.setdefault(c, []).append(r["id"])
print("phrasings", len(rows), "->", len(keep), "kept")
pl = [json.loads(l)["link"] for l in open(root / "data/phrasings.jsonl")]
print("phrasing links:", {k: pl.count(k) for k in set(pl)})

for e in canon:
    e["cases"] = by_canon_c.get(e["id"], [])
    e["phrasings"] = by_canon_f.get(e["id"], [])
(root / "data/canon/canon.json").write_text(json.dumps(canon, ensure_ascii=False, indent=1))
nc = sum(1 for e in canon if e["cases"]); nf = sum(1 for e in canon if e["phrasings"])
print(f"canon entries with cases: {nc}/{len(canon)}, with phrasings: {nf}/{len(canon)}")
links = [json.loads(l)["link"] for l in open(root / "data/cases.jsonl")]
print("case links:", {k: links.count(k) for k in set(links)})
