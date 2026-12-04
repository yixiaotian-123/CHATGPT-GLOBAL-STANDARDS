# BM25 independent retrieval baseline benchmark｜COMMERCIAL-FILM-CONTENT-001

- Index-maintainer Task ID: GLOBAL-HANDOFF-OPS-001
- Target professional Task ID: COMMERCIAL-FILM-CONTENT-001
- Date: 2026-12-05
- Status: BM25_BASELINE_EXECUTED / DEVELOPMENT_SET_ONLY / NOT_L6
- Task Hub repository: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Main HEAD at archive preparation: `ffe678a1739727d73053ac93e421777751b8f4ea`
- Prior Stage54 commit: `7492e0c182581b104ea6245913a62a81d78e226c`
- Benchmark corpus: 17 exact-Blob-pinned documents, 8 from main commit `828302a35cb47409865404e25efa830143d31423`, 9 from R2 candidate commit `208e7af9692bd30c522bd44245f77d5817ae0a93`
- Total corpus text: 117,290 characters
- Detailed Stage record: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-12-05_55_BM25_RETRIEVAL_BASELINE_BENCHMARK.md`

## 1. Objective

Run a real automatic lexical retrieval baseline after the two manual L5 metadata-guided pilots. Measure whether a query can rank the correct source documents, and identify the remaining retrieval failures before any L6/vector-database proposal.

## 2. Corpus and source integrity

- 17 selected full-text Markdown documents were fetched at their exact registered commit refs.
- Blob SHA checks: 17/17 PASS.
- Branch isolation: 8 main-commit documents and 9 R2-candidate-commit documents; no branch merge or candidate modification.
- The corpus is the existing curated 17-document content-register pilot set. It is not all 81 files in the main Task directory and not the whole repository.
- The source register was used to define corpus membership and gold relevant-source sets; its topic tags were not used by the ranking algorithm.

## 3. Retrieval method

A one-session BM25 lexical baseline was executed in the current session:
- Full-text indexing over all 17 documents.
- Chinese character bigrams plus Latin/numeric tokenization.
- BM25 ranking (k1=1.2, b=0.75).
- No embeddings, vector database, register topic-tag features, authority reranker, query-expansion service or persistent runtime.
- 12 test queries: 11 answerable and 1 intentionally unanswerable.
- Gold source sets were prepared from the curated source register and prior source review before ranking. Therefore this is a controlled development-set baseline, not an independent blind/held-out benchmark.

## 4. Results

### 4.1 Answerable queries (11)

- Mean Recall@5: **0.811**
- Mean Precision@5: **0.436**
- Mean Reciprocal Rank (MRR): **0.894**
- Mean Recall@10: **1.000**
- Queries with at least one gold source in Top 5: **11/11**
- All gold source sets were recovered within Top 10: **11/11**

### 4.2 Key retrieval failures

1. **Low Top-5 precision:** only 43.6% of the first five results were gold-relevant on average. The baseline finds relevant files but returns too many adjacent/irrelevant files.
2. **Authority ordering failure:** for the query about an old provenance file claiming the Task was unregistered versus the current registry, the stale candidate-branch provenance file ranked first; current Task README and current registry ranked second and third. Text similarity alone does not enforce authority precedence.
3. **Abstention failure:** the unanswerable query asking for independent laboratory evidence of a product efficacy/certification returned the Claim/Proof methodology document at rank one. The retriever has no calibrated no-evidence/abstention gate and may surface a methodology source as if it were empirical proof.
4. **Status-query ranking:** some broad lifecycle queries ranked the test protocol or candidate Skill above the current Task README/stage record. Query intent and document authority/lifecycle need separate treatment.

### 4.3 GitHub native code-search route

- Repository search-index metadata reported `is_code_search_indexed=false`.
- 17 simple/natural-language code-search probes against this repository returned zero results.
- Control searches against `openai/tiktoken` returned results, indicating the search interface itself was responsive; the target repository was not indexed for code search at this check.
- Therefore GitHub native code search is not currently a usable retrieval backend for this repository.

### 4.4 Mac local-search route

- MacBook-Pro Remote device was online.
- Current Remote allow-list did not include the Task Hub repository mirror path.
- One allowed external-volume candidate path returned NOT_FOUND.
- No allow-list change was made. The Mac HQ mirror's current commit/index state was **UNVERIFIED** in this run.

## 5. Decision

**Result: BM25 baseline executed; retrieval quality is promising for candidate discovery but insufficient for authoritative answer selection or L6 acceptance.**

Do not create a vector database based on this result.

The next implementation target should be a small hybrid retrieval prototype using the existing content register:
1. BM25 or equivalent lexical candidate retrieval.
2. Metadata-aware source authority and lifecycle reranking (current Task README/registry/stage evidence above stale historical manifests when answering current-state questions).
3. Evidence-state gating (VERIFIED vs SOURCE_REPORTED vs PROPOSED vs UNVERIFIED).
4. Abstention when the corpus contains no empirical evidence for the requested claim.
5. Held-out queries and separately judged relevance/answerability for acceptance.

Before a persistent local runtime can be tested, either the GitHub code-search index must become available for this repository or the authorized Mac Remote allow-list must include the actual Task Hub mirror path. Do not change the allow-list without user authorization.

## 6. Evidence and limits

- VERIFIED: 17/17 source Blob SHA checks; BM25 run; 12-query result table and metrics; GitHub search-index flag false; 17 target-repository search probes returned zero.
- VERIFIED: Mac Remote device online and its current allow-list values.
- UNVERIFIED: Mac HQ mirror HEAD, local file index and working-tree state.
- PROPOSED: hybrid reranking, evidence gating and abstention.
- NOT IMPLEMENTED: persistent retrieval runtime, embedding/vector search, L6, automatic background indexing.
- This is not a blind benchmark, independent human evaluation or cross-domain retrieval acceptance.
- No source document, candidate branch, other Task, Project Sources, PRIVATE repository or production asset was modified.

## 7. Concurrent main updates preserved

During archive preparation, main advanced through four concurrent commits affecting only the JCH Task README, two notes, two snapshots and PROJECT_REGISTRY. These changes were re-read from current main and preserved. The shared repository index had four missing JCH paths and two stale Blob pointers; Stage55 reconciles them together with its own two new files. No JCH content was edited.
