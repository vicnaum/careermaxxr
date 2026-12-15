"""The texts that get a vector, and their keys. Plain Python (no numpy), so scripts/fetch_index.sh can check the store cheaply."""
import hashlib, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEXT = {  # the same texts as build/embed.py uses for the atoms
    "cases": lambda r: f"{r.get('situation','')} {r.get('lesson','')}",
    "phrasings": lambda r: f"{r.get('use_when','')}: {r.get('line','')}",
}


def key(text):
    return hashlib.sha1(text.encode()).hexdigest()[:16]


def public_texts():
    """{collection: [embedded text per row]} for canon, cases and phrasings, in the row order of the search index."""
    canon = json.loads((ROOT / "data/canon/canon.json").read_text())
    out = {"canon": [f"{e['title']}. {e['claim']} {e['mechanism']} {e['staff_eng']}" for e in canon]}
    for k, f in TEXT.items():
        atoms = {(r := json.loads(l))["id"]: r for l in open(ROOT / f"data/atoms/{k}.jsonl")}
        out[k] = [f(atoms[json.loads(l)["id"]]) for l in open(ROOT / f"data/{k}.jsonl")]
    return out
