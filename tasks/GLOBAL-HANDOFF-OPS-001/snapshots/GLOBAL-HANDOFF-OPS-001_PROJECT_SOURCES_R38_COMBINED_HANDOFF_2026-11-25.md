# GLOBAL-HANDOFF-OPS-001｜Project Sources 合并交接资料 R38

> 本文件专为 Plus Project Sources 的25份文件上限设计。它把 GitHub 中独立保存的 R38 快照与 R38 新聊天接管包完整合并，方便 Project Sources 只新增一个交接文件。GitHub 中的两个原始文件仍保持独立、不可覆盖。

---

# Part A｜R38 完整交接快照

# GLOBAL-HANDOFF-OPS-001 — R38

- Task ID: GLOBAL-HANDOFF-OPS-001
- Project: 全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- Date: 2026-11-25
- Stage: Stage41
- Repository: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Production branch: main
- Stage41 preparation branch: feat/global-handoff-ops-001-stage41-r38-plus-sources-2026-11-25
- Main baseline at Stage41 preparation: 1a49c57615eea0e2d64c7584a7fb722b31fdf332
- Main Tree: 279c4859443993036c3374b3ce20d8d4befc8d2f
- PR #2 merge commit: 1a49c57615eea0e2d64c7584a7fb722b31fdf332
- Status: STAGE41_HANDOFF_AND_PLUS_COMPATIBLE_25_SOURCE_BUNDLE_PREPARED_ON_BRANCH; PR_REVIEW_PENDING; PROJECT_SOURCES_UI_DEPLOYMENT_PENDING

## Goal and current workstream

Close the post-PR #2 reconciliation gap, create the next append-only Task handoff, correct all Task Hub navigation pointers to R38 / Stage41 / R38 package, and prepare a Project Sources update that fits the user's confirmed Plus plan limit of 25 files without deleting or rewriting the 20 non-navigation source documents.

## Verified completed

- Dynamically re-read GitHub main governance files and task navigation sources: GLOBAL_STANDARDS.md, AGENTS.md, CHATGPT_HANDOFF_POLICY.md, PROJECTS.md, PROJECT_REGISTRY.md, README.md, CHANGELOG.md, SYNC_ARCHITECTURE.md, registry.json, Task README, R37, Stage40 and R37 new-chat package.
- Live GitHub main HEAD at the start of Stage41 is 1a49c57615eea0e2d64c7584a7fb722b31fdf332; Tree 279c4859443993036c3374b3ce20d8d4befc8d2f. This is PR #2's ordinary merge commit. PR #2 is CLOSED / MERGED.
- Main contains the Stage40 / R37 change set; the R37 / Stage40 documents are retained as historical records and are not rewritten.
- Mac AUTO-MIRROR was directly checked: local HEAD = origin/main = 1a49c57615eea0e2d64c7584a7fb722b31fdf332; worktree clean. This followed a manual fast-forward. It does not prove natural 900-second pickup.
- Current Project Sources inventory was re-read in this independent chat: 23 files, all source_kind=project. The inventory consists of 20 non-navigation files plus README.md, PROJECT_REGISTRY.md and CHANGELOG.md.
- The prior 26-file bundle exists on Mac but exceeds the confirmed Plus 25-file limit and is not the package to upload.
- Mac HQ's root task index and Task local index still point to R37 / Stage40 at the time of this audit. They are separate from AUTO-MIRROR and will be updated only after the Stage41 branch is merged.
- The 25-file bundle design is fixed: retain the 20 non-navigation source files unchanged; replace the three navigation files; add Stage41 and one combined R38 handoff source containing the full R38 snapshot and R38 new-chat package.
- No Project Sources management UI write has been performed. Sources deployment and full source read-back remain BLOCKED / UNVERIFIED.

## 25-file Project Sources composition

### Retain unchanged — 20 existing files

