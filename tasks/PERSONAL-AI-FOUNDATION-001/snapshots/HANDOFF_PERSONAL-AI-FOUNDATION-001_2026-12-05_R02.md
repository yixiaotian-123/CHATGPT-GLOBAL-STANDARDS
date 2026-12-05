# HANDOFF｜PERSONAL-AI-FOUNDATION-001｜R02｜2026-12-05

## 1. Task identity
- **Task ID:** PERSONAL-AI-FOUNDATION-001
- **ChatGPT Project:** 全领域专家
- **Task name:** 个人AI上下文与创作资产基础系统
- **Originating chat title:** NOT PROVIDED
- **Current stage:** STAGE_0_ARCHITECTURE_AND_TASK_BOUNDARY_COMPLETE
- **Status:** ARCHITECTURE_V0.1_CREATED / LOCAL_SCAFFOLD_VERIFIED / TASK_HUB_FEATURE_BRANCH_READBACK_VERIFIED / NOT_MERGED_TO_MAIN
- **Last verified:** 2026-12-05
- **Task Hub:** yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- **Working branch:** feat/personal-ai-foundation-001-2026-12-05
- **Branch base main commit:** 3a6c70c0644df3448e7e296b59195be5bca64832
- **Latest known branch commit before this snapshot:** 0225a196853b50971c9c8d2abb9dd1beb6c713b5

## 2. Background and final goal
The user asked how the “local context” and personal asset library shown in a video are built. The discussion established that personal context is not itself a writing or creative capability; professional methods are supplied by specialist Skills. The user agreed to an architecture in which the personal foundation is independent from GPT-Codex Workbench and is called by the Workbench through interfaces.

Final goal: build a local-first, user-controlled, cross-Agent foundation providing:
1. Personal Context Library.
2. Personal Asset Library.
3. A Skill registry/router whose metadata is central but whose Skill bodies remain owned by their domain Tasks.
4. Separate Agent access adapters and permissions.

## 3. Architecture and boundaries
### Four logical layers
- **Personal Context:** stable personal background, professional experience, interests, aesthetics, goals and collaboration preferences; source/date/evidence status retained.
- **Personal Assets:** searchable metadata catalog for reusable assets; original file, source path, provenance and usage rights remain authoritative.
- **Skill Registry & Routing:** Task ownership, supported scope, trigger, input/output contract, version and validation status; no duplication of Skill bodies.
- **Agent Access:** separately configured and verified access for ChatGPT, Codex and other Agents.

### Strict Task separation
- GPT-CODEX-WORKBENCH-001 remains a separate execution/orchestration workbench; it calls this foundation through interfaces and does not own its sole source of truth.
- AIVP-AGENT-001, IP-CONTENT-SYSTEM-001, COMMERCIAL-FILM-CONTENT-001 and other specialist Tasks retain their professional knowledge and Skill ownership.
- The Wild Horse personal-IP dossier in IP-CONTENT-SYSTEM-001 remains in its original Task. There is no evidence that the dossier subject is the same as this Task's personal-context subject; do not import it.
- Client, brand and project information remains in its owning Task.
- Original assets must not be moved, renamed, overwritten or shared merely because they are indexed.
- Local files, GitHub, Project Sources, Remote and Agent connectors are separate access/sync channels.
- No model training, background capture, universal Agent access or automatic synchronization is claimed.

