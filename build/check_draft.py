"""Check a canon draft JSON against its batch: valid JSON, every input id covered exactly once, fields present.
Usage: python3 -I build/check_draft.py <batch.md> <draft.json>
"""
import json, re, sys

batch, draft = sys.argv[1:3]
ids = re.findall(r"^- (P\d{5}) ", open(batch).read(), flags=re.M)
try:
    d = json.load(open(draft))
except Exception as e:
    print("BAD JSON:", e); sys.exit(1)
seen = {}
problems = []
for e in d.get("entries", []):
    for k in ("tid", "title", "claim", "mechanism", "how", "staff_eng", "domain", "members", "sources"):
        if not e.get(k):
            problems.append(f"{e.get('tid')}: missing {k}")
    for m in e.get("members", []):
        seen[m] = seen.get(m, 0) + 1
for x in d.get("dropped", []):
    seen[x["id"]] = seen.get(x["id"], 0) + 1
missing = [i for i in ids if i not in seen]
dup = [i for i, n in seen.items() if n > 1]
extra = [i for i in seen if i not in set(ids)]
if missing: problems.append(f"missing {len(missing)}: {missing[:20]}")
if dup: problems.append(f"duplicated {len(dup)}: {dup[:20]}")
if extra: problems.append(f"unknown ids {len(extra)}: {extra[:20]}")
if problems:
    print("\n".join(problems)); sys.exit(1)
print(f"OK: {len(ids)} ids -> {len(d['entries'])} entries, {len(d.get('dropped', []))} dropped")
