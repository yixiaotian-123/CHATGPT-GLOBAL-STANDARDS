# Stage56｜权威性约束混合检索原型实测纪要

- Index-maintainer Task ID：`GLOBAL-HANDOFF-OPS-001`
- Target professional Task ID：`COMMERCIAL-FILM-CONTENT-001`
- Date：2026-12-05
- Status：`PROTOTYPE_EXECUTED / LIMITED_PILOT / NOT_L6`
- Main commit used：`3cf95679bbc86fecf58c1bec7118fa647be0b5f9`
- Candidate commit used：`208e7af9692bd30c522bd44245f77d5817ae0a93`
- Source register Blob：`d994e640a8ee4dfbca37bf73a829353f9936dcd6`
- Prototype：`tasks/GLOBAL-HANDOFF-OPS-001/artifacts/retrieval-prototype/stage56_hybrid_retrieval_prototype_v0.1.1.py` — Blob `36b8485abe96cdff755cf65e0db59c2ed242fdfa`
- Benchmark output：`tasks/GLOBAL-HANDOFF-OPS-001/artifacts/retrieval-prototype/stage56_benchmark_results_v0.1.1.json`

## 1. Objective

Implement and execute a small retrieval prototype that addresses the three Stage55 failures:
1. stale historical documents outranking current authority;
2. method/candidate documents being mistaken for empirical proof;
3. no-evidence queries receiving plausible-looking results instead of abstention.

The work remains limited to the existing 17-document `COMMERCIAL-FILM-CONTENT-001` pilot corpus. No Task Hub taxonomy redesign or vector database was started.

## 2. Source and corpus integrity

- 17 complete source documents fetched and checked against Git tree Blob SHAs: **17/17 PASS**.
- Corpus size: 118,773 characters.
- Main sources D001–D008 were read from pinned main `3cf95679bbc86fecf58c1bec7118fa647be0b5f9`; candidate sources D009–D017 were read from the pinned R2 commit `208e7af9692bd30c522bd44245f77d5817ae0a93`.
- One expected register-pointer drift was detected: D002's content-register Blob is `3bb7fe179f471f77115afa68289d56b43190145b`, while the current authoritative `PROJECT_REGISTRY.md` on main (version 1.4.64) is Blob `270dd428aac1a8e1d983992b813feb286a59e36c`. The prototype used the current main registry and recorded the drift; it did not edit the content register.
- No other source pointer drift occurred.

## 3. Prototype design

The Python standard-library-only prototype implements:

- BM25 over full text and source path.
- A second BM25 field over title, role, content class, evidence/lifecycle status and topic tags.
- Weighted fusion: 0.68 normalized full-text BM25 + 0.32 normalized metadata BM25.
- Role-based authority boosts, knowledge-unit metadata and current-state stale-source penalties.
- A source-conflict bundle: current authoritative sources appear first, while the historical conflict source remains visible with the label `HISTORICAL_CONFLICT_CONTEXT`.
- Evidence-state preservation: `VERIFIED`, `SOURCE_REPORTED`, `PROPOSED` and stale historical metadata are not collapsed into one status.
- Empirical evidence gate: product-proof/testimonial claims require an explicit empirical-source role with `VERIFIED` evidence.
- Abstention when no qualifying empirical source exists or lexical support is below threshold.

No embeddings, vector database, LLM semantic intent classifier or persistent local index was used.

## 4. Development-set comparison

Same 17-document corpus and same 14 queries (12 answerable, 2 intentionally unsupported):

| Metric | BM25 only | Hybrid |
|---|---:|---:|
| Recall@5 | 91.0% | **100.0%** |
| Precision@5 | 51.7% | **58.3%** |
| Precision@3 | 69.4% | **86.1%** |
| MRR | 95.8% | **100.0%** |
| Gold source hit in Top 5 | 12/12 | 12/12 |
| Unsupported queries abstained | 0/2 | **2/2** |
| Answerable queries falsely abstained | 0 | **0** |

## 5. Post-fix holdout challenge

Eight new queries (6 answerable, 2 unsupported empirical-evidence requests), run after the role/authority weights were frozen:

- Recall@5：95.8%
- Precision@5：56.7%
- Precision@3：77.8%
- MRR：100.0%
- Answerable queries with a gold source in Top 5：6/6
- Unsupported queries abstained：2/2
- False abstentions：0

All 12 specialized assertions passed, including current authority ordering, historical conflict retention, authorization source retrieval, runtime status retrieval, evidence-label preservation and negative-query abstention.

## 6. Calibration failure and correction

The first holdout attempt exposed a real intent-alias gap: `真实用户口碑数据` was not classified as a testimonial/evidence query, so the empirical evidence gate did not run.

Correction:
- Added `用户口碑`, `口碑数据`, `满意度调查`, `独立用户评价` and `真实客户评价` aliases.
- Re-ran with a fresh wording: `真实客户满意度调查或独立用户评价数据`.
- The new negative query correctly abstained with `NO_VERIFIED_EMPIRICAL_SOURCE_IN_CORPUS`.

The first failed attempt is not hidden or counted as a pass. The final holdout figures above are post-fix results; they remain a small curated challenge set, not an independent blind benchmark.

## 7. Decision

**The prototype is useful enough to preserve and continue, but not ready for L6 or production.**

Recommended next step: Stage57 cross-Task validation on a second, structurally different professional Task, using a new query set and explicit negative/evidence-state challenges. Keep the same engine interface; do not add a vector database unless cross-Task tests show a material retrieval gap that lexical + metadata cannot solve.

## 8. Evidence and protection

- VERIFIED：17/17 source Blob checks; one expected D002 register drift; actual Mac Remote execution; development and post-fix holdout metrics; 12/12 specialized assertions.
- VERIFIED：Mac Remote ran the script read-only in an ephemeral process; no local files were written.
- NOT IMPLEMENTED：persistent runtime, local index, embeddings, vector database, background synchronization, Project Sources deployment or L6.
- No target Task source, R2 candidate branch, other Task content, Project Sources, Mac Remote allow-list or production data was modified.
