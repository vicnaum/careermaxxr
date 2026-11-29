"""Find transcripts whose caption chunks are repeated (rolling-caption dedupe failure).
Metric: share of 8-word shingles that occur 3+ times. Usage: python3 -I build/find_tripled.py <handle> [...]
"""
import collections, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
for h in sys.argv[1:]:
    bad = []
    files = [f for f in (root / "sources/youtube" / h).glob("*.txt") if re.fullmatch(r"[A-Za-z0-9_-]{11}", f.stem)]
    for f in files:
        w = re.sub(r"\[\d+:\d+(:\d+)?\]", " ", f.read_text()).split()
        if len(w) < 60:
            continue
        sh = collections.Counter(tuple(w[i:i + 8]) for i in range(len(w) - 7))
        rep = sum(c for c in sh.values() if c >= 3) / max(1, sum(sh.values()))
        if rep > 0.3:
            bad.append((f.stem, round(rep, 2)))
    print(f"{h}: {len(bad)}/{len(files)} repeated", " ".join(b[0] for b in bad[:8]))
