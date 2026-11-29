"""Detect and repair transcripts where each caption chunk is repeated 2-3 times back to back
("a b c d a b c d a b c d"). Repair = drop immediate repeats of any 3..14-word run.
Usage: python3 -I build/fix_tripled.py <handle> [...] [--apply]
Without --apply only reports. With --apply writes <id>.txt.orig (once) and rewrites <id>.txt.
"""
import pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
apply = "--apply" in sys.argv
MARK = re.compile(r"^\[\d+:\d+(?::\d+)?\]$")

def dedupe(tokens):
    out = []
    for t in tokens:
        out.append(t)
        for k in range(14, 2, -1):
            if len(out) >= 2 * k and out[-k:] == out[-2 * k:-k]:
                del out[-k:]
                break
    return out

def score(tokens):
    w = [t for t in tokens if not MARK.match(t)]
    return 1 - len(dedupe(w)) / max(1, len(w))

for h in [a for a in sys.argv[1:] if not a.startswith("--")]:
    flagged = []
    for f in sorted((root / "sources/youtube" / h).glob("*.txt")):
        if not re.fullmatch(r"[A-Za-z0-9_-]{11}", f.stem):
            continue
        toks = f.read_text().split()
        s = score(toks)
        if s > 0.25:
            flagged.append((f, s))
    print(f"{h}: {len(flagged)} repeated transcripts")
    if "--show" in sys.argv and flagged:
        f, s = flagged[0]
        t = f.read_text()
        print(f"  sample {f.stem} score {s:.2f}\n  BEFORE: {t[:300]}\n  AFTER:  {' '.join(dedupe(t.split()))[:300]}")
    if apply:
        for f, s in flagged:
            orig = f.with_suffix(".txt.orig")
            text = f.read_text()
            if not orig.exists():
                orig.write_text(text)
            lines = []
            for ln in orig.read_text().splitlines():
                lines.append(" ".join(dedupe(ln.split())))
            f.write_text("\n".join(lines) + "\n")
            print(f"  fixed {f.stem} ({s:.0%} removed est.)")
