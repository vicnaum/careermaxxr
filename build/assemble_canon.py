"""Assemble final canon from build/canon/final/<D>.json + drafts + atoms.
Writes data/canon/<D>-<slug>.md (human/agent-readable), data/canon/canon.json (all entries),
data/canon/atom2canon.json (principle atom id -> canon id).
Usage: python3 -I build/assemble_canon.py
"""
import collections, json, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
drafts = json.loads((root / "build/canon/drafts-all.json").read_text())
atoms = {}
for line in open(root / "data/atoms/principles.jsonl"):
    r = json.loads(line); atoms[r["id"]] = r
outdir = root / "data/canon"; outdir.mkdir(parents=True, exist_ok=True)
_pf = root / "build/canon/patches.json"
PATCHES = {k: v for k, v in json.loads(_pf.read_text()).items() if not k.startswith("_")} if _pf.exists() else {}

def src_label(a):
    if a.get("channel"):
        return f"YouTube: {a['channel']}"
    return a.get("src_title", "")

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:40]

# pass 1: atom -> canon id (needed to rewrite raw P-ids inside text into cross-links)
pre = {}
for f in sorted((root / "build/canon/final").glob("D*.json"), key=lambda p: int(p.stem[1:])):
    d = json.loads(f.read_text()); n = 0
    for s_ in d["sections"]:
        for it in s_["items"]:
            n += 1
            for t in it.get("merge") or [it["tid"]]:
                for m in drafts[t].get("members", []):
                    pre[m] = f"{d['domain']}.{n:03d}"

t2pre = {}
for f in sorted((root / "build/canon/final").glob("D*.json"), key=lambda p: int(p.stem[1:])):
    d = json.loads(f.read_text()); n = 0
    for s_ in d["sections"]:
        for it in s_["items"]:
            n += 1
            for t in it.get("merge") or [it["tid"]]:
                t2pre[t] = f"{d['domain']}.{n:03d}"

def relink(text, self_id):
    if not text:
        return text
    # draft tids like D4-01-069 -> canon ids
    text = re.sub(r"\(?see (D\d+-\d+-\d+)\)?", lambda m: f"see {t2pre.get(m.group(1), m.group(1))}", text)
    text = re.sub(r"\bD\d+-\d+-\d+\b", lambda m: t2pre.get(m.group(0), m.group(0)), text)
    def rep(m):
        pid = m.group(0); cid = pre.get(pid)
        a = atoms.get(pid, {})
        name = src_label(a) if a else pid
        if cid and cid != self_id:
            return f"{name}, see {cid}"
        return name
    text = re.sub(r"P\d{5}", rep, text)
    # collapse repeats produced by adjacent ids: "X, see D1.2/X, see D1.2", "X/X", "X, see D4.050 ... see D4.050"
    text = re.sub(r"((?:YouTube: )?[^,;/()]{2,80}?, see D\d+\.\d+)(?:\s*/\s*\1)+", r"\1", text)
    text = re.sub(r"((?:YouTube: )?[\w' .-]{2,60})(?:/\1)+", r"\1", text)
    text = re.sub(r"\s*\((?:YT|YouTube:?) [^)]*\)", "", text)
    text = re.sub(r"(see (D\d+\.\d+))(.*?)\s*see \2\b\.?", r"\1\3", text)
    return text

canon, atom2canon = [], {}
for f in sorted((root / "build/canon/final").glob("D*.json"), key=lambda p: int(p.stem[1:])):
    d = json.loads(f.read_text())
    dom = d["domain"]
    md = [f"# {dom} — {d['title']}\n", d["intro"].strip(), ""]
    n = 0
    for si, s in enumerate(d["sections"], 1):
        md.append(f"## {si}. {s['title']}\n")
        if s.get("summary"):
            md.append(f"_{s['summary']}_\n")
        for it in s["items"]:
            n += 1
            cid = f"{dom}.{n:03d}"
            tids = it.get("merge") or [it["tid"]]
            base = drafts[tids[0]]
            e = {k: (it.get(k) if it.get("merge") else base.get(k))
                 for k in ("claim", "mechanism", "how", "limits", "staff_eng", "situations", "terms", "tensions")}
            title = it.get("title") or base["title"]
            cid_self = cid
            members, quotes = [], []
            for t in tids:
                members += drafts[t].get("members", [])
                quotes += drafts[t].get("quote_ids", [])
            if it.get("merge"):
                tens = [drafts[t].get("tensions") for t in tids if drafts[t].get("tensions")]
                e["tensions"] = it.get("tensions") or ("; ".join(tens) if tens else None)
                if not e.get("limits"):
                    lim = [drafts[t].get("limits") for t in tids if drafts[t].get("limits")]
                    e["limits"] = " ".join(lim) if lim else None
                for k in ("situations", "terms"):
                    u = list(e.get(k) or [])
                    for t in tids:
                        u += [x for x in (drafts[t].get(k) or []) if x not in u]
                    e[k] = u
            for k in ("claim", "mechanism", "how", "limits", "staff_eng", "tensions"):
                e[k] = relink(e.get(k), cid_self)
            e.update({k: v for k, v in PATCHES.get(cid_self, {}).items()})
            srcs = collections.Counter(src_label(atoms[m]) for m in members if m in atoms)
            ev = collections.Counter(atoms[m].get("evidence") for m in members if m in atoms)
            entry = {"id": cid, "domain": dom, "section": s["title"], "tier": it["tier"], "title": title, **e,
                     "members": members, "sources": dict(srcs.most_common()), "evidence": dict(ev),
                     "quote_ids": quotes[:2], "draft_tids": tids}
            canon.append(entry)
            for m in members:
                atom2canon[m] = cid
            q = next((atoms[x] for x in quotes if x in atoms and atoms[x].get("quote")), None)
            md.append(f"### {cid} {title} · `{it['tier']}`\n")
            md.append(f"**Rule.** {e['claim']}  ")
            md.append(f"**Why it works.** {e['mechanism']}  ")
            md.append(f"**How.** {e['how']}  ")
            if e.get("limits"):
                md.append(f"**Limits.** {e['limits']}  ")
            md.append(f"**For a Staff Engineer.** {e['staff_eng']}  ")
            if e.get("tensions"):
                md.append(f"**Tensions.** {e['tensions']}  ")
            md.append(f"**Sources.** " + "; ".join(f"{k} ×{v}" for k, v in srcs.most_common()) +
                      f" · evidence: " + ", ".join(f"{k} {v}" for k, v in ev.most_common()) +
                      (f" · situations: {', '.join(e.get('situations') or [])}" if e.get("situations") else ""))
            if q:
                md.append(f"\n> \"{q['quote']}\" — {src_label(q)}{(', ' + q['where']) if q.get('where') else ''}")
            md.append("")
    (outdir / f"{dom}-{slug(d['title'])}.md").write_text("\n".join(md))
    print(dom, n, "entries")
(outdir / "canon.json").write_text(json.dumps(canon, ensure_ascii=False, indent=1))
(outdir / "atom2canon.json").write_text(json.dumps(atom2canon))
tiers = collections.Counter(e["tier"] for e in canon)
print("total", len(canon), dict(tiers), "atoms linked", len(atom2canon))
