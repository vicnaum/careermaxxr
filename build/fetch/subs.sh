#!/bin/bash
# usage: subs.sh HANDLE IDFILE(one id per line). Downloads captions + info.json into raw/
H=$1; IDS=$2
D="$(cd "$(dirname "$0")/../.." && pwd)/sources/youtube"/$H
sed 's#^#https://www.youtube.com/watch?v=#' "$IDS" > "$D/urls${TAG}.txt"
cd "$D" && /opt/homebrew/bin/yt-dlp --no-update --ignore-errors --skip-download --write-subs --write-auto-subs \
  --sub-langs "en$,en-orig$,en-US$,en-GB$" --sub-format vtt --write-info-json \
  --download-archive "$D/${ARCH:-archive.txt}" --sleep-requests 0.5 --sleep-subtitles 1 \
  -o "$D/raw/%(id)s.%(ext)s" -a "$D/urls${TAG}.txt" > "$D/subs${TAG}.log" 2>&1
echo done $H
