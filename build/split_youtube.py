"""Pack one channel's transcripts into extraction units of <= MAX words, long videos and shorts separately, by date.
Reads sources/youtube/<handle>/<id>.txt, raw/<id>.info.json, list-shorts.tsv.
Writes build/units/youtube/yt-<handle>-L01.md / -S01.md and appends rows to build/units/youtube.tsv.
Each video inside a unit starts with: === VIDEO <id> | <title> | <YYYY-MM-DD> | long|short | <m>min ===
Usage: python3 -I build/split_youtube.py <handle> [handle...] [--max 22000]
"""
import json, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
args = [a for a in sys.argv[1:] if not a.startswith("--")]
MAX = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 22000
if "--max" in sys.argv:
    args.remove(str(MAX))
def opt(name):
    if name in sys.argv:
        v = sys.argv[sys.argv.index(name) + 1]
        if v in args:
            args.remove(v)
        return re.compile(v, re.I)
EXCL, KEEP = opt("--exclude-title"), opt("--keep-title")
out = root / "build/units/youtube"
out.mkdir(parents=True, exist_ok=True)
tsv = root / "build/units/youtube.tsv"
rows = tsv.read_text().splitlines()[1:] if tsv.exists() else []
rows = [r for r in rows if r.split("\t")[1] not in args]
tsv.write_text("unit\tchannel\tkind\tvideos\twords\n" + "".join(r + "\n" for r in rows))

for h in args:
    d = root / "sources/youtube" / h
    shorts = set()
    sl = d / "list-shorts.tsv"
    if sl.exists():
        shorts = {ln.split("\t")[0] for ln in sl.read_text().splitlines() if ln.strip()}
    vids = []
    for t in d.glob("*.txt"):
        vid = t.stem
        if not re.fullmatch(r"[A-Za-z0-9_-]{11}", vid):
            continue
        text = t.read_text().strip()
        if not text:
            continue
        info = d / "raw" / f"{vid}.info.json"
        meta = json.loads(info.read_text()) if info.exists() else {}
        date = meta.get("upload_date") or "00000000"
        kind = "short" if vid in shorts or (meta.get("duration") or 999) <= 60 else "long"
        title = meta.get("title", "")
        if EXCL and EXCL.search(title) and not (KEEP and KEEP.search(title)):
            continue
        vids.append((kind, date, vid, meta.get("title", ""), meta.get("duration") or 0, text))
    for kind, tag in (("long", "L"), ("short", "S")):
        group = sorted([v for v in vids if v[0] == kind], key=lambda v: v[1])
        units, cur, words = [], [], 0
        for v in group:
            w = len(v[5].split())
            if cur and words + w > MAX:
                units.append(cur); cur, words = [], 0
            cur.append(v); words += w
        if cur:
            units.append(cur)
        for i, u in enumerate(units, 1):
            uid = f"yt-{h}-{tag}{i:02d}"
            parts = [f"<!-- unit {uid} | YouTube @{h} | {kind} videos | part {i} of {len(units)} -->"]
            for k, date, vid, title, dur, text in u:
                ds = f"{date[:4]}-{date[4:6]}-{date[6:]}"
                parts.append(f"\n=== VIDEO {vid} | {title} | {ds} | {k} | {round(dur / 60)}min ===\n{text}")
            body = "\n".join(parts) + "\n"
            (out / f"{uid}.md").write_text(body)
            with open(tsv, "a") as f:
                f.write(f"{uid}\t{h}\t{kind}\t{len(u)}\t{len(body.split())}\n")
        print(f"{h} {kind}: {len(group)} videos -> {len(units)} units")