- `R28新聊天完整接管包.md`
- `HANDOFF_TEMPLATE.md`
- `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-23_R29.md`
- `GLOBAL_STANDARDS.md`
- `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-23_R29.md`
- `GLOBAL-HANDOFF-OPS-001_RUNBOOK_EXPLICIT_ARCHIVE.md`
- `R28快照.md`
- `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-23_30_NEW_PROJECT_MIGRATION_AND_SOURCES_AUDIT.md`
- `Stage29阶段记录.md`
- `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-24_R30.md`
- `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-24_R30.md`
- `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-24_31_FINAL_NEW_PROJECT_HANDOFF_ACCEPTANCE.md`
- `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-24_R31.md`
- `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-24_R31.md`
- `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-24_32_PROJECT_SOURCES_AND_MAC_FINAL_AUDIT.md`
- `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_QUICKSTART.md`
- `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_ACCEPTANCE.md`
- `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R32.md`
- `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R32.md`
- `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_33_NEW_CHAT_ACCEPTANCE_AND_R32_ARCHIVE.md`

### Replace — 3 navigation files

- `README.md`
- `PROJECT_REGISTRY.md`
- `CHANGELOG.md`

### Add — 2 current handoff files

- `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_41_PR2_POST_MERGE_AND_PLUS_SOURCES_25FILE_PLAN.md`
- `GLOBAL-HANDOFF-OPS-001_PROJECT_SOURCES_R38_COMBINED_HANDOFF_2026-11-25.md` (contains the complete R38 snapshot and complete R38 new-chat package)

Total: 20 + 3 + 2 = 25. The standalone R38 snapshot and R38 new-chat package remain separate append-only GitHub records under this Task's snapshots directory; the Project Sources uses the combined copy to fit the cap.

## Verified current state and evidence boundaries

- PR #2 / main merge: VERIFIED.
- GitHub main baseline and governance files: VERIFIED.
- Mac AUTO-MIRROR local/origin equality and clean worktree: VERIFIED; manually fast-forwarded, natural 900-second cycle UNVERIFIED.
- Project Sources count and filenames: VERIFIED by live Project file inventory. A full 23-file content / Blob-SHA audit has not been performed.
- 20-file preservation in the new candidate package: must be verified by exact file comparison against the previous 26-file package before release.
- Project Sources UI deployment: BLOCKED because no Sources management write action is available in this execution. User must upload through Project settings.
- Full 25-file Sources read-back and Git Blob-SHA comparison: UNVERIFIED until after user upload.
- Full-account ChatGPT UI background capture: NOT IMPLEMENTED.
- Codex GitHub MCP P2/P3 remain historical Stage29 VERIFIED; not repeated.
- n8n remains paused as an online dependency; existing personal assets remain protected.

## Key decisions and constraints

- `PROJECT_REGISTRY.md` remains the canonical human-readable registry. `registry.json` and `PROJECTS.md` remain shadow navigation aids.
- Do not delete all 23 Project Sources. Preserve the 20 non-navigation sources.
- Do not upload the previous 26-file ZIP to a Plus Project.
- Replace only the three navigation sources and add only the two new source files.
- Keep GitHub Connector, Codex GitHub MCP, Mac Remote and Project Sources as independent evidence channels.
- Do not modify frozen GLOBAL_STANDARDS.md.
- Preserve R01–R37, Stage01–Stage40, all other Tasks, preservation branches, original media, personal n8n assets, production data and Codex global approval policy.
- No force-push, reset, clean, branch deletion or secret storage.

## Files and paths

- Snapshot: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R38.md`
- Stage: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_41_PR2_POST_MERGE_AND_PLUS_SOURCES_25FILE_PLAN.md`
- New-chat package: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R38.md`
- Combined Project Sources handoff: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_PROJECT_SOURCES_R38_COMBINED_HANDOFF_2026-11-25.md`
- Mac candidate bundle folder: `~/Desktop/HQ/00_全局交接中枢/GLOBAL-HANDOFF-OPS-001_Project-Sources更新包_2026-11-25_R38_25Files`
- Mac candidate ZIP: `~/Desktop/HQ/00_全局交接中枢/GLOBAL-HANDOFF-OPS-001_Project-Sources更新包_2026-11-25_R38_25Files.zip`

## Next actions

