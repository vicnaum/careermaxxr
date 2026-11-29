"""Build the navigation layer from data/canon/canon.json:
- data/CONTENTS.md: domains -> sections (entry counts, core titles), how to use the map
- data/contents/<D>.md: every entry of a domain, one line each (id, tier, audience, title, claim), by section
- data/contents/situations.md: per situation tag, core entries first, then standard; niche listed by id only
Usage: python3 -I build/contents.py
"""
import collections, json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
canon = [e for e in json.loads((root / "data/canon/canon.json").read_text())]
files = {p.name.split("-")[0]: p.name for p in (root / "data/canon").glob("D*.md")}
out = root / "data/contents"; out.mkdir(parents=True, exist_ok=True)
by_dom = collections.defaultdict(list)
for e in canon:
    by_dom[e["domain"]].append(e)
titles = {}
for d, fn in files.items():
    first = (root / "data/canon" / fn).read_text().splitlines()[0]
    titles[d] = first.split("—", 1)[-1].strip()

top = ["# careermaxxr — contents\n",
       "Map of the canon. Each domain file in `data/canon/` starts with an intro (the big ideas and the tensions), then "
       "sections of entries (`### D7.002 Title · tier`). One-line lists per domain are in `data/contents/D*.md`; entries by "
       "situation in `data/contents/situations.md`; cross-source tensions in `data/canon/RECONCILIATION.md`. "
       "Search: `uv run scripts/search.py \"query\"`. Show an entry with its sources: `python3 -I scripts/show.py D7.002`.\n",
       "Tiers: `core` (know cold) · `standard` · `niche`. Audience: `ic` · `both` · `manager` (only if you manage people).\n"]
for d in sorted(by_dom, key=lambda x: int(x[1:])):
    es = by_dom[d]
    secs = collections.OrderedDict()
    for e in es:
        secs.setdefault(e["section"], []).append(e)
    top.append(f"\n## {d} — {titles.get(d, '')}  ({len(es)} entries; `data/canon/{files[d]}`, list: `data/contents/{d}.md`)\n")
    lines = [f"# {d} — {titles.get(d, '')}: all entries\n", f"Full text: `data/canon/{files[d]}`\n"]
    for i, (s, xs) in enumerate(secs.items(), 1):
        core = [x for x in xs if x["tier"] == "core"]
        top.append(f"- **{i}. {s}** ({len(xs)}) — core: " + ("; ".join(f"{x['id']} {x['title']}" for x in core) or "–"))
        lines.append(f"\n## {i}. {s}\n")
        for x in xs:
            dup = f" ⟶ dup of {x['duplicate_of']}" if x.get("duplicate_of") else ""
            lines.append(f"- {x['id']} [{x['tier']}·{x.get('audience') or '?'}] {x['title']} — {x['claim']}{dup}")
    (out / f"{d}.md").write_text("\n".join(lines) + "\n")
(root / "data/CONTENTS.md").write_text("\n".join(top) + "\n")

sit = collections.defaultdict(list)
for e in canon:
    if e.get("duplicate_of"):
        continue
    for s in e.get("situations") or []:
        sit[s].append(e)
L = ["# Entries by situation\n", "One file per situation in `data/contents/situations/<tag>.md` (core first, grouped by the domains "
     "most relevant to that situation; niche by id only; (mgr) = manager-only).\n"]
order = {"core": 0, "standard": 1, "niche": 2}
sd = out / "situations"; sd.mkdir(exist_ok=True)
for s in sorted(sit, key=lambda k: -len(sit[k])):
    domc = collections.Counter(e["domain"] for e in sit[s])
    rank = {d: i for i, (d, _) in enumerate(domc.most_common())}
    xs = sorted(sit[s], key=lambda e: (order[e["tier"]], rank[e["domain"]], e["id"]))
    L.append(f"- `{s}` ({len(xs)}): top domains " + ", ".join(f"{d}×{n}" for d, n in domc.most_common(4)))
    F = [f"# Situation: {s} ({len(xs)} entries)\n", "Domains: " + ", ".join(f"{d}×{n}" for d, n in domc.most_common()) + "\n"]
    for x in xs:
        if x["tier"] == "niche":
            continue
        m = " (mgr)" if x.get("audience") == "manager" else ""
        F.append(f"- {x['id']} [{x['tier']}] {x['title']} — {x['claim']}{m}")
    niche = [x["id"] for x in xs if x["tier"] == "niche"]
    if niche:
        F.append(f"\nniche: {', '.join(niche)}")
    (sd / f"{s}.md").write_text("\n".join(F) + "\n")
(out / "situations.md").write_text("\n".join(L) + "\n")
print("CONTENTS.md + contents/D*.md + situations.md;", len(sit), "situations")
