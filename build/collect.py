"""Collect all extraction JSON (books, figures, youtube) into flat JSONL files with stable ids.
Writes data/atoms/{principles,cases,phrasings,figures}.jsonl. Each row gets:
  id (P-/C-/F-/G- + running number), unit, src_type, src_title, src_author, src_year, channel (youtube),
  plus the item's own fields. Caption repeats in quotes are collapsed.
Usage: python3 -I build/collect.py   (from project root)
"""
import json, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
out = root / "data/atoms"; out.mkdir(parents=True, exist_ok=True)
import sys
if (out / "principles.jsonl").exists() and "--force" not in sys.argv:
    sys.exit("data/atoms is FROZEN: canon members reference these positional ids. Re-running would repoint them. Use --force only if you rebuild clusters, drafts and canon too.")

def dedupe(tokens):
    res = []
    for t in tokens:
        res.append(t)
        for k in range(14, 2, -1):
            if len(res) >= 2 * k and res[-k:] == res[-2 * k:-k]:
                del res[-k:]
                break
    return res

files = sorted((root / "build/extract").glob("*/*.json"))
rows = {"principles": [], "cases": [], "phrasings": [], "figures": []}
prefix = {"principles": "P", "cases": "C", "phrasings": "F", "figures": "G"}
for f in files:
    d = json.loads(f.read_text())
    src = d.get("source", {}) or {}
    unit = d.get("unit") or f.stem
    m = re.match(r"yt-(.+)-[LS]\d+", unit)
    base = {"unit": unit, "src_type": src.get("type") or ("youtube" if m else "book"),
            "src_title": src.get("title", ""), "src_author": src.get("author", ""),
            "src_year": src.get("year"), "channel": m.group(1) if m else None}
    for kind in rows:
        for i, it in enumerate(d.get(kind, []) or []):
            if kind == "figures" and it.get("kind") != "informative":
                continue
            r = dict(base); r.update(it); r["local_index"] = i
            if r.get("quote") and base["src_type"] == "youtube":
                r["quote"] = " ".join(dedupe(r["quote"].split()))
            rows[kind].append(r)
for kind, items in rows.items():
    with open(out / f"{kind}.jsonl", "w") as fh:
        for n, r in enumerate(items, 1):
            r = {"id": f"{prefix[kind]}{n:05d}", **r}
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(kind, len(items))