1. Review PR for branch `feat/global-handoff-ops-001-stage41-r38-plus-sources-2026-11-25`; do not treat branch pointers as main until merged.
2. After merge, verify live main and Mac AUTO-MIRROR independently; update Mac HQ root and Task indexes from the merged main version, preserving backups.
3. User replaces the three navigation files and adds the two new files in Project Sources; preserve the other 20.
4. Re-read all 25 Project Sources and compare each source's raw content / Git Blob SHA against the exact merged main Tree where a matching GitHub file exists. Clearly label any legacy source with no current GitHub counterpart rather than inventing a match.
5. Observe the natural 900-second LaunchAgent pickup separately; do not substitute manual kickstart evidence.
6. Create a later append-only stage record only if new evidence or a material stage transition occurs.


---

# Part B｜R38 完整新聊天接管包

# GLOBAL-HANDOFF-OPS-001 — New Chat Package R38

- Task ID: GLOBAL-HANDOFF-OPS-001
- Project: 全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- Repository: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Production branch: main
- Stage41 preparation branch: feat/global-handoff-ops-001-stage41-r38-plus-sources-2026-11-25
- Main baseline at Stage41 preparation: 1a49c57615eea0e2d64c7584a7fb722b31fdf332
- Main Tree: 279c4859443993036c3374b3ce20d8d4befc8d2f
- Latest handoff candidate: tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R38.md
- Latest stage candidate: tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_41_PR2_POST_MERGE_AND_PLUS_SOURCES_25FILE_PLAN.md
- Latest new-chat package candidate: tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R38.md
- Project Sources combined handoff: tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_PROJECT_SOURCES_R38_COMBINED_HANDOFF_2026-11-25.md

## First actions — do not trust this package alone

1. Read live GitHub main `GLOBAL_STANDARDS.md`, `AGENTS.md`, `CHATGPT_HANDOFF_POLICY.md`, `PROJECTS.md`, `PROJECT_REGISTRY.md`, `README.md`, `CHANGELOG.md`, `SYNC_ARCHITECTURE.md` and `registry.json`.
2. Confirm Task ID `GLOBAL-HANDOFF-OPS-001` and the current ChatGPT Project `全局任务交接中枢｜GLOBAL-HANDOFF-OPS`.
3. Check the live PR for branch `feat/global-handoff-ops-001-stage41-r38-plus-sources-2026-11-25`. If it is not merged, R38 / Stage41 are branch candidates, not main's current pointers.
4. Once merged, dynamically read the latest snapshot, stage record and new-chat package from the canonical `PROJECT_REGISTRY.md`; do not assume R38 remains latest forever.
5. Check Mac AUTO-MIRROR, curated HQ archive and Project Sources independently.
6. Verify Project Sources count and contents; a GitHub commit does not deploy Project Sources.

## Stage41 facts at preparation time

- PR #2 is CLOSED / MERGED to main at 1a49c57615eea0e2d64c7584a7fb722b31fdf332; main HEAD at this audit equals that merge commit.
- Mac AUTO-MIRROR local HEAD and origin/main both equal 1a49c57615eea0e2d64c7584a7fb722b31fdf332; worktree clean. The update was manually fast-forwarded; natural 900-second pickup remains UNVERIFIED.
- Mac HQ root task index and Task local index still point to R37 / Stage40 and need controlled update after PR3 merge.
- Project Sources inventory is 23 files. The user's confirmed Plus plan requires a 25-file maximum for this refresh.
- Do not upload the previous 26-file package.
- The 25-file target retains the 20 non-navigation files, replaces README / PROJECT_REGISTRY / CHANGELOG, and adds the Stage41 record plus the combined R38 handoff file.
- Project Sources upload is not done. Do not claim deployment or a 25/25 SHA pass.
- Full-account ChatGPT UI background capture remains NOT IMPLEMENTED.

## Required next actions

1. Review and merge the Stage41 branch only after explicit approval.
2. Verify main and Mac AUTO-MIRROR; update Mac HQ indexes and append the R38 / Stage41 local records without overwriting R37 / Stage40.
3. Upload the five-file delta in Project Sources: replace 3 navigation files and add 2 new files. Keep the other 20 unchanged.
4. Verify final count = 25, then re-read all 25 and perform source-to-main Blob-SHA comparison where a corresponding GitHub blob exists.
5. Wait for a natural 900-second LaunchAgent pickup and record it separately.
6. Preserve all other Tasks, all historical snapshots, personal n8n assets, production data and Codex global approval settings.

