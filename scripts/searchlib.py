"""Search core shared by scripts/search.py and build/eval/run.py.
Hybrid ranking: bge-base cosine + BM25, fused by reciprocal rank, with optional tier boost.
"""
import json, pathlib, re
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
QPREFIX = "Represent this sentence for searching relevant passages: "
TIER_BONUS = {"core": 1.0, "standard": 0.4, "niche": 0.0}
_tok = re.compile(r"[a-z0-9']+")
STOP = set("a an the and or of to in on for with my me i is it that this be are was at as by from so but not you your we they he she his her our".split())

def tok(s):
    return [w for w in _tok.findall(s.lower()) if w not in STOP]

class Index:
    def __init__(self, model=None):
        from rank_bm25 import BM25Okapi
        self.meta = json.loads((ROOT / "data/index/meta.json").read_text())
        self.X = {c: np.load(ROOT / f"data/index/{c}.npy") for c in ("canon", "cases", "phrasings")}
        bj = ROOT / "data/index/books.json"            # optional book layer (only where the books are present)
        if bj.exists() and (ROOT / "data/index/books.npy").exists():
            self.meta["books"] = json.loads(bj.read_text())
            self.X["books"] = np.load(ROOT / "data/index/books.npy")
        self.bm = {c: BM25Okapi([tok(r["text"]) for r in self.meta[c]]) for c in self.X}
        if model is None:
            from sentence_transformers import SentenceTransformer
            model = SentenceTransformer("BAAI/bge-base-en-v1.5")
        self.model = model

    def embed(self, q):
        return self.model.encode([QPREFIX + q], normalize_embeddings=True)[0]

    def search(self, q, coll="canon", k=8, situation=None, tier=None, audience="ic",
               w_vec=1.0, w_bm=1.0, tier_boost=0.0, rrf_k=60, qv=None):
        rows = self.meta[coll]
        ok = np.array([(not situation or situation in r.get("situations", []))
                       and (not tier or r.get("tier") == tier)
                       and not (coll == "canon" and (r.get("dup") or (audience == "ic" and r.get("audience") == "manager")))
                       for r in rows])
        qv = self.embed(q) if qv is None else qv
        vs = self.X[coll] @ qv
        bs = self.bm[coll].get_scores(tok(q))
        vs[~ok] = -9; bs[~ok] = -9
        score = np.zeros(len(rows))
        for w, s in ((w_vec, vs), (w_bm, bs)):
            if w:
                order = np.argsort(-s)[:300]
                score[order] += w / (rrf_k + np.arange(len(order)))
        if tier_boost and coll == "canon":
            score += tier_boost * np.array([TIER_BONUS.get(r.get("tier"), 0) for r in rows]) * (score > 0)
        top = [i for i in np.argsort(-score)[:k] if ok[i] and score[i] > 0]
        return [rows[i] for i in top]
