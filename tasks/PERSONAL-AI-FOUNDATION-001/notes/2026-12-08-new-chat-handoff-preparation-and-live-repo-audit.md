# PERSONAL-AI-FOUNDATION-001｜New-chat handoff preparation and live repository audit

- Task ID: PERSONAL-AI-FOUNDATION-001
- Date: 2026-12-08
- Status: VERIFIED / REMOTE_READBACK_VERIFIED
- This note records only non-sensitive project state and GitHub references.

## User request
The user says the current conversation is nearing its context limit and asks for a first message to start a new chat, requiring the new chat to read the GitHub repositories and project materials before continuing the same Task. User also reports that the TinyFish wallet was topped up; this is SOURCE_REPORTED and the balance/tool availability was not independently verified. This does not imply Antigravity credits are restored.

## Live governance read
Read from CHATGPT-GLOBAL-STANDARDS main:
- AGENTS.md — Blob 685cc14dd54a9ccc0d05d812a0b9033b7c508db0
- CHATGPT_HANDOFF_POLICY.md — Blob c93f17fcf6820c5945ff710013af5ea2d4d5350e
- PROJECTS.md — Blob cf2aa1d2180f1dfa424ebdbc8c61b5595f459e0f
- PROJECT_REGISTRY.md — Blob c96383e1dd34454b418b4b36850c2fa70998d9b1; version 1.4.86, dated 2026-12-08; this remains the authoritative human-readable registry.
- registry.json — Blob b4bc19c4797d946a4bcbc6f50610a2daf7201ff0; shadow registry only, not canonical.

Governance requires new long-term chats to invoke GitHub explicitly, read current main governance, the task README, latest handoff and notes added after it; archive substantive turns as append-only Task notes; verify every write by readback. It forbids treating another channel's success as evidence for this channel.

## Task Hub live state
- Task branch: feat/personal-ai-foundation-001-2026-12-05.
- Task branch HEAD before this handoff update: 78d718371998b78286198024abb601db3da507d8.
- Current main HEAD observed: 300834157fb46de3bd1c653a9958032c1dc7b64a.
- Live compare main...Task branch: DIVERGED, 240 commits ahead / 190 behind; merge base dafcb23521143feb186fb81784a6a1ed033b4fab.
- Do not merge, rebase, force-push, reset or rewrite history.
- Latest pre-handoff cumulative snapshot: HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-08_R41.md; Blob c439ce72caa73d12b976098206cf8ab38103b73c.
- Latest pre-handoff Task README Blob: 75be357427da9fce36afc9bd7ce40b42f4018d7f.
- Two 2026-12-08 notes already present: private implementation repository/R1 MVP (Blob 657eaeaff1d69e7e2972c45f5a229d9cb2c1d90f); Chinese lexical precision regression (Blob 152d9a23f91536285377b19ef3a5129d9a223435).
- Task branch contains cumulative snapshots R01–R41 (with historical numbering/date variations) and many topic notes. Inventory the full Task tree; do not assume the latest handoff is a verbatim transcript.
- PROJECT_REGISTRY.md main still contains an older PERSONAL-AI-FOUNDATION-001 row pointing to R34 and old bootstrap states. It also reports the current Project as 全领域专家 and the target separate Project as pending. The Task feature-branch README/R41 is newer for task progress. Preserve and report this project-identity/status discrepancy; do not rewrite main registry or change Task ID without a reviewed update.

## Private implementation repository
- Repository: yixiaotian-123/personal-ai-foundation (PRIVATE).
- Development branch: feat/system-foundation-v0.1.
- Latest branch HEAD after the Phase 1 status correction: 203205973e6acf35c976410ba4a5099b14157c42.
- Prior code/test commit: 23e559f1149ef9800f0f73a06a64f7bf41a5db16.
- Live compare main...development branch before status correction: ahead 2 / behind 0; recheck after latest documentation commit.
- The repository tree was read. It contains README, AGENTS, environment template, ignore rules, pyproject, six architecture/roadmap/decision/implementation docs, Python package modules/adapters/policy/search/CLI, and unittest coverage. New chat must inventory and read every tracked file, not only README.
- R0 architecture remains PROPOSED.
- ADR-0001 modular monolith remains PROPOSED.
- R1 deterministic lexical metadata search MVP is implemented; it is not semantic search, not a complete agent and has no Skill auto-execution/MCP/orchestration/GUI/model API yet.
- 9/9 standard-library tests passed; compileall passed. Live source baseline: 5 knowledge sources, 28 asset-candidate directories, 0 formal asset records.
- Search query “商业短片故事” returns PAI-SRC-001/002/003 only after a false-positive regression fix; PAI-SRC-004 was excluded because it matched only generic “故事”.
- “火焰” returns VFX-003 as CANDIDATE_NOT_CALLABLE; “R6” returns PAI-SRC-005 as INTERNAL_REVIEW_ONLY; “匠仓” hides 2 project-scoped candidate matches.
- No source body or original media was opened or copied to GitHub.
- The Phase 1 status document previously said PRIVATE_REPOSITORY_COMMIT_PENDING despite the pushed branch. This was corrected via GitHub to COMMITTED_AND_PUSHED / REMOTE_READBACK_VERIFIED. Correction commit: 203205973e6acf35c976410ba4a5099b14157c42; new Blob SHA: 9d9c00142eeebeed0adcf73b15cc722320db931e. Readback verified. Local Mac clone may be one documentation commit behind; verify local HEAD/worktree before any pull/fast-forward.

## Current next priorities
1. Verify local workspace Git state and reconcile the one latest remote documentation commit without overwriting uncommitted work.
2. Audit Task/Project access mapping across all 28 candidate asset-directory records.
3. Build a read-only Personal Context V0.2-R3 adapter with provenance, sensitivity, validity and minimum-necessary retrieval rules; do not modify frozen source.
4. Design draft-only formal asset registration/approval; do not write canonical asset index.
5. Define SkillManifest and lifecycle; registration, installation, callability and effectiveness remain separate.
6. Add read-only MCP only after contracts and policy tests stabilize.
7. Then implement Task orchestration, Agent adapters and real creative-task validation.
8. Defer GUI; no need to build visual polish before the core is reliable.

## Agent and protection rules
- GPT is the sole writer for current development; one writer per batch.
- Antigravity is not a current dependency. User's intended sequence is to build and verify the core first, then open the stable workspace in Antigravity for execution, environment integration, deployment rehearsal and independent verification. Antigravity rule loading is still UNVERIFIED.
- Codex access is UNVERIFIED and not currently assigned.
- User reports TinyFish wallet recharge; availability/remaining balance not verified. Do not conflate this with Antigravity credits.
- Preserve six modules and full project scope. Do not reduce the project to a knowledge base or Skill collection.
- Preserve user data, original media, frozen Personal Context V0.2-R3, Task ownership, rights restrictions and all historical records.
- Do not resume paused brush/brushstroke download processing, CB-04, or VFX-011; VFX-011 remains SKIPPED_BY_USER.
- No source content, client/brand/person records, private absolute paths, credentials, tokens or unverified third-party Skill bodies in the public Task Hub or implementation repository.