## 4. Work completed and verified
- **VERIFIED:** Current main governance and canonical Task registry were read in this execution.
- **VERIFIED:** No existing canonical Task entry for this Task or an equivalent cross-Agent personal context/asset foundation was found.
- **VERIFIED:** GPT-CODEX-WORKBENCH-001 is only a provisional candidate in shadow navigation and is not the owner of this Task.
- **VERIFIED:** The Wild Horse personal-IP dossier belongs to IP-CONTENT-SYSTEM-001; its profile-collection scope was already confirmed complete. It is not imported.
- **VERIFIED:** Old branch feat/ai-task-hub-bootstrap-2026-11-25 is DIVERGED from current main (13 ahead / 1179 behind); it was not used.
- **VERIFIED:** New branch feat/personal-ai-foundation-001-2026-12-05 was created from current main HEAD 3a6c70c0644df3448e7e296b59195be5bca64832.
- **VERIFIED:** Local directory scaffold created and listed. Seven module folders exist.
- **VERIFIED:** Local README and architecture document were fully read back; the local verification note was written.
- **VERIFIED:** GitHub Task README, initial architecture note, verification note, R01 handoff and canonical registry were fetched from the Task-specific branch. Task ID and paths matched.
- **VERIFIED:** Registry update on this branch was read back with exact content match; registry version 1.4.67; Blob SHA b275d99074c6374be7045b5269b1be4d6b09dc18; commit ada76fd32a572788f686fb8f6d3746ead23f41df.
- **VERIFIED:** Verification note Blob SHA ad80391e9411279384261f6938527b2fa58503dd; create commit 0225a196853b50971c9c8d2abb9dd1beb6c713b5.
- **NOT DONE:** Merge to main, Project Sources deployment, personal context approval, asset index, Skill router, Agent adapter and real-task validation.

## 5. Key file paths
### PUBLIC Task Hub (non-sensitive metadata only)
- Task README: tasks/PERSONAL-AI-FOUNDATION-001/README.md
- Architecture decision: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-architecture-and-task-boundary.md
- Local scaffold verification: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-local-scaffold-and-github-readback-verification.md
- Previous handoff R01: tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R01.md
- This handoff R02: tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R02.md
- Canonical registry: PROJECT_REGISTRY.md (v1.4.67 on this feature branch)
- Branch: feat/personal-ai-foundation-001-2026-12-05
- Exact local root path is held only in the private local README, not in this public Task Hub.

## 6. Current progress
- Stage 0 task identity and architecture: COMPLETE for this iteration.
- Local folder structure and two local documents: CREATED and READ-BACK VERIFIED.
- Task Hub Task README, notes, snapshots and canonical registry: written on feature branch and fetched back.
- User Personal Context V0.2-R1: DRAFT / NOT APPROVED / NOT SAVED AS CANONICAL.
- Asset index: NOT BUILT.
- Skill registry/router implementation: NOT BUILT.
- Agent adapters: NOT BUILT.
- Cross-Agent read/write and permission tests: NOT RUN.
- Real task A/B validation: NOT RUN.

## 7. Outstanding work
1. Update Task README and registry pointers to this R02 snapshot and verification note.
2. User review and approval of Personal Context V0.2-R1; only then save the private canonical file.
3. Pilot asset indexing on a small, non-sensitive, reusable sample; do not scan the entire drive or move originals.
4. Register existing specialist Skills and define minimum routing metadata.
5. Test ChatGPT and Codex access independently.
6. Run one real creative task through context retrieval, Skill routing, asset retrieval and output review; compare against a baseline.

## 8. Protection requirements
- Preserve all existing Tasks, files, branches, Skills, original assets and user work.
- Do not overwrite or import the Wild Horse profile from IP-CONTENT-SYSTEM-001.
- Do not merge/rebase/force-push the stale Task Hub bootstrap branch.
- Do not write personal or sensitive profile details into the PUBLIC Task Hub.
- Do not move, rename, delete or rewrite original assets.
- Do not modify GPT-CODEX-WORKBENCH-001 or specialist Skill implementations as part of this Task bootstrap.
- Do not claim Project Sources deployment, universal Agent access, automatic sync or model training.

## 9. New-chat takeover instructions
Continue Task ID PERSONAL-AI-FOUNDATION-001 in ChatGPT Project 全领域专家. Read the current Task README, latest note and latest snapshot from the live Task Hub branch; verify branch, file paths and Blob SHAs. Read the private local README, architecture document and verification note from the user's local root. Preserve the independent boundaries with GPT-CODEX-WORKBENCH-001, AIVP-AGENT-001, IP-CONTENT-SYSTEM-001 and COMMERCIAL-FILM-CONTENT-001. Do not import the Wild Horse personal-IP dossier. The next user-facing step is to review Personal Context V0.2-R1; do not write it as canonical until approved. After approval, continue with a small asset-index pilot. Do not claim any Agent is connected until its actual read and permission tests pass.
