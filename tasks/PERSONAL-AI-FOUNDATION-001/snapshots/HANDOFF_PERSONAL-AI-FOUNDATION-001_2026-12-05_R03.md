# HANDOFF｜PERSONAL-AI-FOUNDATION-001｜R03｜2026-12-05

## 1. Task identity
- Task ID: PERSONAL-AI-FOUNDATION-001
- ChatGPT Project: 全领域专家
- Task name: 个人AI上下文与创作资产基础系统
- Originating chat title: NOT PROVIDED
- Current stage: STAGE_0_ARCHITECTURE_AND_TASK_BOUNDARY_COMPLETE
- Status: LOCAL_SCAFFOLD_VERIFIED / TASK_HUB_READBACK_VERIFIED / FEATURE_BRANCH_ONLY / NOT_MERGED_TO_MAIN
- Last verified: 2026-12-05
- Task Hub: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Working branch: feat/personal-ai-foundation-001-2026-12-05
- Branch base main commit: 3a6c70c0644df3448e7e296b59195be5bca64832
- Latest known branch commit before this snapshot: 5f610fd271b8f13f77c61fc68e93c0d71b7985cd

## 2. Background and final goal
The user asked how the local context and personal asset library shown in a video are built. Discussion clarified that a Personal Context Library stores who the user is and their stable context, while specialist Skills contain executable professional methods. The user approved an architecture independent from GPT-Codex Workbench, with the Workbench calling the foundation through interfaces.

Goal: a local-first, user-controlled, cross-Agent foundation for personal context, personal asset indexing, specialist Skill discovery/routing, and separately verified Agent access.

## 3. Approved architectural direction
Four logical layers:
1. Personal Context Library — stable background, experience, interests, aesthetics, goals and collaboration preferences; preserve source/date/evidence status.
2. Personal Asset Library — metadata index and retrieval entry for reusable assets; keep originals, paths, provenance and usage permissions.
3. Skill Registry & Routing — record specialist Skill owner Task, scope, trigger, input/output, version and validation state; do not copy Skill bodies.
4. Agent Access — separate ChatGPT/Codex/other Agent access adapters and permissions; verify each independently.

## 4. Strict Task boundaries
- GPT-CODEX-WORKBENCH-001 remains a separate execution/orchestration workbench; it calls this system but does not own the only copy of its data.
- AIVP-AGENT-001, IP-CONTENT-SYSTEM-001, COMMERCIAL-FILM-CONTENT-001 and other domain Tasks retain their own professional knowledge and Skill content.
- The Wild Horse personal-IP profile in IP-CONTENT-SYSTEM-001 stays in that Task. No evidence establishes it as the subject of this Task's Personal Context Library; do not import it.
- Client, brand and project information stays in its owning Task.
- Do not move, rename, overwrite or share original assets merely because they are indexed.
- Local files, GitHub, Project Sources, Remote and Agent connectors are separate channels.
- No model training, background capture, universal Agent access or automatic synchronization is claimed.

## 5. Completed work and verification
- VERIFIED: Read current main governance and canonical registry during this execution.
- VERIFIED: No duplicate canonical Task ID or equivalent cross-Agent personal context/asset foundation was found.
- VERIFIED: GPT-CODEX-WORKBENCH-001 appears only as a provisional candidate in shadow navigation and is not this Task's owner.
- VERIFIED: Existing Wild Horse profile scope in IP-CONTENT-SYSTEM-001 is separate and already complete; not imported.
- VERIFIED: Old branch feat/ai-task-hub-bootstrap-2026-11-25 is DIVERGED from current main (13 ahead / 1179 behind); not used.
- VERIFIED: Created branch feat/personal-ai-foundation-001-2026-12-05 from main commit 3a6c70c0644df3448e7e296b59195be5bca64832.
- VERIFIED: Local root, seven module directories, README and architecture V0.1 created and read back. A local verification record exists.
- VERIFIED: GitHub Task README, architecture note, local/GitHub verification note and R01/R02 snapshots were fetched back.
- VERIFIED: Canonical PROJECT_REGISTRY was updated on this feature branch to v1.4.68. Latest registry Blob SHA: 73d96129e3ffc3549da85f0a34192f23185d25a6; update commit: 5f610fd271b8f13f77c61fc68e93c0d71b7985cd.
- VERIFIED: Task README latest pointers were updated and read back exactly. Blob SHA: c2b89445865dc24d899cf02b0ec7371a61c8d8c2; update commit: 9678a579b7f372f8743bc34526823ccf0a9c9f15.
- VERIFIED: R02 handoff Blob SHA fb0c72d3b2971513efec02786400980a82a1333e; commit e85b20726f72d5fdf8b9f37738dbbfbfdf89da4b.
- VERIFIED: Local README (46 lines), architecture file (95 lines before status update; 96 lines after) and directory structure were fully read back. Local verification note written.
- NOT DONE: merge to main, Project Sources deployment, Personal Context V0.2-R1 approval/save, asset index, Skill router implementation, Agent adapters, cross-Agent tests or real-task validation.

## 6. Current files
### PUBLIC Task Hub
- README: tasks/PERSONAL-AI-FOUNDATION-001/README.md
- Architecture note: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-architecture-and-task-boundary.md
- Local/GitHub verification note: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-local-scaffold-and-github-readback-verification.md
- R01: tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R01.md
- R02: tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R02.md
- R03: tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R03.md (this snapshot)
- Registry: PROJECT_REGISTRY.md v1.4.68 on feat/personal-ai-foundation-001-2026-12-05
- PUBLIC Task Hub contains only non-sensitive metadata and handoffs; no personal profile details.

### PRIVATE local source
- Local root and exact path are recorded in the local README, not in the public Task Hub.
- Folder structure: 00_系统治理, 01_个人上下文库, 02_个人素材资产库, 03_Skill注册与调用, 04_Agent接入与权限, 05_来源与版本记录, 06_测试与验收.
- Personal Context V0.2-R1 remains a conversation draft; not approved and not saved as canonical.

## 7. Outstanding work
1. User review/approval of Personal Context V0.2-R1; save privately only after approval.
2. Pilot asset indexing on a small, non-sensitive, reusable sample; do not scan the full drive or move originals.
3. Register existing specialist Skills and define minimum routing metadata without copying Skill content.
4. Verify ChatGPT and Codex access independently; do not claim cross-Agent access until tests pass.
5. Run one real creative task through context retrieval, Skill routing, asset retrieval and output review; compare against a baseline.

## 8. Protection requirements
- Preserve all existing Tasks, files, branches, Skills, original assets and user work.
- Do not import or alter the Wild Horse profile in IP-CONTENT-SYSTEM-001.
- Do not merge/rebase/force-push the stale bootstrap branch.
- Do not put personal or sensitive profile details in the PUBLIC Task Hub.
- Do not move, rename, delete or rewrite original assets.
- Do not modify GPT-CODEX-WORKBENCH-001 or specialist Skill implementations under this Task.
- Do not claim Project Sources deployment, universal Agent access, automatic sync or model training.

## 9. New-chat takeover instructions
Continue PERSONAL-AI-FOUNDATION-001 in ChatGPT Project 全领域专家. Read the latest Task README, note and R03 snapshot from the live Task Hub branch; verify the branch and Blob SHAs. Read the local README, architecture file and local verification note. Keep GPT-CODEX-WORKBENCH-001 and all specialist Tasks independent. Do not import the Wild Horse personal-IP dossier. The next user-facing action is to review Personal Context V0.2-R1. Only after approval should it be saved privately as the canonical context file. Then proceed to the small asset-index pilot and separately tested Agent access.
