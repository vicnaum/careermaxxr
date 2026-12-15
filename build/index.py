# /// script
# requires-python = ">=3.11"
# dependencies = ["sentence-transformers>=3", "numpy", "rank-bm25"]
# ///
"""Build the search index: canon entries, cases and phrasings.
Writes data/index/{canon,cases,phrasings}.npy and data/index/meta.json (row metadata per collection). Vectors come from the store
(build/vectors.py): only texts that are new since the GitHub release or the last build are embedded.
Usage: uv run build/index.py           build
       uv run build/index.py --pack    write .scratch/index-core.tar.gz for the GitHub release (these public vectors only, no books)
"""
import json, pathlib, re, shutil, sys, tarfile
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vectors import MODEL, embed, read, write, STORE
from texts import TEXT, key, public_texts

root = pathlib.Path(__file__).resolve().parent.parent
out = root / "data/index"; out.mkdir(parents=True, exist_ok=True)
canon = json.loads((root / "data/canon/canon.json").read_text())
files = {p.name.split("-")[0]: p for p in (root / "data/canon").glob("D*.md")}

# line numbers of each entry heading in its domain file, for Read hints
lines = {}
for dom, p in files.items():
    ids = [(i + 1, m.group(1)) for i, l in enumerate(p.read_text().splitlines())
           if (m := re.match(r"^### (D\d+\.\d+) ", l))]
    for k, (ln, cid) in enumerate(ids):
        end = ids[k + 1][0] - 1 if k + 1 < len(ids) else ln + 25
        lines[cid] = (str(p.relative_to(root)), ln, end)

embedded = public_texts()
texts = embedded["canon"]
rows_of = {k: [json.loads(l) for l in open(root / f"data/{k}.jsonl")] for k in TEXT}

if sys.argv[1:] == ["--pack"]:
    have, keys = read(STORE), list(dict.fromkeys(key(t) for ts in embedded.values() for t in ts))
    if any(k not in have for k in keys):
        sys.exit("some public texts have no vector yet: run uv run build/index.py first")
    tmp = root / ".scratch/index-core"
    write(tmp, have, keys)
    with tarfile.open(root / ".scratch/index-core.tar.gz", "w:gz") as t:
        for name in ("vectors.npy", "keys.json", "meta.json"):
            t.add(tmp / name, name)
    shutil.rmtree(tmp)
    rel = next(l.split("=")[1].split()[0] for l in (root / "scripts/fetch_index.sh").read_text().splitlines() if l.startswith("REL="))
    print(f".scratch/index-core.tar.gz: {len(keys)} vectors. Publish (a new tag: also set REL= in scripts/fetch_index.sh):\n"
          f"  gh release create {rel} .scratch/index-core.tar.gz --title 'Core search index ({MODEL})' --notes-file build/RELEASE-INDEX.md\n"
          f"  or replace the file of the current one: gh release upload {rel} .scratch/index-core.tar.gz --clobber")
    sys.exit()

V = embed([t for ts in embedded.values() for t in ts])
at = 0
for k, ts in embedded.items():
    np.save(out / f"{k}.npy", V[at:at + len(ts)]); at += len(ts)
meta = {"canon": [{"id": e["id"], "tier": e["tier"], "title": e["title"], "claim": e["claim"],
                   "audience": e.get("audience"), "dup": e.get("duplicate_of"), "see_also": e.get("see_also") or [],
                   "n_cases": len(e.get("cases") or []), "n_phr": len(e.get("phrasings") or []),
                   "situations": e.get("situations") or [], "section": e["section"],
                   "file": lines.get(e["id"], ("", 0, 0))[0], "l0": lines.get(e["id"], ("", 0, 0))[1],
                   "l1": lines.get(e["id"], ("", 0, 0))[2], "text": texts[i] + " " + (e.get("how") or "")}
                  for i, e in enumerate(canon)]}
# cases / phrasings: the deduped, canon-linked files from build/link.py
for kind in TEXT:
    rows = rows_of[kind]
    m = []
    for r in rows:
        base = {"id": r["id"], "src": r["source"], "where": r.get("where") or "", "situations": r.get("situations") or [],
                "canon": r.get("canon") or []}
        if kind == "cases":
            base["text"] = (f"{r.get('situation') or ''} {r.get('what_happened') or ''} Lesson: {r.get('lesson') or ''}"
                            + (f" Mistake: {r['mistake']}" if r.get("mistake") else "")
                            + (f" Better: {r['better_move']}" if r.get("better_move") else "")
                            + (f" At work: {r['workplace_analog']}" if r.get("workplace_analog") else ""))
        else:
            base["text"] = (f"When: {r.get('use_when') or ''} — \"{r.get('line') or ''}\""
                            + (" (AVOID" + (f"; instead: {r['instead']}" if r.get("instead") else "") + ")" if r.get("avoid") else "")
                            + f" Why: {r.get('why') or ''}")
        m.append(base)
    meta[kind] = m
(out / "meta.json").write_text(json.dumps(meta, ensure_ascii=False))
print({k: len(v) for k, v in meta.items()})
