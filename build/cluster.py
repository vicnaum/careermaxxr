# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scikit-learn"]
# ///
"""Cluster atoms globally by meaning (agglomerative, average linkage, cosine distance threshold).
Usage: uv run build/cluster.py <kind> <threshold> [--write] [--show N]
Prints cluster-size stats; --show N prints N sample multi-source clusters; --write saves
data/atoms/clusters-<kind>.json: [{"cid", "domain" (majority), "members": [ids], "sources": n_distinct_sources}]
"""
import collections, json, pathlib, sys
import numpy as np
from sklearn.cluster import AgglomerativeClustering

root = pathlib.Path(__file__).resolve().parent.parent
kind, thr = sys.argv[1], float(sys.argv[2])
rows = [json.loads(l) for l in open(root / f"data/atoms/{kind}.jsonl")]
X = np.load(root / f"data/atoms/{kind}.npy")
labels = AgglomerativeClustering(n_clusters=None, metric="cosine", linkage="average",
                                 distance_threshold=thr).fit_predict(X)
groups = collections.defaultdict(list)
for i, l in enumerate(labels):
    groups[l].append(i)
src = lambda r: r.get("channel") or r.get("src_title")
sizes = collections.Counter(min(len(g), 20) for g in groups.values())
multi = [g for g in groups.values() if len({src(rows[i]) for i in g}) >= 3]
print(f"thr {thr}: {len(groups)} clusters from {len(rows)}; singletons {sizes[1]}; "
      f"size>=5: {sum(1 for g in groups.values() if len(g) >= 5)}; 3+ sources: {len(multi)}; "
      f"largest {max(len(g) for g in groups.values())}")
if "--show" in sys.argv:
    n = int(sys.argv[sys.argv.index("--show") + 1])
    key = "claim" if kind == "principles" else ("situation" if kind == "cases" else "line")
    for g in sorted(multi, key=len, reverse=True)[:n]:
        print(f"\n--- {len(g)} items, {len({src(rows[i]) for i in g})} sources")
        for i in g[:6]:
            print(f"  [{src(rows[i])[:22]}] {rows[i].get(key, '')[:120]}")
if "--write" in sys.argv:
    out = []
    for n, g in enumerate(sorted(groups.values(), key=len, reverse=True), 1):
        dom = collections.Counter(rows[i].get("domain") for i in g).most_common(1)[0][0]
        out.append({"cid": f"{kind[0].upper()}C{n:05d}", "domain": dom, "members": [rows[i]["id"] for i in g],
                    "sources": len({src(rows[i]) for i in g})})
    (root / f"data/atoms/clusters-{kind}.json").write_text(json.dumps(out))
    print("written", len(out))
