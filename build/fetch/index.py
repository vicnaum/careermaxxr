import pathlib
#!/usr/bin/env python3 -I
"""usage: index.py  -- builds sources/youtube/videos.json from per-channel ids/src.json/info.json/.txt"""
import os, json, re
ROOT = str(pathlib.Path(__file__).resolve().parents[2] / "sources/youtube")
CH = ["NewelOfKnowledge", "GPlusAnimation", "JeffSu", "ALifeEngineered", "alexanderlyon", "theseriouscto", "JeffersonFisher", "askvinh"]
out = {}
summary = {}
for h in CH:
    D = f"{ROOT}/{h}"
    if not os.path.exists(f"{D}/src.json"):
        continue
    src = json.load(open(f"{D}/src.json"))
    shorts = set()
    titles = {}
    for kind, fn in (("long", "list-videos.tsv"), ("short", "list-shorts.tsv")):
        if os.path.exists(f"{D}/{fn}"):
            for l in open(f"{D}/{fn}"):
                p = l.rstrip("\n").split("\t")
                if len(p) >= 2:
                    titles[p[0]] = p[1]
                    if kind == "short":
                        shorts.add(p[0])
    s = summary.setdefault(h, {"long": 0, "short": 0, "subs-manual": 0, "subs-auto": 0, "whisper": 0, "missing": 0, "words": 0})
    for vid, st in src.items():
        info = {}
        try:
            info = json.load(open(f"{D}/raw/{vid}.info.json"))
        except Exception:
            pass
        words = 0
        if os.path.exists(f"{D}/{vid}.txt"):
            words = len(re.sub(r"\[\d+(?::\d+)+\]", " ", open(f"{D}/{vid}.txt").read()).split())
        kind = "short" if vid in shorts else "long"
        out[vid] = {"channel": h, "title": info.get("title") or titles.get(vid, ""), "date": info.get("upload_date"),
                    "duration_s": info.get("duration"), "kind": kind, "src": st, "words": words}
        s[kind] += 1
        s[st] += 1
        s["words"] += words
json.dump(out, open(f"{ROOT}/videos.json", "w"), indent=1, ensure_ascii=False)
for h, s in summary.items():
    print(h, s)
