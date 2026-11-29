"""Build canon-draft batches: per domain, whole clusters packed into batches of <= MAX principles.
Reads data/atoms/principles.jsonl + clusters-principles.json. Writes build/canon/batches/<domain>-NN.md
(compact listing per cluster) and build/canon/batches.json ([{batch, domain, principles, clusters}]).
Usage: python3 -I build/make_batches.py [--max 320]
"""
import json, pathlib, sys

root = pathlib.Path(__file__).resolve().parent.parent
MAX = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 320
P = {}
for line in open(root / "data/atoms/principles.jsonl"):
    r = json.loads(line); P[r["id"]] = r
clusters = json.loads((root / "data/atoms/clusters-principles.json").read_text())
out = root / "build/canon/batches"; out.mkdir(parents=True, exist_ok=True)

def src(r):
    if r.get("channel"):
        return f"YT {r['channel']}"
    return r.get("src_title", "")[:40]

def cut(s, n):
    s = (s or "").replace("\n", " ").strip()
    return s if len(s) <= n else s[: n - 1] + "…"

def render(c):
    lines = [f"## {c['cid']} — {len(c['members'])} items, {c['sources']} sources"]
    for pid in c["members"]:
        r = P[pid]
        bf = f" | ⚠ {cut(r.get('backfires_when'), 110)}" if r.get("backfires_when") else ""
        lines.append(f"- {pid} [{src(r)} · {r.get('evidence','')}] {cut(r.get('claim'), 200)} — {cut(r.get('mechanism'), 160)}{bf}")
    return "\n".join(lines)

by_dom = {}
for c in clusters:
    by_dom.setdefault(c["domain"], []).append(c)
index = []
for dom in sorted(by_dom, key=lambda d: int(d[1:])):
    cs = by_dom[dom]   # already sorted big->small; keep big clusters first
    batches, cur, n = [], [], 0
    for c in cs:
        k = len(c["members"])
        if cur and n + k > MAX:
            batches.append(cur); cur, n = [], 0
        cur.append(c); n += k
    if cur:
        batches.append(cur)
    for i, b in enumerate(batches, 1):
        bid = f"{dom}-{i:02d}"
        body = f"# Batch {bid} (domain {dom}) — {sum(len(c['members']) for c in b)} principles in {len(b)} clusters\n\n"
        body += "\n\n".join(render(c) for c in b) + "\n"
        (out / f"{bid}.md").write_text(body)
        index.append({"batch": bid, "domain": dom, "principles": sum(len(c["members"]) for c in b), "clusters": len(b)})
(root / "build/canon/batches.json").write_text(json.dumps(index, indent=1))
for dom in sorted(by_dom, key=lambda d: int(d[1:])):
    bs = [x for x in index if x["domain"] == dom]
    print(dom, len(bs), "batches,", sum(x["principles"] for x in bs), "principles")
print("total batches", len(index))
