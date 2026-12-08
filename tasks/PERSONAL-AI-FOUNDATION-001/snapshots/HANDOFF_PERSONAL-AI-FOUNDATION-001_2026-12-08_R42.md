# HANDOFF｜PERSONAL-AI-FOUNDATION-001｜R42｜2026-12-08

- Task ID: PERSONAL-AI-FOUNDATION-001
- Project: 个人AI上下文与创作资产基础系统
- Task name: 个人AI上下文与创作资产基础系统
- Handoff purpose: fresh-chat takeover after the current conversation approached its context limit.
- Evidence discipline: use VERIFIED / SOURCE_REPORTED / OBSERVED_ONCE / INFERRED / PROPOSED / UNVERIFIED / BLOCKED.
- This is a cumulative handoff. Preserve R01–R41 and all historical notes; do not overwrite them.
- The Task Hub stores non-sensitive governance, decisions and handoffs only. It is not a verbatim transcript archive.

## 1. Final goal and scope

Build a user-controlled, local-first personal AI creative infrastructure. It must understand creative tasks, recognize professional problems, retrieve trustworthy and permission-appropriate knowledge/context/assets, select and coordinate specialist capabilities, support authorized Agents, and improve real work through measurable validation.

The project has six permanent top-level modules:
1. Personal context and creative preferences.
2. Personal film/media creative asset library.
3. Professional knowledge and creative methods.
4. Specialist Skill registry and routing.
5. GPT, Codex, Antigravity and future authorized Agent access.
6. Real creative-task validation.

Do not reduce this Task to a knowledge base, asset catalog, Skill collection, prompt library or single development feature. It is separate from professional Tasks such as AIVP-AGENT-001, COMMERCIAL-FILM-CONTENT-001, IP-CONTENT-SYSTEM-001 and JT tasks. It references their Skills/contracts; it does not copy or take over their bodies or client materials.

## 2. User's latest direction and working mode

- The user says the current chat is nearly full and requests a new chat that reads the GitHub repositories/materials and continues this exact Task.
- The user reports the TinyFish wallet has been topped up. This is SOURCE_REPORTED; current balance/tool availability was not independently verified. This does not imply Antigravity credits are restored.
- The user wants the core system built and tested first, then taken into Antigravity for execution, environment integration and deployment/acceptance work.
- Antigravity is not a current development prerequisite. GPT is the sole writer in the current implementation phase. Codex is not assigned.
- The user values real deliverables, small verifiable steps, independent expert judgment, low repetition and no false completion claims.
- Build the reliable domain, retrieval, policy and Skill-routing core before GUI polish.

## 3. Global governance read and precedence

Current main governance files were directly read:
- `AGENTS.md`, Blob `685cc14dd54a9ccc0d05d812a0b9033b7c508db0`.
- `CHATGPT_HANDOFF_POLICY.md`, Blob `c93f17fcf6820c5945ff710013af5ea2d4d5350e`.
- `PROJECTS.md`, Blob `cf2aa1d2180f1dfa424ebdbc8c61b5595f459e0f`.
- `PROJECT_REGISTRY.md`, Blob `c96383e1dd34454b418b4b36850c2fa70998d9b1`, version 1.4.86, updated 2026-12-08; it remains the authoritative human-readable registry.
- `registry.json`, Blob `b4bc19c4797d946a4bcbc6f50610a2daf7201ff0`, is a shadow registry, not canonical.

Important governance requirements:
- At every new long-term chat, explicitly invoke GitHub and read current main governance, authoritative registry, Task README, latest handoff and notes added after that handoff.
- Archive substantive turns as append-only Task notes and read back every write.
- Preserve Task isolation, evidence labels, source provenance, single-writer ownership and channel separation.
- Do not claim Project Sources, local Mac, GitHub, Codex or Antigravity success based on another channel's evidence.
- Never claim all historical ChatGPT messages were read merely because Task Hub notes were read. The Task Hub stores curated records, not full transcripts.

## 4. Registry discrepancy requiring preservation

The live main `PROJECT_REGISTRY.md` v1.4.86 still has an older Task row pointing to R34 and older bootstrap states. It reports the current ChatGPT Project as “全领域专家” and the intended separate Project as pending. The current Task branch README/R41 is newer for Task progress and labels the Project “个人AI上下文与创作资产基础系统”.

Do not change the stable Task ID. Do not silently rewrite main registry, rename projects or resolve the Project identity conflict by guessing. The new chat should report this discrepancy and continue the stable Task by Task ID unless Project settings verification is essential.

## 5. Task Hub repository and branch state

