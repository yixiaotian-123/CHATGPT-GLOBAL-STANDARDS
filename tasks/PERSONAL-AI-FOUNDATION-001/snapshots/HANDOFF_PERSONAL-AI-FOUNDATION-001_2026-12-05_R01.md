# HANDOFF｜PERSONAL-AI-FOUNDATION-001｜R01｜2026-12-05

## 1. Task identity
- **Task ID:** PERSONAL-AI-FOUNDATION-001
- **ChatGPT Project:** 全领域专家
- **Task name:** 个人AI上下文与创作资产基础系统
- **Originating chat title:** NOT PROVIDED
- **Current stage:** STAGE_0_ARCHITECTURE_AND_TASK_BOUNDARY
- **Status:** ARCHITECTURE_V0.1_CREATED / LOCAL_SCAFFOLD_CREATED / TASK_REGISTERED_ON_FEATURE_BRANCH / NOT_MERGED_TO_MAIN
- **Last verified:** 2026-12-05
- **Task Hub:** yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- **Working branch:** feat/personal-ai-foundation-001-2026-12-05
- **Branch base main commit:** 3a6c70c0644df3448e7e296b59195be5bca64832
- **Latest known commit before this snapshot:** ada76fd32a572788f686fb8f6d3746ead23f41df

## 2. Background and final goal
The user asked how the “local context” and personal asset library shown in a video are built. The work clarified that personal context is not itself a writing/creative capability; specialist Skills define professional methods. The user agreed to keep the personal foundation independent from GPT-Codex Workbench while allowing the Workbench to call it through interfaces.

Final goal: build a local-first, user-controlled, cross-Agent foundation providing (1) a Personal Context Library, (2) a Personal Asset Library, (3) a registry/router for specialist Skills whose content remains owned by their domain Tasks, and (4) separate Agent access adapters and permissions.

## 3. Architecture and boundaries decided
1. **Personal Context Library:** stable personal background, professional experience, interests, aesthetics, goals and collaboration preferences; claims carry source/date/evidence status.
2. **Personal Asset Library:** metadata catalog and retrieval entry for reusable assets; preserve originals, source paths, provenance and usage permissions.
3. **Skill Registry & Routing:** list specialist Skills, owning Task, scope, trigger, inputs/outputs, version and validation state; do not duplicate Skill bodies.
4. **Agent Access:** separate access adapters and permission boundaries for ChatGPT, Codex and other Agents; verify each independently.

### Strict task boundaries
- GPT-CODEX-WORKBENCH-001 remains an independent execution/orchestration workbench. It calls this foundation through interfaces and does not become its sole source of truth.
- AIVP-AGENT-001, IP-CONTENT-SYSTEM-001, COMMERCIAL-FILM-CONTENT-001 and other domain Tasks retain ownership of their professional knowledge and Skill content.
- The Wild Horse personal-IP profile in IP-CONTENT-SYSTEM-001 remains in that Task. There is no evidence that its subject is the same as the current Personal Context Library subject; do not import it automatically.
- Client, brand and project materials remain owned by their existing Tasks; no cross-Task mixing without authorization.
- Original assets must not be moved, renamed, overwritten or shared merely because they are indexed.
- Local files, GitHub, Project Sources, Remote and other Agent connectors are separate channels; no automatic synchronization or universal Agent access is assumed.

## 4. Completed work and evidence
- **VERIFIED:** Read current main governance and registry files for this execution, including GLOBAL_STANDARDS.md, AGENTS.md, CHATGPT_HANDOFF_POLICY.md, PROJECT_REGISTRY.md, PROJECTS.md, registry.json and relevant README/CHANGELOG content.
- **VERIFIED:** No existing canonical Task ID or task entry for PERSONAL-AI-FOUNDATION-001 or an equivalent cross-Agent personal context/asset foundation was found.
- **VERIFIED:** GPT-CODEX-WORKBENCH-001 appears only as a provisional candidate in the shadow navigation; it is not the owner of this new foundation.
- **VERIFIED:** IP-CONTENT-SYSTEM-001’s existing Wild Horse profile is a project-specific personal-IP dossier with a user-confirmed completed scope; it is not automatically reusable as this Task’s personal profile.
- **VERIFIED:** Existing branch feat/ai-task-hub-bootstrap-2026-11-25 is DIVERGED from current main (13 ahead / 1179 behind); it was not used.
- **VERIFIED:** New Task branch feat/personal-ai-foundation-001-2026-12-05 was created from the current main commit listed above.
- **VERIFIED:** Local directory scaffold and two local documents were created: README.md and 00_系统治理/总体架构与任务边界_V0.1.md. Local read-back is still pending at snapshot creation.
- **VERIFIED:** Task README, architecture note and registry entry have been written to the Task-specific feature branch. Registry write was read back with exact content match; new Blob SHA: b275d99074c6374be7045b5269b1be4d6b09dc18; registry commit: ada76fd32a572788f686fb8f6d3746ead23f41df.
- **UNVERIFIED:** Local file content read-back and complete directory listing.
- **NOT DONE:** Personal Context V0.2-R1 approval and canonical private save; asset index; Skill registry/router implementation; Agent adapters; Project Sources deployment; real-task validation.

