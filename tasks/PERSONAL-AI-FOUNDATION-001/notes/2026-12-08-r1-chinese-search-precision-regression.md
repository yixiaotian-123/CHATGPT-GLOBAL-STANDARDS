# PERSONAL-AI-FOUNDATION-001｜R1 Chinese search precision regression

- Task ID: PERSONAL-AI-FOUNDATION-001
- Date: 2026-12-08
- Status: VERIFIED / REMOTE_READBACK_VERIFIED
- This public Task Hub note contains no private local paths, personal-context bodies or source content.

## Issue found
A live query for “商业短片故事” initially returned a people-story specialist source that matched only the generic final bigram “故事”. This was a false positive, not a valid commercial-story match.

## Fix
- Added a minimum-match threshold for longer contiguous Chinese lexical queries.
- Queries with at least three overlapping bigrams now require at least two distinct bigram matches.
- Added a regression test ensuring a source that matches only “故事” is excluded from the commercial short-film query.
- No embedding/vector DB or external dependency was introduced.

## Verification
- Standard-library unittest: 9/9 PASS.
- compileall: PASS.
- git diff --check: PASS.
- Private-path/common-token scan: CLEAN.
- The live “商业短片故事” query now returns only PAI-SRC-001/002/003 as metadata references; PAI-SRC-004 is excluded.
- Implementation branch latest commit: 23e559f1149ef9800f0f73a06a64f7bf41a5db16.
- Updated implementation files were fetched back from the remote branch; Blob SHAs verified.

## Limitation
This is a lexical precision fix, not semantic understanding. Broader query sets are still required to measure retrieval precision and recall.
