# HANDOFF｜PERSONAL-AI-FOUNDATION-001｜R41｜2026-12-08

## 1. Task identity

- Task ID: PERSONAL-AI-FOUNDATION-001
- ChatGPT Project: 个人AI上下文与创作资产基础系统
- Task name: 个人AI上下文与创作资产基础系统
- Goal: Build the complete user-controlled, local-first personal AI creation infrastructure. It must retain all six modules:
  1. Personal context and creative preferences.
  2. Personal film/media asset library.
  3. Professional knowledge and creative methods.
  4. Specialist Skill registry and routing.
  5. GPT, Codex, Antigravity and future authorized Agent access.
  6. Real creative-task validation.
- GPT: total architecture, professional judgment, routing and acceptance.
- Antigravity: local implementation and testing in the authorized workspace.
- Codex: engineering implementation or independent review only when specifically assigned.
- User: final approval for major decisions, permissions and external effects.
- Current branch: feat/personal-ai-foundation-001-2026-12-05.
- Branch HEAD after R39 creation: record from the write result; re-read the live branch ref before the next write.
- Branch remains DIVERGED from main. Do not merge, rebase, force-push, reset or rewrite history without a separate reviewed authorization.

## 2. Governance and source hierarchy

- Read current main governance: AGENTS.md, CHATGPT_HANDOFF_POLICY.md, PROJECTS.md, registry.json and authoritative PROJECT_REGISTRY.md.
- PROJECT_REGISTRY.md is the canonical manual register. At the last read it was version 1.4.84; its Task row still reports the old Project name/state. PROJECTS.md is a navigation/transition file; registry.json is a stale shadow registry and neither supersedes PROJECT_REGISTRY.md.
- Do not update main until the Project settings UI state is read back and the registry change is reviewed. Main was not modified in this stage.
- Current Task README has been updated on the feature branch; its latest Blob is 1fb5c1c793a054f2f04bc86782a689e15c766b86 before the R39 pointer update.
- R38 is the previous latest complete handoff. The file named R37 has an internal title displaying R32; preserve this mismatch as historical evidence. Do not rewrite R37. R39 supersedes R38 for current state.

## 3. Project Instructions and Sources

- OBSERVED_ONCE: the active Project chat context contains the six-module project instructions and Agent role boundaries.
- UNVERIFIED: the Project settings page has not been independently reopened to verify the saved Instructions text and cross-new-chat persistence.
- VERIFIED: 8 Project Sources are available and readable in this Project:
  1. PROJECT_CHARTER_ARCHITECTURE_V0.1.md
  2. AGENT_COLLABORATION_PROTOCOL_V0.1.md
  3. 个人上下文库.md
  4. 个人素材资产库_README.md
  5. 个人创作素材总库_README.md
  6. 专业知识来源登记规则_V0.1.md
  7. 专业知识来源登记表_V0.1.csv
  8. 资产索引.csv
- The source registry contains 5 records (PAI-SRC-001–005); the formal asset index is header-only, 0 asset records.
- Project Sources readability does not grant Antigravity/Codex filesystem access and does not prove Skills are callable.

## 4. Local data and protection

- Personal Context V0.2-R3: 437 lines, APPROVED / FROZEN; preserved with R2 and original historical draft.
- Asset library: formal asset index 0; candidate directory catalog 28 rows. Technical preview work exists for several VFX/character batches, but rights, visual review and formal indexing are distinct states.
- Professional sources:
  - PAI-SRC-001/002/003: full read; Task-owned COMMERCIAL-FILM-CONTENT-001 research; methods remain PROPOSED and cross-Task use is reference-only.
  - PAI-SRC-004: JT specialist source, partial review; cross-Task permission not verified.
  - PAI-SRC-005: third-party R6 Skill, partial review; author/source/license unverified; internal review only, do not install or redistribute.
- Keep incomplete brush/brushstroke downloads untouched until user confirms completion.
- VFX-011 remains SKIPPED_BY_USER.
- CB-04 and CB-04-BENCH-001 remain PAUSED_BY_USER.
- Do not copy specialist Task Skill bodies, client/brand/person data or private source materials into this Task.

## 5. Root directory reorganization — VERIFIED