## 5. Relevant paths and versions
### Public Task Hub (non-sensitive metadata only)
- Task README: tasks/PERSONAL-AI-FOUNDATION-001/README.md
- Architecture decision note: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-architecture-and-task-boundary.md
- This handoff: tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R01.md
- Canonical registry: PROJECT_REGISTRY.md, version 1.4.67 on this feature branch
- Feature branch: feat/personal-ai-foundation-001-2026-12-05
- Registry update commit: ada76fd32a572788f686fb8f6d3746ead23f41df
- Registry Blob SHA: b275d99074c6374be7045b5269b1be4d6b09dc18

### Private local source
- Local root path and exact filenames are recorded in the local README and must not be copied into the PUBLIC Task Hub.
- Local directory skeleton: system governance, personal context, personal asset library, Skill registry/routing, Agent access/permissions, source/version records, tests/acceptance.
- Personal Context V0.2-R1 remains a draft in the conversation; it has not been saved as a canonical file.

## 6. Outstanding work
1. Read back the local README, architecture document and full directory scaffold; record exact paths and confirm content.
2. Complete Task README/note/snapshot write-back verification and record snapshot Blob/Commit SHA.
3. Review the Personal Context Library V0.2-R1 draft with the user; save it privately only after approval.
4. Pilot asset indexing with a small, non-sensitive, reusable sample; do not scan the entire drive or move originals.
5. Create the Skill registry from existing domain Task sources without duplicating Skill bodies.
6. Verify ChatGPT and Codex access separately; do not claim cross-Agent availability until tested.
7. Run one real creative task through context retrieval, Skill routing and asset retrieval, then compare with a baseline.

## 7. Protection requirements
- Preserve all existing Tasks, files, branches, Skills, original assets and user work.
- Do not overwrite or import the Wild Horse profile from IP-CONTENT-SYSTEM-001.
- Do not merge, rebase or force-push the stale Task Hub bootstrap branch.
- Do not write personal or sensitive profile details into the PUBLIC Task Hub.
- Do not move, rename, delete or rewrite original assets.
- Do not modify GPT-CODEX-WORKBENCH-001 or any specialist Skill implementation as part of this Task bootstrap.
- Do not claim Project Sources deployment, universal Agent access, automatic sync or model training.

## 8. Next priorities
1. Finish local and GitHub read-back verification.
2. Ask the user to review Personal Context V0.2-R1; no personal-profile file is canonical until approved.
3. Start the small asset-index pilot only after defining the initial sample and permission labels.
4. Register existing Skills and define minimum routing metadata.
5. Test ChatGPT and Codex separately, then conduct one end-to-end creative task.

## 9. New-chat takeover instructions
Continue Task ID PERSONAL-AI-FOUNDATION-001 in ChatGPT Project 全领域专家. Read this Task README, latest note and snapshot from the current Task Hub branch; verify the live branch and file SHAs. Read the local README and architecture file from the user's private local root. Preserve the independent boundaries with GPT-CODEX-WORKBENCH-001, AIVP-AGENT-001, IP-CONTENT-SYSTEM-001 and COMMERCIAL-FILM-CONTENT-001. Do not import the Wild Horse personal-IP dossier. First complete local and GitHub read-back verification, then ask the user to review Personal Context V0.2-R1. Do not build the asset index or Skill router until the staged scope is clear; do not claim deployment before actual tests.
