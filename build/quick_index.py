"""One page to read whole, so that the agent can choose by eye before and next to the search (the same idea as writr's INDEX.md).
No model, no tokens. Writes data/INDEX.md: the tensions, every section of every domain with its core entries, and per section
one case (a story told in a source) behind those core entries.
Usage: python3 -I build/quick_index.py
"""
import collections, json, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
canon = [e for e in json.loads((root / "data/canon/canon.json").read_text()) if not e.get("duplicate_of")]
cases = {(r := json.loads(l))["id"]: r for l in open(root / "data/cases.jsonl")}
titles = {p.name.split("-")[0]: p.read_text().splitlines()[0].split("—", 1)[-1].strip() for p in (root / "data/canon").glob("D*.md")}
tensions = re.findall(r"(?m)^## (T\d+)\. (.+)$", (root / "data/canon/RECONCILIATION.md").read_text())


def first(text, n=16):
    s = re.split(r"(?<=[.!?])\s", (text or "").strip())[0]
    return s if len(s.split()) <= n else " ".join(s.split()[:n]) + " ..."


def case_rank(c):
    """Prefer stories with a workplace analogue, tied to several entries, told briefly."""
    return (not c.get("workplace_analog"), -len(c.get("canon") or []), len(c.get("lesson") or ""))


out = ["# careermaxxr - index: read it whole, then choose", "",
       "Everything important on one page. Mark what could fit the situation, then open it: `python3 -I scripts/show.py D7.002 C00002 T6`",
       "(entries, cases, tensions). Every entry of a domain in one line: `data/contents/D7.md`. Search finds what this page doesn't show.",
       "Tiers: the entries listed are `core`, filled up with the best supported `standard` ones where a section has few.", "",
       "## When good advice collides", "", "`data/canon/RECONCILIATION.md`: " + "; ".join(f"{t} {x}" for t, x in tensions), ""]
used = set()
by_dom = collections.defaultdict(list)
for e in canon:
    by_dom[e["domain"]].append(e)
for d in sorted(by_dom, key=lambda x: int(x[1:])):
    es = by_dom[d]
    out += [f"## {d} {titles.get(d, '')} ({len(es)} entries)", ""]
    picks = []
    for s in dict.fromkeys(e["section"] for e in es):
        xs = [e for e in es if e["section"] == s]
        core = [e for e in xs if e["tier"] == "core"]
        if len(core) < 3:  # never leave a section nearly empty: add the best supported standard entries
            core += sorted((e for e in xs if e["tier"] == "standard"), key=lambda e: -sum((e.get("sources") or {}).values()))[:3 - len(core)]
        out.append(f"- *{s}* ({len(xs)}): " + "; ".join(f"{e['id']} {e['title']}" for e in core))
        ids = {e["id"] for e in core}
        cand = sorted((c for c in cases.values() if ids & set(c.get("canon") or []) and c["id"] not in used), key=case_rank)
        if cand:
            used.add(cand[0]["id"])
            picks.append(cand[0])
    out += ["- Cases: " + "; ".join(f"{c['id']} {first(c['lesson'])} ({c['source'].replace('YouTube: ', '')})" for c in picks), ""]
(root / "data/INDEX.md").write_text("\n".join(out) + "\n")
n = len((root / "data/INDEX.md").read_text())
print(f"data/INDEX.md: {n} characters, about {n // 4} tokens, {len(used)} cases")
