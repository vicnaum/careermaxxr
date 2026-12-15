"""Print how many public texts have no vector in the store yet (used by scripts/fetch_index.sh)."""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from texts import ROOT, key, public_texts
have = set()  # the store, plus vectors waiting in data/index/import/ (e.g. from the books zip)
for k in [ROOT / "data/index/vectors/keys.json", *(ROOT / "data/index/import").glob("*/keys.json")]:
    if k.exists():
        have |= set(json.loads(k.read_text()))
print(len({key(t) for ts in public_texts().values() for t in ts} - have))
