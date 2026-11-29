"""Gather all draft entries per (final) domain into one input file for the finalize stage.
Reads build/canon/drafts/*.json. Writes build/canon/final-in/<D>.md and build/canon/drafts-all.json (tid -> entry).
Usage: python3 -I build/gather_domain.py
"""
import collections, json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
entries = {}
dropped = collections.Counter()
for f in sorted((root / "build/canon/drafts").glob("*.json")):
    d = json.loads(f.read_text())
    for e in d.get("entries", []):
        entries[e["tid"]] = e
    for x in d.get("dropped", []):
        dropped[x.get("reason")] += 1
(root / "build/canon/drafts-all.json").write_text(json.dumps(entries, ensure_ascii=False))
by = collections.defaultdict(list)
for e in entries.values():
    by[e.get("domain") or e["tid"].split("-")[0]].append(e)
out = root / "build/canon/final-in"; out.mkdir(parents=True, exist_ok=True)

def srcs(e):
    agg = collections.Counter()
    for s in e.get("sources", []):
        agg[s.get("source", "?")] += s.get("n", 1)
    return ", ".join(f"{k} ×{v}" for k, v in agg.most_common())

for dom in sorted(by, key=lambda d: int(d[1:])):
    es = by[dom]
    parts = [f"# Domain {dom}: {len(es)} draft entries\n"]
    for e in es:
        parts.append(
            f"### {e['tid']} — {e['title']}\n"
            f"- claim: {e.get('claim','')}\n- mechanism: {e.get('mechanism','')}\n- how: {e.get('how','')}\n"
            f"- limits: {e.get('limits') or '-'}\n- staff_eng: {e.get('staff_eng','')}\n"
            f"- situations: {', '.join(e.get('situations') or [])} | terms: {', '.join(e.get('terms') or [])}\n"
            f"- support: {len(e.get('members', []))} principles — {srcs(e)}\n"
            + (f"- tensions: {e['tensions']}\n" if e.get("tensions") else ""))
    (out / f"{dom}.md").write_text("\n".join(parts))
    print(dom, len(es), "entries,", sum(len(p.split()) for p in parts), "words")
print("dropped by reason:", dict(dropped))
