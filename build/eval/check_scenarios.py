"""Validate build/eval/scenarios.json: parses, ids exist, flags manager-only, duplicates, overlaps."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
canon = {e["id"]: e for e in json.loads((ROOT / "data/canon/canon.json").read_text())}
tags = {p.stem for p in (ROOT / "data/contents/situations").glob("*.md")}
S = json.loads((ROOT / "build/eval/scenarios.json").read_text())
bad = 0
for s in S:
    ids = s["expected"] + s["acceptable"]
    for i in ids:
        e = canon.get(i)
        if not e:
            print(s["id"], "MISSING", i); bad += 1; continue
        if e.get("audience") == "manager": print(s["id"], "manager-only", i)
        if e.get("duplicate_of"): print(s["id"], "duplicate", i, "->", e["duplicate_of"])
    if len(set(ids)) != len(ids): print(s["id"], "overlap/dup ids"); bad += 1
    if not 3 <= len(s["expected"]) <= 6 or len(s["acceptable"]) > 8: print(s["id"], "count"); bad += 1
    if s["situation"] is not None and s["situation"] not in tags: print(s["id"], "bad tag"); bad += 1
print(f"{len(S)} scenarios, {bad} errors")
sys.exit(1 if bad else 0)
