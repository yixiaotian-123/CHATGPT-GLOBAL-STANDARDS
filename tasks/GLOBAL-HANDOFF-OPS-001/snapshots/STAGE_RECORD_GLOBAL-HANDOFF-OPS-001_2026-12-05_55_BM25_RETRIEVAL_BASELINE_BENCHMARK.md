# STAGE RECORD｜GLOBAL-HANDOFF-OPS-001｜Stage55 BM25 RETRIEVAL BASELINE BENCHMARK

- Index-maintainer Task ID: GLOBAL-HANDOFF-OPS-001
- Target professional Task ID: COMMERCIAL-FILM-CONTENT-001
- Date: 2026-12-05
- Status: BM25_BASELINE_EXECUTED / DEVELOPMENT_SET_ONLY / NOT_L6
- Parent main: ffe678a1739727d73053ac93e421777751b8f4ea
- Prior Stage54 commit: 7492e0c182581b104ea6245913a62a81d78e226c
- Detailed Note: tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-12-05-bm25-retrieval-baseline-benchmark-commercial-film-content-001.md

## 1. Work completed

Executed a one-session BM25 lexical retrieval baseline over the 17 exact-Blob-pinned source documents in the existing COMMERCIAL-FILM-CONTENT-001 content register. Corpus composition: 8 documents from main commit 828302a35cb47409865404e25efa830143d31423 and 9 documents from candidate branch commit 208e7af9692bd30c522bd44245f77d5817ae0a93.

All 17 fetched Blob SHAs match the registered values. The ranking used full text, Chinese character bigrams and Latin/numeric tokens; it did not use register topic tags, embeddings, vector search, authority reranking or a persistent runtime.

## 2. Benchmark

12 queries: 11 answerable and 1 intentionally unanswerable. Gold source sets were prepared from the curated register and prior source review before ranking. This is a controlled development-set baseline, not a blind or held-out benchmark.

- Mean Recall@5: 0.811
- Mean Precision@5: 0.436
- MRR: 0.894
- Mean Recall@10: 1.000
- At least one gold source in Top 5: 11/11
- All gold sources in Top 10: 11/11

## 3. Failures found

1. Top-5 precision is only 43.6%; irrelevant adjacent documents remain common.
2. A stale historical provenance manifest ranked above current authoritative Task README/registry for a current-registration conflict query.
3. An unanswerable request for independent product efficacy evidence retrieved a Claim/Proof methodology document at rank one; no calibrated abstention gate exists.
4. Some lifecycle questions ranked the test protocol/candidate Skill above current authoritative status records.

## 4. Retrieval infrastructure findings

- GitHub repository metadata: `is_code_search_indexed=false`.
- 17 target-repository code-search probes returned zero results; control searches against openai/tiktoken returned results.
- Mac Remote device was online, but its current allow-list did not include the Task Hub mirror path. One allowed external-volume candidate path was NOT_FOUND. No permission/configuration change was made.
- Mac HQ mirror HEAD/index/worktree: UNVERIFIED.

## 5. Concurrent updates and index reconciliation

Since Stage54, main advanced through four concurrent commits affecting the JCH Task README, two notes, two snapshots and PROJECT_REGISTRY. All were re-read and preserved. The shared file index had four missing JCH paths and two stale Blob pointers; this archive reconciles those with the two new Stage55 files. No JCH file content was modified.

## 6. Decision and next gate

**BM25 baseline: executed; promising candidate retrieval, not authoritative answer selection; NOT L6.**

Do not build a vector database yet. Next build a small hybrid prototype with BM25 candidate retrieval, metadata/authority/lifecycle reranking, evidence-state gating and abstention. Acceptance must use a new held-out query set and separately judged relevance/answerability. A persistent local runtime remains blocked until the repository is searchable through an authorized path or GitHub code search is indexed.

## 7. Protection

No Task source document, candidate branch, other Task content, PRIVATE repository, Project Sources, Mac allow-list or production asset was modified. No merge/rebase/force-push, deletion or overwrite was performed.
