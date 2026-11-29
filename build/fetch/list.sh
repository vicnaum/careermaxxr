#!/bin/bash
# usage: list.sh HANDLE  -> writes list-videos.tsv and list-shorts.tsv
H=$1
D="$(cd "$(dirname "$0")/../.." && pwd)/sources/youtube"/$H
mkdir -p "$D/raw"
for T in videos shorts; do
  /opt/homebrew/bin/yt-dlp --flat-playlist --ignore-errors --print "%(id)s	%(title)s	%(duration)s" "https://www.youtube.com/@$H/$T" > "$D/list-$T.tsv" 2> "$D/list-$T.err"
done
wc -l "$D"/list-*.tsv
