# /// script
# requires-python = ">=3.11"
# dependencies = ["sentence-transformers>=3.4", "transformers>=4.51", "torch", "numpy", "rank-bm25"]
# ///
"""careermaxxr: compare embedding models and rerankers on build/eval/scenarios.json (canon retrieval).
Read-only use of the repo. Usage: uv run cm_exp.py /path/to/careermaxxr [model keys...]
"""
import json, pathlib, sys, time
import numpy as np
import torch

REPO = pathlib.Path(sys.argv[1])
sys.path.insert(0, str(REPO / "scripts"))
import searchlib
from searchlib import Index

OUT = pathlib.Path(__file__).parent / "cm-results-multi"
OUT.mkdir(exist_ok=True)
DEV = "mps" if torch.backends.mps.is_available() else "cpu"
S = json.loads((REPO / "build/eval/scenarios.json").read_text())
RW = json.loads((REPO / "build/eval/rewrites.json").read_text())
canon = json.loads((REPO / "data/canon/canon.json").read_text())
texts = [f"{e['title']}. {e['claim']} {e['mechanism']} {e['staff_eng']}" for e in canon]

QI = "Instruct: Given a person's description of a workplace situation, retrieve career-advice principles that help them handle it\nQuery:"
MODELS = {
    "bge-base-en-v1.5": ("BAAI/bge-base-en-v1.5", searchlib.QPREFIX, ""),
    "bge-m3": ("BAAI/bge-m3", "", ""),
    "qwen3-emb-0.6b": ("Qwen/Qwen3-Embedding-0.6B", QI, ""),
    "qwen3-emb-4b": ("Qwen/Qwen3-Embedding-4B", QI, ""),
    "embeddinggemma-300m": ("google/embeddinggemma-300m", "task: search result | query: ", "title: none | text: "),
}
keys = sys.argv[2:] or list(MODELS)

idx = Index(model=object())  # skip loading the default model; we swap vectors per model

def metrics(results):
    rec = hit = rel = mrr = 0
    for s, res in zip(S, results):
        res = res[:8]
        exp, acc = set(s["expected"]), set(s["expected"]) | set(s.get("acceptable", []))
        rec += len(exp & set(res)) / len(exp); hit += bool(exp & set(res)); rel += len(acc & set(res)) / 8
        r = next((i + 1 for i, x in enumerate(res) if x in exp), None); mrr += 1 / r if r else 0
    n = len(S)
    return dict(recall8=round(rec / n, 3), hit8=round(hit / n, 3), relevant8=round(rel / n, 3), mrr=round(mrr / n, 3))

rows = []
cands = {}  # model -> per-scenario top-30 ids (hybrid), for reranking
for k in keys:
    mid, qp, dp = MODELS[k]
    t0 = time.time()
    try:
        from sentence_transformers import SentenceTransformer
        m = SentenceTransformer(mid, device=DEV)
    except Exception as ex:
        print(f"{k}: load failed: {ex}", flush=True); continue
    X = m.encode([dp + t for t in texts], batch_size=16, normalize_embeddings=True).astype(np.float32)
    Q = m.encode([qp + s["query"] for s in S], batch_size=8, normalize_embeddings=True).astype(np.float32)
    secs = time.time() - t0
    idx.X["canon"] = X
    allq = sorted({q for s in S for q in [s["query"]] + RW.get(s["id"], [])})
    QV = dict(zip(allq, m.encode([qp + q for q in allq], batch_size=8, normalize_embeddings=True).astype(np.float32)))
    for variant, kw in (("multi vec", {"w_bm": 0}), ("multi hybrid", {}), ("multi hybrid+tier.004", {"tier_boost": 0.004})):
        res = []
        for s in S:
            fused = {}
            for q in [s["query"]] + RW.get(s["id"], []):
                for r, row in enumerate(idx.search(q, k=20, qv=QV[q], **kw)):
                    fused[row["id"]] = fused.get(row["id"], 0) + 1 / (60 + r)
            res.append(sorted(fused, key=fused.get, reverse=True)[:30])
        if variant == "multi hybrid+tier.004": cands[k] = res
        rows.append({"model": k, "variant": variant, **metrics(res), "embed_secs": round(secs)})
        print(rows[-1], flush=True)
    del m
    if DEV == "mps": torch.mps.empty_cache()

# ---- rerankers over the hybrid top-30
by_id = {e["id"]: t for e, t in zip(canon, texts)}

def qwen_reranker(name):
    from transformers import AutoTokenizer, AutoModelForCausalLM
    tok = AutoTokenizer.from_pretrained(name, padding_side="left")
    mod = AutoModelForCausalLM.from_pretrained(name, torch_dtype=torch.float16 if DEV == "mps" else torch.float32).to(DEV).eval()
    yes, no = tok.convert_tokens_to_ids("yes"), tok.convert_tokens_to_ids("no")
    pre = "<|im_start|>system\nJudge whether the Document meets the requirements based on the Query and the Instruct provided. Note that the answer can only be \"yes\" or \"no\".<|im_end|>\n<|im_start|>user\n"
    suf = "<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"
    inst = "Given a person's description of a workplace situation, retrieve career-advice principles that help them handle it"
    @torch.no_grad()
    def score(q, docs):
        out = []
        for i in range(0, len(docs), 8):
            batch = [pre + f"<Instruct>: {inst}\n<Query>: {q}\n<Document>: {d}" + suf for d in docs[i:i + 8]]
            enc = tok(batch, padding=True, truncation=True, max_length=2048, return_tensors="pt").to(DEV)
            lg = mod(**enc).logits[:, -1, :]
            two = torch.stack([lg[:, no], lg[:, yes]], 1).float().log_softmax(1)[:, 1].exp()
            out += two.tolist()
        return out
    return score

def ce_reranker(name):
    from sentence_transformers import CrossEncoder
    ce = CrossEncoder(name, device=DEV)
    return lambda q, docs: ce.predict([(q, d) for d in docs], batch_size=16).tolist()

RERANKERS = {"qwen3-rerank-0.6b": lambda: qwen_reranker("Qwen/Qwen3-Reranker-0.6B"),
             "qwen3-rerank-4b": lambda: qwen_reranker("Qwen/Qwen3-Reranker-4B"),
             "bge-reranker-v2-m3": lambda: ce_reranker("BAAI/bge-reranker-v2-m3")}
for rk, mk in RERANKERS.items():
    t0 = time.time()
    try:
        sc = mk()
    except Exception as ex:
        print(f"{rk}: load failed: {ex}", flush=True); continue
    for emb, cand in cands.items():
        t1 = time.time()
        res = []
        for s, c in zip(S, cand):
            ss = sc(s["query"], [by_id[x] for x in c])
            res.append([x for _, x in sorted(zip(ss, c), key=lambda p: -p[0])])
        rows.append({"model": emb, "variant": f"hybrid+{rk}", **metrics(res),
                     "rerank_secs_per_query": round((time.time() - t1) / len(S), 2)})
        print(rows[-1], flush=True)

(OUT / f"results-{int(time.time())}.json").write_text(json.dumps(rows, indent=1))
print("\nmodel                 variant                         recall@8 hit@8 rel@8  MRR")
for r in rows:
    print(f"{r['model']:21s} {r['variant']:40s} {r['recall8']:.2f}     {r['hit8']:.2f}  {r['relevant8']:.2f}  {r['mrr']:.2f}")
