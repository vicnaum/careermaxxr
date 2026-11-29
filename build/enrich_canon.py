"""Add post-assembly fields to data/canon/canon.json: audience (build/canon/audience/D*.json) and, when present,
reconciliation results (build/canon/reconcile/dups.json: duplicate_of / see_also; tensions.json: tension ids).
Run after assemble_canon.py and link.py. Usage: python3 -I build/enrich_canon.py
"""
import json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
p = root / "data/canon/canon.json"
canon = json.loads(p.read_text())
aud = {}
for f in (root / "build/canon/audience").glob("D*.json"):
    aud.update(json.loads(f.read_text()))
dups = {}
df = root / "build/canon/reconcile/dups.json"
if df.exists():
    dups = json.loads(df.read_text())
tens = {}
tf = root / "build/canon/reconcile/tensions.json"
if tf.exists():
    for t in json.loads(tf.read_text()):
        for cid in t.get("entries", []):
            tens.setdefault(cid, []).append(t["id"])
missing = 0
for e in canon:
    e["audience"] = aud.get(e["id"])
    missing += e["audience"] is None
    d = dups.get(e["id"], {})
    e["duplicate_of"] = d.get("duplicate_of")
    e["see_also"] = d.get("see_also", [])
    e["tension_ids"] = tens.get(e["id"], [])
p.write_text(json.dumps(canon, ensure_ascii=False, indent=1))
print("audience missing:", missing, "| duplicates marked:", sum(1 for e in canon if e["duplicate_of"]),
      "| see_also:", sum(1 for e in canon if e["see_also"]), "| in tensions:", sum(1 for e in canon if e["tension_ids"]))
