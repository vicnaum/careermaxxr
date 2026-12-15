"""Print how many public texts have no vector in the store yet (used by scripts/fetch_index.sh)."""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from texts import ROOT, key, public_texts
k = ROOT / "data/index/vectors/keys.json"
have = set(json.loads(k.read_text())) if k.exists() else set()
print(len({key(t) for ts in public_texts().values() for t in ts} - have))
