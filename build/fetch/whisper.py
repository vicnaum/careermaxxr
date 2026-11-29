import pathlib
#!/usr/bin/env python3 -I
"""usage: whisper.py HANDLE  -- transcribe ids in missing.txt (<40min) with whisper-cli; updates src.json; lists long ones in toolong.txt"""
import sys, os, json, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
ROOT = str(pathlib.Path(__file__).resolve().parents[2] / "sources/youtube")
MODEL = os.path.expanduser(os.environ.get("WHISPER_MODEL", "~/.cache/whisper/ggml-large-v3-turbo-q5_0.bin"))
H = sys.argv[1]
D = f"{ROOT}/{H}"
T = str(pathlib.Path(__file__).resolve().parent / "tmp" / H)
os.makedirs(T, exist_ok=True)
import importlib.util
spec = importlib.util.spec_from_file_location("conv", str(pathlib.Path(__file__).resolve().parent / "convert_lib.py"))
conv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(conv)

ids = [l.strip() for l in open(f"{D}/missing.txt") if l.strip()]
src = json.load(open(f"{D}/src.json"))
toolong = []
for vid in ids:
    if os.path.exists(f"{D}/{vid}.txt"):
        continue
    dur = 0
    try:
        dur = json.load(open(f"{D}/raw/{vid}.info.json")).get("duration") or 0
    except Exception:
        pass
    if dur >= 2400:
        toolong.append(vid)
        continue
    wav = f"{T}/{vid}.wav"
    if not os.path.exists(wav):
        subprocess.run(["/opt/homebrew/bin/yt-dlp", "--no-update", "-q", "-x", "--audio-format", "wav",
                        "--postprocessor-args", "ffmpeg:-ar 16000 -ac 1", "--sleep-requests", "1",
                        "-o", f"{T}/{vid}.%(ext)s", f"https://www.youtube.com/watch?v={vid}"])
    if not os.path.exists(wav):
        print("download failed", vid, flush=True)
        continue
    subprocess.run(["/opt/homebrew/bin/whisper-cli", "-m", MODEL, "-l", "en", "-f", wav, "-ovtt", "-of", f"{T}/{vid}", "-np"],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    vtt = f"{T}/{vid}.vtt"
    if os.path.exists(vtt):
        lines = conv.parse_vtt(vtt, dedupe=False)
        if lines:
            open(f"{D}/{vid}.txt", "w").write(conv.to_text(lines))
            src[vid] = "whisper"
            json.dump(src, open(f"{D}/src.json", "w"), indent=0)
            print("ok", vid, flush=True)
open(f"{D}/toolong.txt", "w").write("\n".join(toolong) + ("\n" if toolong else ""))
print("done", H, "toolong:", len(toolong))
