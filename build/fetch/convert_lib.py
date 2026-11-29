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


