# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Collect reconciliation material: cross-domain near-duplicate canon pairs (by meaning), the finalize agents'
cross_domain notes, and per-entry tensions that point into other domains.
Writes build/canon/reconcile/{pairs.md,notes.md} and prints counts.
Usage: uv run build/reconcile_input.py [--thr 0.88]
"""
import json, pathlib, re, sys
import numpy as np

root = pathlib.Path(__file__).resolve().parent.parent
thr = float(sys.argv[sys.argv.index("--thr") + 1]) if "--thr" in sys.argv else 0.88
canon = json.loads((root / "data/canon/canon.json").read_text())
X = np.load(root / "data/index/canon.npy")
S = X @ X.T
out = root / "build/canon/reconcile"; out.mkdir(parents=True, exist_ok=True)
ii, jj = np.where(np.triu(S, 1) >= thr)
pairs = [(S[i, j], canon[i], canon[j]) for i, j in zip(ii, jj) if canon[i]["domain"] != canon[j]["domain"]]
pairs.sort(key=lambda p: -p[0])
L = [f"# Cross-domain near-duplicate pairs (cos >= {thr}): {len(pairs)}\n"]
for s, a, b in pairs:
    L.append(f"- {s:.3f} | {a['id']} [{a['tier']}] {a['title']} — {a['claim']}\n         | {b['id']} [{b['tier']}] {b['title']} — {b['claim']}")
(out / "pairs.md").write_text("\n".join(L) + "\n")

# finalize cross_domain notes use draft tids; map draft tid -> canon id
t2c = {t: e["id"] for e in canon for t in e["draft_tids"]}
N = ["# Cross-domain notes from the finalize agents (draft tids mapped to canon ids)\n"]
cnt = 0
for f in sorted((root / "build/canon/final").glob("D*.json"), key=lambda p: int(p.stem[1:])):
    d = json.loads(f.read_text())
    for x in d.get("cross_domain", []) or []:
        ids = [t2c.get(t, t) for t in x.get("tids", [])]
        N.append(f"- ({d['domain']}) {', '.join(ids)}: {x.get('note', '')}"); cnt += 1
N.append("\n# Entry tensions that reference other domains\n")
tc = 0
for e in canon:
    t = e.get("tensions") or ""
    refs = set(re.findall(r"see (D\d+)\.", t))
    if refs - {e["domain"]}:
        N.append(f"- {e['id']} {e['title']}: {t}"); tc += 1
(out / "notes.md").write_text("\n".join(N) + "\n")
print(f"pairs {len(pairs)}, cross_domain notes {cnt}, cross-domain tensions {tc}")
