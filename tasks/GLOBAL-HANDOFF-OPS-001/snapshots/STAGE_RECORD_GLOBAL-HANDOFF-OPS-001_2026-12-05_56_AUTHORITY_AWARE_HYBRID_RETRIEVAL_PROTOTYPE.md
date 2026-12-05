# STAGE RECORD｜GLOBAL-HANDOFF-OPS-001｜Stage56 Authority-aware Hybrid Retrieval Prototype

- Maintainer Task ID: `GLOBAL-HANDOFF-OPS-001`
- Target professional Task ID: `COMMERCIAL-FILM-CONTENT-001`
- Date: 2026-12-05
- Status: `PROTOTYPE_EXECUTED / LIMITED_PILOT / NOT_L6`
- Parent main: `3cf95679bbc86fecf58c1bec7118fa647be0b5f9`
- Candidate source commit: `208e7af9692bd30c522bd44245f77d5817ae0a93`
- Source register Blob: `d994e640a8ee4dfbca37bf73a829353f9936dcd6`
- Operational note: [Stage56 benchmark note](tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-12-05-stage56-hybrid-retrieval-prototype-benchmark.md) — Blob `62347a5ee6abab203e42110a56de3b372c6994bf`
- Prototype code: [Python prototype](tasks/GLOBAL-HANDOFF-OPS-001/artifacts/retrieval-prototype/stage56_hybrid_retrieval_prototype_v0.1.1.py) — Blob `36b8485abe96cdff755cf65e0db59c2ed242fdfa`
- Benchmark results: [Stage56 results JSON](tasks/GLOBAL-HANDOFF-OPS-001/artifacts/retrieval-prototype/stage56_benchmark_results_v0.1.1.json) — Blob `1e2649a660c57f2a7a386b4b29294742348f6a25`
- Run guide: [Prototype README](tasks/GLOBAL-HANDOFF-OPS-001/artifacts/retrieval-prototype/README.md) — Blob `46f72fe22cc1e087c239ccc660644d9e4cba4907`

## 1. Stage objective

Implement and execute a small authority-aware hybrid retriever to address Stage55's three observed failures: stale-source ranking, method-as-proof confusion and missing abstention. Keep the existing 17-document pilot corpus; do not build a vector database or redesign the Task Hub taxonomy.

## 2. Source integrity

- 17 full-text documents fetched and checked against exact Git tree Blob SHAs: **17/17 PASS**.
- Total corpus: 118,773 characters.
- D001–D008 use pinned main `3cf95679bbc86fecf58c1bec7118fa647be0b5f9`; D009–D017 use pinned R2 candidate commit `208e7af9692bd30c522bd44245f77d5817ae0a93`.
- One expected content-register pointer drift was detected for D002: old register Blob `3bb7fe179f471f77115afa68289d56b43190145b`; current main `PROJECT_REGISTRY.md` Blob `270dd428aac1a8e1d983992b813feb286a59e36c` (registry V1.4.64). The prototype used the current main authority and preserved the old pointer as a drift record; the register itself was not modified.

## 3. Implementation

- BM25 over full text and source path.
- Separate BM25 over metadata: title, role, content class, evidence/lifecycle state and topic tags.
- Weighted fusion: 0.68 normalized full-text score + 0.32 normalized metadata score.
- Role-based authority boosts, knowledge-unit metadata and stale-current-state penalties.
- Conflict bundle: current authoritative sources are returned before a historical conflicting source; the latter remains labelled `HISTORICAL_CONFLICT_CONTEXT`.
- Evidence-state preservation: `VERIFIED`, `SOURCE_REPORTED`, `PROPOSED` and stale historical content are not collapsed.
- Empirical gate: product-proof/testimonial requests require an explicit empirical-source role with `VERIFIED` evidence.
- Abstention for no verified empirical source or low lexical support.
- Python standard library only; no embeddings, vector database, local file writes or persistent index.

## 4. Results

### Development set

14 queries: 12 answerable, 2 unsupported.

| Metric | BM25 only | Hybrid |
|---|---:|---:|
| Recall@5 | 91.0% | **100.0%** |
| Precision@5 | 51.7% | **58.3%** |
| Precision@3 | 69.4% | **86.1%** |
| MRR | 95.8% | **100.0%** |
| Unsupported queries abstained | 0/2 | **2/2** |
| Answerable false abstentions | 0 | **0** |

### Post-fix holdout challenge

8 queries: 6 answerable, 2 unsupported.

- Recall@5: 95.8%
- Precision@5: 56.7%
- Precision@3: 77.8%
- MRR: 100.0%
- Gold source found in Top 5: 6/6
- Unsupported queries abstained: 2/2
- Answerable false abstentions: 0

All 12 specialized assertions passed.

## 5. Calibration history

The first holdout attempt missed the phrase `真实用户口碑数据` because the initial intent aliases lacked `用户口碑`. The alias list was expanded and a fresh, differently worded negative query passed the empirical evidence gate. The initial failure is documented in the operational note and is not counted as a pass.

The final holdout set is a small curated challenge set, not an independent blind or external human benchmark.

## 6. Decision and next gate

**Stage56 prototype executed successfully as a limited pilot; not L6 and not production-ready.**

Proceed to Stage57 cross-Task validation using a second, structurally different professional Task and a new query set. Retain the current engine interface. Do not add a vector database unless cross-Task evidence shows a material gap that lexical + metadata retrieval cannot solve.

## 7. Protection and boundaries

- VERIFIED: Mac Remote ran the prototype read-only in an ephemeral process; no local files were written.
- NOT IMPLEMENTED: persistent runtime, local index, embeddings, vector database, background synchronization, Project Sources deployment or L6.
- No target Task source, candidate branch, other Task content, Project Sources, Mac Remote allow-list or production data was modified.
