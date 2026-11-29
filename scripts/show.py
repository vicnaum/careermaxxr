"""Inspect the knowledge base.
  python3 -I scripts/show.py D7.002            entry + linked cases/lines (headlines) + see-also/tensions + member principles
  python3 -I scripts/show.py D7.002 --full     same, with full case texts and all lines
  python3 -I scripts/show.py C01714            one case in full (also F01234 for a phrasing)
  python3 -I scripts/show.py T6                one reconciliation tension (from data/canon/RECONCILIATION.md)
  python3 -I scripts/show.py --list D7         one line per entry of a domain
Options: --max N (member principles shown, default 40), --members-only
"""
import json, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
args = sys.argv[1:]
if not args:
    print(__doc__); sys.exit(1)
canon = {e["id"]: e for e in json.loads((root / "data/canon/canon.json").read_text())}

def load(kind):
    return {r["id"]: r for r in (json.loads(l) for l in open(root / f"data/{kind}.jsonl"))}

def case_text(c, full=True):
    s = f"{c['id']} ({c['source']}, {c.get('where') or ''})"
    if not full:
        return f"{s}: {(c.get('situation') or '')[:140]} → {(c.get('lesson') or '')[:140]}"
    parts = [s, f"  Situation: {c.get('situation')}", f"  What happened: {c.get('what_happened')}",
             f"  Lesson: {c.get('lesson')}"]
    for k, lab in (("mistake", "Mistake"), ("better_move", "Better move"), ("workplace_analog", "At work")):
        if c.get(k):
            parts.append(f"  {lab}: {c[k]}")
    parts.append(f"  Canon: {', '.join(c.get('canon') or []) or '-'}")
    return "\n".join(parts)

def phr_text(p):
    av = " (AVOID" + (f"; instead: {p['instead']}" if p.get("instead") else "") + ")" if p.get("avoid") else ""
    return f"{p['id']} [{p.get('use_when')}] \"{p.get('line')}\"{av} — {p.get('why')} ({p['source']})"

a0 = args[0]
if a0 == "--list":
    for e in canon.values():
        if e["domain"] == args[1]:
            print(f"{e['id']} | {e['tier']} | {e.get('audience')} | {e['title']} | {e['claim']}")
    sys.exit()
if re.fullmatch(r"C\d{5}", a0):
    print(case_text(load("cases")[a0])); sys.exit()
if re.fullmatch(r"F\d{5}", a0):
    print(phr_text(load("phrasings")[a0])); sys.exit()
if re.fullmatch(r"T\d+", a0):
    t = (root / "data/canon/RECONCILIATION.md").read_text()
    m = re.search(rf"^## {a0}\..*?(?=^## T\d+\.|\Z)", t, flags=re.M | re.S)
    print(m.group(0).strip() if m else "not found"); sys.exit()

full = "--full" in args
mx = int(args[args.index("--max") + 1]) if "--max" in args else 40
e = canon[a0]
if "--members-only" not in args:
    print(f"# {e['id']} {e['title']} [{e['tier']} · {e.get('audience')}] — {e['domain']} / {e['section']}")
    if e.get("duplicate_of"):
        print(f"NOTE: duplicate of {e['duplicate_of']} — prefer that entry")
    for k in ("claim", "mechanism", "how", "limits", "staff_eng", "tensions"):
        if e.get(k):
            print(f"{k.upper()}: {e[k]}")
    print(f"SOURCES: {e['sources']}  EVIDENCE: {e['evidence']}")
    if e.get("see_also"):
        print("SEE ALSO: " + "; ".join(f"{x} {canon[x]['title']}" for x in e["see_also"] if x in canon))
    if e.get("tension_ids"):
        print(f"TENSIONS (RECONCILIATION.md): {', '.join(e['tension_ids'])}  → show.py T<n>")
    if e.get("cases"):
        cs = load("cases")
        print(f"\n## {len(e['cases'])} linked cases")
        for cid in e["cases"][: (50 if full else 8)]:
            print(case_text(cs[cid], full))
    if e.get("phrasings"):
        ps = load("phrasings")
        print(f"\n## {len(e['phrasings'])} linked lines")
        for pid in e["phrasings"][: (50 if full else 6)]:
            print("- " + phr_text(ps[pid]))
    print()
atoms = {}
for l in open(root / "data/atoms/principles.jsonl"):
    r = json.loads(l); atoms[r["id"]] = r
print(f"## {len(e['members'])} member principles")
for m in e["members"][:mx]:
    a = atoms[m]
    src = f"YouTube: {a['channel']}" if a.get("channel") else a.get("src_title", "")
    print(f"- {m} [{src} · {a.get('evidence')} · {a.get('where','')}] {a.get('claim')}\n    mech: {a.get('mechanism')}"
          + (f"\n    how: {a.get('how')}" if a.get("how") else "")
          + (f"\n    backfires: {a['backfires_when']}" if a.get("backfires_when") else "")
          + (f"\n    quote: \"{a['quote']}\"" if a.get("quote") else ""))