- Repository: `yixiaotian-123/CHATGPT-GLOBAL-STANDARDS` (PUBLIC; non-sensitive governance and handoffs only).
- Active Task branch: `feat/personal-ai-foundation-001-2026-12-05`.
- Current main HEAD at last check: `300834157fb46de3bd1c653a9958032c1dc7b64a`.
- Current Task branch HEAD before R42 creation: `ff6caa3e22f325e7aa4deda22c39ba4471cf8ad2`.
- Live compare: DIVERGED, 241 ahead / 190 behind; merge base `dafcb23521143feb186fb81784a6a1ed033b4fab`.
- Do not merge, rebase, force-push, reset, clean or rewrite history.
- Latest prior cumulative snapshot: R41, Blob `c439ce72caa73d12b976098206cf8ab38103b73c`.
- Latest notes before this snapshot:
  - `notes/2026-12-08-private-implementation-repository-and-r1-mvp.md`, Blob `657eaeaff1d69e7e2972c45f5a229d9cb2c1d90f`.
  - `notes/2026-12-08-r1-chinese-search-precision-regression.md`, Blob `152d9a23f91536285377b19ef3a5129d9a223435`.
  - `notes/2026-12-08-new-chat-handoff-preparation-and-live-repo-audit.md`, Blob `05ef0426984502a7d29347367dd53e2d88a72d85`.
- The Task branch contains many historical snapshots (R01–R41, with date/numbering variations), extensive Task notes and project-bootstrap documents. Inventory the complete tree. Read the latest cumulative handoff and all later notes first; then read the earlier decision-bearing notes and historical handoffs needed to understand unresolved work. Do not claim to have read every old record unless actually done.

## 6. Private implementation repository and exact current state

- Repository: `yixiaotian-123/personal-ai-foundation` (PRIVATE).
- Development branch: `feat/system-foundation-v0.1`.
- Latest branch HEAD after status correction: `203205973e6acf35c976410ba4a5099b14157c42`.
- Code/test commit before documentation status correction: `23e559f1149ef9800f0f73a06a64f7bf41a5db16`.
- Live compare main...development branch: AHEAD 3 / BEHIND 0; merge base `336a9c6ddf85e623330869e1a3a2c23361ec7ecb`.
- Repository is PRIVATE and push access was verified.
- The complete remote tree was inventoried (22 tracked files): README, AGENTS, .env.example, .gitignore, pyproject, architecture/roadmap/decision/implementation docs, package models, CSV adapters, CLI, policy engine, lexical search engine and unittest suite.
- New chat must read every tracked file and inspect the full diff/history before changing code.
- The local Mac clone may be one documentation commit behind the remote branch because the Phase 1 status correction was made through GitHub Connector. Verify local HEAD, origin HEAD and worktree first. If clean and behind only by the known documentation commit, a fast-forward may be considered; if uncommitted work exists, preserve it and stop. Never reset/clean.

## 7. Architecture and design status

- R0 architecture baseline is PROPOSED, not frozen or fully user-accepted.
- Architecture preserves the original four knowledge/access layers and adds Task Orchestrator plus Policy & Evaluation.
- Initial runtime decision ADR-0001 is PROPOSED: local-first modular monolith with adapter boundaries; no premature microservices.
- Domain entities include TaskEnvelope, ContextRecord, AssetRecord, KnowledgeSource, SkillManifest, AgentAdapter, PolicyDecision, ExecutionRun and EvaluationCase.
- Permissions are deny-by-default; owner, sensitivity, provenance, rights, allowed use and approval must be checked before retrieval and execution.
- Specialist Task content remains owned by its Task. Use reference contracts, not copied bodies.
- No default cloud upload of personal context or original media. No autonomous publishing, purchasing, sharing, deletion or production changes.
- No semantic retrieval, vector database, GUI or model API should be added merely for fashion; evaluate against representative real queries and measurable improvement.

## 8. R1 implementation and verification

R1 is a real but deliberately limited local metadata-search MVP:
- Python standard-library-first package and CLI.
- Read-only CSV adapters for the current knowledge source registry and asset candidate directory catalog.
- Deterministic lexical search with overlapping Chinese bigrams and a minimum-match threshold.
- Metadata-only policy decisions, deny-by-default ownership checks, and hiding Task/Project-scoped candidate metadata when access is not granted.
- Candidate assets cannot become formal or callable assets merely because they are searchable.
- No source body or original media is opened, copied or modified.
- No Skill runtime, MCP, orchestration, GUI or model API exists yet.

Live source baseline:
- 5 knowledge-source records.
- 28 asset candidate directory records.
- 0 formal asset records.

Verification:
- Python compileall PASS.
- Standard-library unittest 9/9 PASS.
- Live “商业短片故事” query returns PAI-SRC-001/002/003 as metadata references only; PAI-SRC-004 was excluded after a false-positive regression fix.
- “火焰” returns VFX-003 as CANDIDATE_NOT_CALLABLE.
- “R6” returns PAI-SRC-005 as INTERNAL_REVIEW_ONLY; author/source/license remain UNVERIFIED.
- “匠仓” exposes no visible asset records and reports 2 denied project-scoped matches.
- `git diff --check` PASS; private-path/common-token scan CLEAN in the previous local validation.
- Phase 1 status document had a stale “PRIVATE_REPOSITORY_COMMIT_PENDING” label despite remote push. It was corrected to COMMITTED_AND_PUSHED / REMOTE_READBACK_VERIFIED. Correction commit `203205973e6acf35c976410ba4a5099b14157c42`; Blob `9d9c00142eeebeed0adcf73b15cc722320db931e`; remote readback VERIFIED.

