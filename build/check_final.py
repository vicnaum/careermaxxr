"""Check a finalize JSON against its input: every draft tid used exactly once, tiers valid, merges complete.
Usage: python3 -I build/check_final.py <final-in/D.md> <final.json>
"""
import json, re, sys

src, out = sys.argv[1:3]
tids = re.findall(r"^### (D\d+-\d+-\d+) ", open(src).read(), flags=re.M)
try:
    d = json.load(open(out))
except Exception as e:
    print("BAD JSON:", e); sys.exit(1)
seen, problems = {}, []
for s in d.get("sections", []):
    if not s.get("title"):
        problems.append("section without title")
    for it in s.get("items", []):
        if it.get("tier") not in ("core", "standard", "niche"):
            problems.append(f"bad tier in {it.get('tid') or it.get('merge')}")
        ids = it.get("merge") or ([it["tid"]] if it.get("tid") else [])
        if not ids:
            problems.append("item without tid/merge")
        if it.get("merge"):
            for k in ("title", "claim", "mechanism", "how", "staff_eng"):
                if not it.get(k):
                    problems.append(f"merge {ids[:2]} missing {k}")
        for t in ids:
            seen[t] = seen.get(t, 0) + 1
missing = [t for t in tids if t not in seen]
dup = [t for t, n in seen.items() if n > 1]
extra = [t for t in seen if t not in set(tids)]
if missing: problems.append(f"missing {len(missing)}: {missing[:15]}")
if dup: problems.append(f"duplicated {len(dup)}: {dup[:15]}")
if extra: problems.append(f"unknown {len(extra)}: {extra[:15]}")
if not d.get("intro"): problems.append("no intro")
if problems:
    print("\n".join(problems[:40])); sys.exit(1)
n_items = sum(len(s["items"]) for s in d["sections"])
tiers = {}
for s in d["sections"]:
    for it in s["items"]:
        tiers[it["tier"]] = tiers.get(it["tier"], 0) + 1
print(f"OK: {len(tids)} drafts -> {n_items} entries in {len(d['sections'])} sections; tiers {tiers}")
