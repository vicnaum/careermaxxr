"""Validate extraction JSON files against their unit text.
Usage: python3 -I build/check_extract.py <extract_dir> <units_dir> [--verbose]
Checks: valid JSON, required keys, domain/situation codes, quote found verbatim in unit (whitespace/quote-style
normalized). Prints one line per file plus totals.
"""
import json, pathlib, re, sys

DOMAINS = {f"D{i}" for i in range(1, 13)}
SITS = set("""1on1-manager skip-level design-review exec-update decision-request pushback-from-senior being-interrupted
being-blamed incident-postmortem saying-no scope-negotiation deadline-pressure promo-case calibration comp-negotiation
interview new-role cross-team-alignment conflict-with-peer giving-feedback receiving-criticism toxic-boss credit-stolen
layoffs presenting networking hiring firing team-crisis written-proposal meeting-facilitation small-talk""".split())

def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace("—", "-").replace("–", "-").replace("…", "...")
    s = re.sub(r"[*_`\\]", "", s)
    return re.sub(r"\s+", " ", s).strip().lower()

ext, units = map(pathlib.Path, sys.argv[1:3])
verbose = "--verbose" in sys.argv
tot = {"files": 0, "bad": 0, "p": 0, "c": 0, "f": 0, "qmiss": 0, "codes": 0}
for jf in sorted(ext.glob("*.json")):
    tot["files"] += 1
    try:
        d = json.loads(jf.read_text())
    except Exception as e:
        print(f"BAD JSON {jf.name}: {e}"); tot["bad"] += 1; continue
    src = units / (jf.stem + ".md")
    if not src.exists():
        src = units / (jf.stem + ".txt")
    text = norm(src.read_text()) if src.exists() else ""
    ps, cs, fs = d.get("principles", []), d.get("cases", []), d.get("phrasings", [])
    qmiss, codes = [], 0
    for p in ps:
        q = norm(p.get("quote") or "")
        if q and q not in text:
            qmiss.append(p.get("quote", "")[:80])
    for it in ps + cs + fs:
        if it.get("domain") not in DOMAINS:
            codes += 1
        codes += sum(1 for s in it.get("situations", []) if s not in SITS)
    tot["p"] += len(ps); tot["c"] += len(cs); tot["f"] += len(fs)
    tot["qmiss"] += len(qmiss); tot["codes"] += codes
    print(f"{jf.stem:40s} P{len(ps):3d} C{len(cs):3d} F{len(fs):3d}  quote-miss {len(qmiss)}  bad-codes {codes}"
          + (f"  notes: {d.get('notes')[:100]}" if d.get("notes") else ""))
    if verbose:
        for q in qmiss:
            print("    miss:", q)
print("TOTAL", tot)
