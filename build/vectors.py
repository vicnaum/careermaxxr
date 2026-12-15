"""Vector store for the search index: every embedded text gets one vector, keyed by a hash of the text, so unchanged text is never
embedded again (the same scheme as writr and tarasov-skill).

data/index/vectors/{vectors.npy, keys.json, meta.json}   the store (float32, L2-normalized; meta holds the model name)
data/index/import/*/                                     vectors to merge in: the GitHub release (scripts/fetch_index.sh) and
                                                         the books zip (scripts/install_books.sh); removed once merged
Merging never overwrites, so the order of setup and books doesn't matter.
"""
import json, pathlib, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from texts import key
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
STORE, IMPORT = ROOT / "data/index/vectors", ROOT / "data/index/import"
MODEL = "BAAI/bge-base-en-v1.5"


def read(d):
    """{key: vector} of a store folder; empty if missing or made by another model. np.load keeps allow_pickle=False."""
    if not (d / "vectors.npy").exists():
        return {}
    meta = json.loads((d / "meta.json").read_text()) if (d / "meta.json").exists() else {}
    if meta.get("model", MODEL) != MODEL:
        print(f"skipping {d}: made by {meta['model']}, not {MODEL}")
        return {}
    return dict(zip(json.loads((d / "keys.json").read_text()), np.load(d / "vectors.npy")))


def write(d, vecs, keys=None):
    keys = list(vecs) if keys is None else keys
    d.mkdir(parents=True, exist_ok=True)
    np.save(d / "vectors.tmp.npy", np.stack([vecs[k] for k in keys]).astype(np.float32))
    (d / "vectors.tmp.npy").replace(d / "vectors.npy")
    (d / "keys.json").write_text(json.dumps(keys))
    (d / "meta.json").write_text(json.dumps({"model": MODEL}))


def embed(texts):
    """Vectors (float32, one row per text) from the store; imports are merged first, missing texts are embedded and saved."""
    have = read(STORE)
    imports = sorted(p for p in IMPORT.glob("*") if p.is_dir())
    for d in imports:
        for k, v in read(d).items():
            have.setdefault(k, v)
    keys = [key(t) for t in texts]
    todo = {k: t for k, t in zip(keys, texts) if k not in have}
    print(f"    vectors: {len(keys) - len(todo)} reused, {len(todo)} to embed", flush=True)
    if todo:
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer(MODEL)
        V = model.encode(list(todo.values()), batch_size=64, normalize_embeddings=True, show_progress_bar=False)
        have.update(zip(todo, V))
    if todo or imports:
        write(STORE, have)
    for d in imports:
        shutil.rmtree(d)
    return np.stack([have[k] for k in keys]).astype(np.float32)