- The user explicitly asked to organize the entire 吉他吉AI资料 root, not only the Triple Knife subfolder.
- Before: 49 top-level entries including hidden macOS metadata; after: 14 Finder-visible top-level entries.
- Reorganized 19 directories and 3 files into purpose-based groups. Directory device/inode identity was preserved across same-volume relocation.
- Removed only two exact duplicates after SHA-256 verification:
  - Duplicate root 三把刀文案知识库.zip; retained the archived original. SHA-256 c12680272f5c176e9cb5716232cc511032daa93e8a2f891e91bbe9f9f025927c.
  - Duplicate BaiduNetdisk DMG inside Skill提示词资料; retained one copy under software/tools. SHA-256 ffac1468e7a6a30787bce623ee10badd9d93695312e78896eb91b81954a0a107.
- 匠心Talk MD/TXT byte-identical pair remains in both formats for compatibility.
- Three paused brush directories remain at root and were not moved, merged, cleaned or further processed.
- New root README V0.2, directory overview V0.2, CSV directory catalog, pre-change snapshot, move/dedup readback report and dated backups were created.
- No whole-library hash scan was performed; directory classification is not a rights review.

## 6. Local project navigation

- Local project README now names the current Project and lists six modules. The old README is preserved in a dated backup.
- A six-module status/acceptance matrix V0.1 was created.
- A local execution note exists: tasks/05_来源与版本记录/2026-12-07_根目录整理与工作区准备记录.md (private local path; not published).

## 7. Antigravity workspace and first implementation work package

- A dedicated workspace was created under the user's authorized Desktop/HQ workspace area. Do not publish its private absolute path to the public Task Hub.
- Root AGENTS.md was copied from the Task branch bootstrap package (Blob ba9ad03012c0e6c45ef850a5a43432d36af63854), written and read back as 46 lines.
- Two symlinks point to the canonical local Task system directory and knowledge-source directory; no source content was copied.
- Workspace README and PAI-WP-001 execution brief were created and read back.
- Workspace and symlink targets are VERIFIED; Antigravity app loading is NOT_VERIFIED until the user opens this workspace and inspects the loaded rules.
- Codex access is NOT_VERIFIED and Codex is not assigned as writer.

### PAI-WP-001 — local metadata search and permission-routing MVP

- Status: READY_FOR_ANTIGRAVITY / NOT_STARTED.
- Owner: Antigravity sole writer; GPT read-only reviewer; Codex not active.
- Read-only inputs: 28-row asset candidate directory catalog; empty formal asset index; 5-record professional source registry.
- Deliver a standard-library-first CLI that searches metadata and returns Task owner, evidence, rights/license, cross-Task access, result status and matched fields.
- Required test queries: 商业短片故事 → PAI-SRC-001/002/003 as PROPOSED / REFERENCE_ONLY; 火焰 → VFX-003 as CANDIDATE_NOT_CALLABLE / RIGHTS_PENDING; R6 → PAI-SRC-005 as UNVERIFIED / internal-review-only.
- Must not edit source CSVs, read/copy raw media, install dependencies, create a database, call network APIs, claim semantic search or Skill auto-execution, or touch paused items.
- After implementation, GPT reviews code, tests, sample JSON and permission filtering before any next step.

## 8. Next priorities

1. User opens the dedicated workspace in Antigravity and verifies root AGENTS.md loading.
2. Antigravity executes PAI-WP-001 as the only writer; GPT independently reviews and accepts/rejects.
3. Based on the real POC, define the stable metadata contract and Skill Registry schema; register specialist Skills by reference only after owner, version, inputs/outputs, permissions and validation status are verified.
4. Test Codex read-only access separately; assign Codex only when engineering work or independent review requires it.
5. Select a user-authorized, non-paused real creative task for end-to-end validation. Do not resume CB-04 without explicit user reopening.
6. After Project Instructions UI readback, review and update main PROJECT_REGISTRY in a separate controlled governance change.

## 9. Evidence and limits

- VERIFIED: root directory reorganization, exact duplicate hashes, local README/matrix readback, workspace creation, AGENTS write/readback, symlink targets, 8 Project Sources readability, Task Hub note/README write/readback.
- OBSERVED_ONCE: project-specific Instructions visible in current chat context.
- UNVERIFIED: Project settings saved Instructions/cross-chat persistence, Antigravity rule loading, Codex connection, Skill runtime, semantic retrieval, real creative-task improvement.
- No public Task Hub private absolute paths, personal context body, customer files, original media or credentials were written.
- No main branch update, merge, rebase, force-push, history rewrite, production change or other-Task modification occurred.


