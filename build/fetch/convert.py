import pathlib
#!/usr/bin/env python3 -I
"""usage: convert.py HANDLE  -- VTT -> <id>.txt for each id in ids.txt; writes src.json (id->src) and missing.txt"""
import sys, os, re, json, html

ROOT = str(pathlib.Path(__file__).resolve().parents[2] / "sources/youtube")
TAG = re.compile(r"<[^>]*>")
TS = re.compile(r"(?:(\d+):)?(\d+):(\d+)\.(\d+)\s+-->")


def parse_vtt(path, dedupe):
    """return list of (start_seconds, line)"""
    text = open(path, encoding="utf-8", errors="replace").read().replace("\r", "")
    cues = []
    for ln in text.split("\n"):
        m = TS.search(ln)
        if m:
            h = int(m.group(1) or 0)
            cues.append([h * 3600 + int(m.group(2)) * 60 + int(m.group(3)), []])
        elif cues and not ln.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")):
            cues[-1][1].append(ln)
    out = []
    prev = []
    for start, body in cues:
        cur = []
        for ln in body:
            ln = html.unescape(TAG.sub("", ln)).replace(" ", " ")
            ln = re.sub(r"\s+", " ", ln).strip()
            if ln:
                cur.append(ln)
        if dedupe:
            new = [l for l in cur if l not in prev]
        else:
            new = cur
        for l in new:
            out.append((start, l))
        prev = cur
    return out


def fmt(t):
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"[{h}:{m:02d}:{s:02d}]" if h else f"[{m:02d}:{s:02d}]"


def to_text(lines):
    paras = []
    pstart = None
    cur = []
    for t, l in lines:
        if pstart is None or t - pstart >= 60:
            if cur:
                paras.append(" ".join(cur))
            pstart = t
            cur = [fmt(t)]
        cur.append(l)
    if cur:
        paras.append(" ".join(cur))
    return "\n\n".join(paras) + "\n"


def main():
    H = sys.argv[1]
    D = f"{ROOT}/{H}"
    raw = f"{D}/raw"
    ids = [l.strip() for l in open(f"{D}/ids.txt") if l.strip()]
    src = {}
    if os.path.exists(f"{D}/src.json"):
        src = json.load(open(f"{D}/src.json"))
    missing = []
    for vid in ids:
        if src.get(vid) == "whisper" and os.path.exists(f"{D}/{vid}.txt"):
            continue
        info = f"{raw}/{vid}.info.json"
        manual = False
        if os.path.exists(info):
            try:
                j = json.load(open(info))
                manual = any(k == "en" or k.startswith("en-") for k in (j.get("subtitles") or {}))
            except Exception:
                pass
        cands = []
        if manual:
            cands = [f"{raw}/{vid}.en.vtt"] + sorted(
                f"{raw}/{f}" for f in os.listdir(raw) if f.startswith(vid + ".en-") and f.endswith(".vtt") and "orig" not in f)
            kind = "subs-manual"
        else:
            cands = [f"{raw}/{vid}.en-orig.vtt", f"{raw}/{vid}.en.vtt"]
            cands += sorted(f"{raw}/{f}" for f in os.listdir(raw) if f.startswith(vid + ".en") and f.endswith(".vtt"))
            kind = "subs-auto"
        done = False
        for c in cands:
            if os.path.exists(c) and os.path.getsize(c) > 0:
                lines = parse_vtt(c, dedupe=not manual)
                if lines:
                    open(f"{D}/{vid}.txt", "w").write(to_text(lines))
                    src[vid] = kind
                    done = True
                    break
        if not done and manual:
            for c in [f"{raw}/{vid}.en-orig.vtt", f"{raw}/{vid}.en.vtt"]:
                if os.path.exists(c) and os.path.getsize(c) > 0:
                    lines = parse_vtt(c, dedupe=True)
                    if lines:
                        open(f"{D}/{vid}.txt", "w").write(to_text(lines))
                        src[vid] = "subs-auto"
                        done = True
                        break
        if not done:
            src[vid] = "missing"
            missing.append(vid)
    json.dump(src, open(f"{D}/src.json", "w"), indent=0)
    open(f"{D}/missing.txt", "w").write("\n".join(missing) + ("\n" if missing else ""))
    from collections import Counter
    print(H, Counter(src.values()))


main()
