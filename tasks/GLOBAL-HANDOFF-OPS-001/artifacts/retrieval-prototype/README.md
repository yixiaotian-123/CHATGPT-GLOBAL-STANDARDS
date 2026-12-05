# Stage56 Hybrid Retrieval Prototype v0.1.1

- Maintainer Task ID: `GLOBAL-HANDOFF-OPS-001`
- Pilot target Task ID: `COMMERCIAL-FILM-CONTENT-001`
- Status: `PROTOTYPE_EXECUTED / LIMITED_PILOT / NOT_L6`
- Date: 2026-12-05

## Files

- `stage56_hybrid_retrieval_prototype_v0.1.1.py` — one-file Python prototype; Blob `36b8485abe96cdff755cf65e0db59c2ed242fdfa`.
- `stage56_benchmark_results_v0.1.1.json` — source pins, metrics, assertions and known limitations.
- The full execution record is in the parent Task's Stage56 note and snapshot.

## Run

From a Python 3 environment with outbound access to the public GitHub repository:

```bash
python3 stage56_hybrid_retrieval_prototype_v0.1.1.py
```

- Python standard library only; no package installation.
- Fetches the content register and 17 pinned source documents from GitHub.
- Verifies source Blob SHAs against the corresponding Git tree before retrieval.
- Prints a JSON benchmark report to stdout.
- Does not write local files or modify GitHub.
- Uses pinned commits for repeatability; update pins deliberately before a new benchmark.

## Retrieval design

1. BM25 over full document text and source path.
2. Separate BM25 over title, role, content class, evidence/lifecycle status and topic tags.
3. Weighted fusion: 0.68 full-text + 0.32 metadata.
4. Role-based authority boosts and knowledge-unit metadata.
5. Current-state penalty for stale historical material.
6. Conflict bundle: current authoritative sources appear before the historical conflicting source, which remains visible as historical context.
7. Evidence gate: product-proof and testimonial claims require an explicit empirical-source role with VERIFIED evidence.
8. Abstention when no qualifying empirical source exists or lexical support is too weak.

## Stage56 results

| Metric | BM25 only | Hybrid development |
|---|---:|---:|
| Recall@5 | 91.0% | **100.0%** |
| Precision@5 | 51.7% | **58.3%** |
| Precision@3 | 69.4% | **86.1%** |
| MRR | 95.8% | **100.0%** |
| Unsupported queries correctly abstained | 0/2 | **2/2** |
| False abstentions on answerable queries | 0 | **0** |

Post-fix challenge set: 6/6 answerable queries retrieved a gold source; 2/2 unsupported empirical queries were abstained; no answerable query was falsely rejected.

## Known calibration fix

The first holdout attempt missed the phrase `真实用户口碑数据` because the testimonial alias list did not include `用户口碑`. The alias set was expanded and a fresh, differently worded negative query passed the evidence gate. The failed first attempt is preserved in the Stage56 note; the final post-fix results are in the benchmark JSON.

## Limits

- Only 17 curated documents from one professional Task; not whole-repository or cross-domain acceptance.
- Test queries and gold labels were curated from the content register/prior review, not an independent blind or external human benchmark.
- Intent aliases and role weights are deterministic heuristics, not a trained semantic classifier.
- No embeddings, vector database, persistent index, background refresh, L6 or production deployment.
- A no-evidence result means no qualifying source in this 17-document corpus, not that no such evidence exists elsewhere.