Limitations: lexical only, not semantic; current CLI reads CSV directly; no persistent index/database; synthetic unit fixtures plus limited live smoke tests; no real creative task has yet demonstrated quality improvement.

## 9. Existing source data and restrictions

- Personal Context V0.2-R3 is reported APPROVED / FROZEN and contains 437 lines; verify the local canonical file and do not modify it.
- Formal asset index remains header-only (0 assets); 28-row directory-level candidate catalog is not a formal asset registry.
- PAI-SRC-001/002/003 belong to COMMERCIAL-FILM-CONTENT-001; reference-only metadata, method status PROPOSED, no body copy.
- PAI-SRC-004 is a JT specialist source; permission for cross-Task content is not verified. Do not assume access.
- PAI-SRC-005 is a third-party R6 Skill; author/source/license UNVERIFIED, internal review only. Do not install, redistribute or adopt wholesale.
- RIGHTS_PENDING assets are not commercially cleared and remain non-callable.
- Project/Task-specific assets are denied unless explicit scope permits them.
- Preserve incomplete brush/brushstroke downloads untouched until user confirms completion.
- VFX-011 remains SKIPPED_BY_USER; do not resume.
- CB-04 and CB-04-BENCH-001 remain PAUSED_BY_USER.
- Original assets must not be moved, renamed, overwritten, deleted, batch-deduplicated or modified without explicit authorization.

## 10. Local workspace and Agent roles

- Local workspace exists under the user's Desktop/HQ project workspace; it has its own root `AGENTS.md`, README and `PAI-WP-001` work package. Re-read them through the authorized Mac Remote tool if available.
- The workspace references canonical local source directories via links; do not copy the full private source library into GitHub.
- GPT is the current sole writer for implementation and local verification.
- Antigravity is intended for a later phase: open the stable workspace, verify AGENTS loading and filesystem scope, execute/integrate/deploy the core and perform independent tests. Rule loading remains UNVERIFIED.
- Codex workspace access remains UNVERIFIED and it is not assigned.
- Keep each tool channel separate. TinyFish wallet recharge is user-reported only; Antigravity credits are a separate matter.

## 11. Next execution priorities

1. Start by verifying local Mac workspace, local Git HEAD/worktree and remote branch. Reconcile the known documentation-only commit safely.
2. Audit Task/Project scope classification across all 28 asset candidate rows; fix false allows/denials with focused tests.
3. Implement a read-only Personal Context V0.2-R3 adapter with provenance, sensitivity, validity, version and minimum-necessary retrieval controls. Never modify the frozen source.
4. Design a draft-only formal asset registration/approval workflow; do not write the canonical asset index.
5. Define SkillManifest and lifecycle, distinguishing registration, installation, callability and proven effectiveness.
6. Add read-only MCP only after policy/domain contracts stabilize.
7. Then implement Task understanding, execution plans, orchestration, checkpoints, failure recovery and Agent adapters.
8. Validate with one challenging, authorized real creative task and a baseline; only then claim system quality.
9. Antigravity execution/deployment follows a stable release candidate, not before.
10. Keep GUI deferred until core workflow has proven value.

## 12. Fresh-chat takeover instructions

The first response in the new chat must not be a generic acknowledgement. It must:

1. Explicitly invoke the connected GitHub tool/app by name.
2. Read current main `AGENTS.md`, `CHATGPT_HANDOFF_POLICY.md`, `PROJECTS.md`, `PROJECT_REGISTRY.md` and `registry.json`.
3. Read the Task README and this R42 handoff, then inspect all notes added after the prior R41 handoff.
4. Inventory and read all files in the private implementation repository branch `feat/system-foundation-v0.1`; verify current HEAD and compare it with main.
5. Inventory the Task branch snapshots, notes and project-bootstrap folder. Read earlier source/decision records needed for the current next step; track which records were actually read.
6. If Mac Remote is available, read the local workspace `AGENTS.md`, README, PAI-WP-001, project README and actual local Git status/HEAD. Do not infer local state from GitHub.
7. Identify and explain the stale main Project Registry row and any other conflicts. Use latest direct evidence for Task progress while preserving historical records.
8. Present a concise takeover report with VERIFIED, SOURCE_REPORTED, PROPOSED, UNVERIFIED and BLOCKED items.
9. Continue the current engineering mainline, not restart architecture design. First perform the local/remote status reconciliation and the 28-record access-scope audit.
10. Do not ask the user to repeat information already present in the repositories or local source files. Ask only one focused question if a decision genuinely blocks progress.

The Task Hub is not a full raw chat transcript. Never claim to have read every historical chat message. Use the curated handoffs, notes, source files, implementation code and tests as the durable record.
