## 1.36.0 — 2026-11-25 (proposed; Task Hub Stage40 navigation reconciliation)

### Added
- Stage40: independent fresh-chat dynamic takeover, post-merge Mac AUTO-MIRROR baseline check, and Project Sources stale-version audit.
- R37 handoff snapshot and R37 new-chat package.

### Corrected
- Reconciled the root README, Task README, SYNC_ARCHITECTURE, canonical PROJECT_REGISTRY and shadow registry.json with the PR #1 / Stage39 post-merge state.
- Updated Task Hub navigation pointers to R37 / Stage40 / R37 package in the Stage40 change set; retained R36 and Stage39 as immutable history.
- Corrected the Mac mirror path and distinguished manual kickstart pickup from the still-unverified natural 900-second post-merge cycle.

### Verification
- Stage40 base main HEAD: `d3a28bf6641e9ab0cbff5a414413e8785a4df74e`; base tree: `a4d502f1a6f9f5e700a3255b2501a55e82fdf8f3`.
- Current independent chat directly read the four governance entry files, dynamically discovered and read R36 / Stage39 / R36 package, and checked the live PR #1 merge state.
- Mac AUTO-MIRROR local HEAD and origin/main both matched the Stage40 base main SHA; worktree clean.
- Project Sources list contained 23 files. Sources Registry 1.4.0, README and CHANGELOG differed from main; latest R36 / Stage39 / R36 package were absent. Only the three navigation-file text comparisons were performed; no full 23-file Blob-SHA audit was claimed.
- No Project Sources management UI write was available; no upload or deployment is claimed.

### Remaining
- Review and merge this Stage40 correction branch before treating R37 pointers as main.
- Replace the three Project Sources navigation files, add R37 / Stage40 / R37 package, then read back and verify all 26 source files against the exact merged main Tree.
- Observe a natural 900-second LaunchAgent pickup of a post-merge main commit.
- Full-account ChatGPT UI background capture remains NOT IMPLEMENTED.

### Protection
- GLOBAL_STANDARDS.md remains frozen and unchanged.
- R01–R36, Stage01–Stage39, preservation branches and all other Task records remain untouched.
- No Mac HQ archive, n8n asset, production data, Codex global approval policy or credential was changed.

## 1.35.0 — 2026-11-25 (main; PR #1 merged)

### Merged
- PR #1 merged to main with ordinary merge commit `31aabd9f684ed21fecdf5fedf29017141d8dd2f5`.
- Final PR scope: 29 files; no AI-AUTO-EDIT-V2-001 handoff files included.
- Preserved the original PR head on `preserve/pr1-original-head-2026-11-25`.
- Preserved AI-AUTO-EDIT-V2-001 R02/R03 and Stage02/Stage03 on `preserve/AI-AUTO-EDIT-V2-001-handoffs-2026-11-25`; original Blob SHAs retained.

### Verification
- PR state read back as CLOSED / MERGED; main ref equals merge commit.
- Main Task README, PROJECT_REGISTRY and Stage39 were read back.
- Mac AUTO-MIRROR LaunchAgent kickstart fetched the new main commit; local HEAD equals origin/main; worktree clean; last exit code 0.
- No CI checks or workflow runs were reported before merge; do not describe CI as passing.
- Natural 900-second scheduled pickup of this merge remains pending observation.
- Project Sources and independent fresh-chat acceptance remain pending.
- Full-account ChatGPT UI background capture remains NOT IMPLEMENTED.

### Protection
- No other Task records were deleted or overwritten.
- No preservation branch deleted; no force-push, reset or clean performed.
- n8n assets, production data and Codex global approval policy unchanged.

## 1.34.0 — 2026-11-25 (feature branch; main baseline reconciled)

### Reconciled
- Merged current main into the Task Hub review branch without rewriting branch history.
- Preserved main R33 / Stage34 as historical baseline and R36 / Stage37 as current Task Hub working-branch handoff.
- Reconciled PROJECT_REGISTRY and README pointers; PROJECT_REGISTRY remains canonical and registry.json remains shadow-only.
- Preserved all main-branch archives and feature-branch Task Hub / AI auto-edit records.
- Repaired LaunchAgent mirror isolation: preserved the previous clone and its untracked other-Task original media; created a separate clean AUTO-MIRROR clone and redirected the sync script. The prior script is preserved byte-for-byte as a backup.
- Configured HTTP/1.1 for the clean mirror after intermittent HTTP/2/network failures; the updated LaunchAgent kickstart completed with exit code 0.
- PR #1 reconciled head: cca6247cd63d863c10487aa3e7b643d9e1962465; OPEN/DRAFT/CLEAN/MERGEABLE; zero CI checks and zero reviews remain.

### Verification
- Original PR base: 6a25c2393b7ee864549689cb77b653c6a91061b8.
- Exactly three content conflicts: CHANGELOG.md, PROJECT_REGISTRY.md and README.md; resolved by preserving feature current pointers and main historical baseline.
- PR #1 remains unmerged; live checks, mergeability and explicit approval remain required.

### Protection
- No force-push, reset, clean, branch deletion or main-branch write.
- No changes to n8n assets, production data or Codex global approval policy.

## 1.33.0 — 2026-11-25 (feature branch; not merged)

### Corrected
- Relabeled older R28, R34 and R35 README sections as historical pointers so only R36 / Stage37 is presented as current.
- Clarified that Task-specific folders govern newly created records; historical/canonical records remain at their existing paths until a separate reviewed migration.
- Reconciled SYNC_ARCHITECTURE.md with Stage35–Stage37 evidence: dirty guard exit16, disposable bare-repository divergence simulation exit19, and explicit remaining end-to-end tests.
- Normalized PROJECT_INHERITANCE_INSTRUCTION.md trailing newline.

### Added
- Stage37 PR review and governance reconciliation record.
- R36 handoff snapshot and R36 new-chat package.
- Updated repository and Task navigation pointers to R36 / Stage37.

### Verification
- Four governance/architecture files read back with exact content equality.
- JSON Schema Draft 2020-12 smoke tests passed: valid payload accepted; nested unknown evidence/privacy fields, invalid Blob SHA, full-transcript flag and unchecked-secrets flag rejected.
- PR #1 review baseline: 56 commits, 25 changed files, zero reported CI checks, zero reviews and zero inline review threads. Zero checks is not a passing CI result.
- PR remains DRAFT / OPEN / NOT MERGED; live head/checks must be read before subsequent action.
- No merge, main update or post-merge scheduled pickup was performed.

### Protection
- No other Task, historical snapshot, n8n asset, production data, Codex global approval policy or curated HQ archive modified.
- No destructive Git operations or branch deletion.

## 1.32.0 — 2026-11-25 (feature branch; not merged)

### Added
- Stage36 branch review record, R35 handoff snapshot and complete R35 new-chat package.
- Updated Task and repository navigation to R35 / Stage36.