## 10. R40 update — private implementation repository and R1 MVP (2026-12-08)

### Repository separation
- A dedicated PRIVATE implementation repository was created for software source, technical architecture, tests and release artifacts.
- The public CHATGPT-GLOBAL-STANDARDS Task Hub remains the non-sensitive governance/handoff register; it is not the application source repository.
- Private context bodies, customer/brand/person records, original media, local absolute paths, credentials and unverified third-party Skill bodies were excluded from the implementation repository.
- The implementation repository's first feature branch is `feat/system-foundation-v0.1`; initial commit `c023f99c08b2a73b6aa31f3b751737b939bac373`. Repository visibility and remote file readback were VERIFIED.

### Architecture
- Added proposed system architecture, domain model, security/permission model, Agent integration contract, build roadmap and ADR-0001.
- Architecture remains PROPOSED, not user-frozen.
- Preserve the six modules and the original four knowledge/access layers; add orchestration and policy/evaluation control capabilities.
- First runtime shape: local-first modular monolith, provider-neutral, no premature microservices or vector DB.

### R1 read-only metadata MVP
- Implemented a Python standard-library-first package and CLI.
- Read-only CSV adapters load 5 current knowledge-source records and 28 asset candidate directory records; formal asset index remains 0.
- Deterministic lexical search only; no semantic retrieval claim.
- Metadata-only deny-by-default policy; cross-Task sources only expose metadata when explicitly REFERENCE_ONLY or PERSONAL_INTERNAL_REVIEW_ONLY.
- Project/Task-scoped asset candidate metadata is hidden when access is not granted.
- Candidate assets cannot become formal/callable assets by being searchable.
- No source body or original media is opened, copied or modified.

### Verification
- Python compileall PASS.
- Standard-library unittest 8/8 PASS.
- Live query 商业短片故事 returns PAI-SRC-001/002/003/004 as metadata references only; method status remains PROPOSED.
- Live query 火焰 returns VFX-003 as CANDIDATE_NOT_CALLABLE; formal asset count 0.
- Live query R6 returns PAI-SRC-005 as INTERNAL_REVIEW_ONLY; provenance/author/license remain UNVERIFIED.
- Live query 匠仓 returns no visible records; two project-scoped matches denied without exposing metadata.
- git diff --check PASS; private-path/common-token scan CLEAN; working tree clean after push.

### Remaining work
- Personal Context read-only adapter with V0.2-R3 provenance/sensitivity rules.
- Harden Task/Project scope mapping across all 28 candidate records.
- Draft-only formal asset registration/approval workflow.
- SkillManifest schema/lifecycle and Task-owner reference routing.
- Read-only MCP adapter and independently tested Agent adapters.
- Task orchestration, evaluation and real creative-task baseline.
- Antigravity loading and Codex access remain unverified. GPT remains sole writer for the current implementation phase.

### Updated evidence labels
- VERIFIED: private repository created, branch pushed, remote readback; local R1 tests and live metadata smoke tests.
- PROPOSED: target architecture and later modules.
- UNVERIFIED: semantic retrieval, MCP/Agent runtime, Antigravity/Codex integration, real creative-task quality improvement.


## 11. R41 update — R1 lexical precision hardening (2026-12-08)

- A false positive was observed in the live query 商业短片故事: PAI-SRC-004 matched only the generic final bigram 故事.
- Added a minimum-match threshold for longer contiguous Chinese lexical queries; three-or-more bigram queries require at least two distinct matches.
- Added a regression test to exclude a source that matches only the generic “故事” bigram.
- Standard-library unittest now passes 9/9; compileall PASS; git diff --check PASS; private-path/common-token scan CLEAN.
- Live 商业短片故事 results are now PAI-SRC-001/002/003 only; PAI-SRC-004 is excluded.
- Implementation branch latest commit: `23e559f1149ef9800f0f73a06a64f7bf41a5db16`; remote code, test and Phase 1 status file readback verified.
- This is lexical precision hardening, not semantic retrieval. Broader query evaluation remains outstanding.
- Next priorities remain: full 28-record scope audit, V0.2-R3 read-only context adapter, draft-only asset registration, SkillManifest lifecycle, then read-only MCP and orchestration.
