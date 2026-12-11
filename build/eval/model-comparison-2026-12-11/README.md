# Embedding model and reranker comparison, 11 Dec 2026

**Verdict: keep `BAAI/bge-base-en-v1.5`. No Qwen model or reranker earns its cost here.**

## Test set

**The run used `../scenarios.json` (23 scenarios) and `../rewrites.json`.**

- The run tested canon retrieval only. The other collections kept their current vectors.
- The harness reproduces `../run.py` exactly for the current model, with hybrid at recall@8 0.12 and MRR 0.19.
- With 23 scenarios, one more hit moves hit@8 by 0.04.

## Results

**The skill's real path is multi-query search. It fuses the raw query with the agent's rewrites:**

| Model, multi hybrid + tier 0.004 | recall@8 | hit@8 | relevant@8 | MRR |
|---|---|---|---|---|
| bge-base-en-v1.5 (now) | 0.37 | 0.87 | 0.40 | 0.65 |
| Qwen3-Embedding-0.6B | 0.35 | 0.87 | 0.38 | 0.59 |
| Qwen3-Embedding-4B | 0.46 | 0.96 | 0.47 | 0.60 |

**Qwen3-Embedding-4B finds more of the expected principles but ranks the first one lower.** Switching to it would have two costs:

- Every collection would need re-embedding.
- Every search would load an 8 GB model.

The 4B model also scores hit@8 1.00 in multi-query vector-only mode. That result is in `cm-run2.log`.

**Rerankers made every setup worse, because they rescore against the raw query only.**

| Reranker over the fused top 30 of bge-base | recall@8 | hit@8 | MRR | Added time per query |
|---|---|---|---|---|
| none | 0.37 | 0.87 | 0.65 | none |
| Qwen3-Reranker-0.6B | 0.27 | 0.70 | 0.38 | 2.0 s |
| bge-reranker-v2-m3 | 0.28 | 0.78 | 0.43 | 1.7 s |
| Qwen3-Reranker-4B | 0.37 | 0.91 | 0.46 | 7.9 s |

The files `cm-run.log` and `cm-results/` hold the single-query results for bge-m3 and the rerankers. EmbeddingGemma was skipped because its download needs a license click on Hugging Face.

## How to rerun

- `uv run cm_exp.py ~/github/careermaxxr [model keys]` runs the single-query comparison.
- `uv run cm_exp2.py ~/github/careermaxxr [model keys]` runs the multi-query comparison.
- Both use the GPU via MPS and leave `data/` unchanged.
