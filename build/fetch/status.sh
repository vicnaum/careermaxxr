#!/bin/bash
cd "$(cd "$(dirname "$0")/../.." && pwd)/sources/youtube"
for h in NewelOfKnowledge GPlusAnimation JeffSu ALifeEngineered alexanderlyon theseriouscto JeffersonFisher askvinh; do
  echo "$h $(ls $h/raw 2>/dev/null | grep -c info.json)/$(wc -l < $h/ids.txt) 429s:$(grep -c 429 $h/subs.log 2>/dev/null) running:$(pgrep -f "subs.sh $h" | wc -l)"
done
