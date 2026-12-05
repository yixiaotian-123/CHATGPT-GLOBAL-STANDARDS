# HANDOFF｜PERSONAL-AI-FOUNDATION-001｜R13｜2026-12-05

## 1. Task identity
- Task ID: PERSONAL-AI-FOUNDATION-001
- ChatGPT Project: 全领域专家
- Task name: 个人AI上下文与创作资产基础系统
- Originating chat title: NOT PROVIDED
- Current stage: PERSONAL_CONTEXT_V0.2-R3_APPROVED_AND_FROZEN; PERSONAL_ASSET_STORAGE_ROOT_CREATED; DOWNLOAD_STAGING_AREA_CREATED
- Status: PERSONAL_CONTEXT_FROZEN / PERSONAL_ASSET_STORAGE_ROOT_CREATED / DOWNLOAD_STAGING_AREA_CREATED / LOCAL_READBACK_VERIFIED / EXISTING_MATERIALS_NOT_REVIEWED / NO_ASSETS_INDEXED / NOT_DEPLOYED
- Last verified: 2026-12-05
- Task Hub: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Branch: feat/personal-ai-foundation-001-2026-12-05
- Branch remains DIVERGED from main; latest comparison must be checked before further branch work. No merge, rebase, force-push or history rewrite performed.

## 2. Goal and architecture
Build a local-first, user-controlled personal AI foundation:
1. Personal Context Library.
2. Personal Asset Library physical storage plus metadata index and retrieval.
3. Specialist Skill registry/routing; Skill bodies remain owned by their specialist Tasks.
4. Separate Agent access adapters and permissions.
5. Real-task testing to validate retrieval and output improvement.

Keep GPT-CODEX-WORKBENCH-001 and specialist Tasks independent; integrate only through explicit interfaces. Do not merge client, brand, employer, project or specialist Task source materials.

## 3. Personal Context V0.2-R3
- VERIFIED: user explicitly approved the complete V0.2-R3 candidate.
- VERIFIED: current formal local file is 01_个人上下文库/个人上下文库.md (V0.2-R3; 437 lines; APPROVED / FROZEN).
- VERIFIED: V0.2-R2 is preserved unchanged as a historical candidate.
- VERIFIED: original user-provided historical draft remains preserved.
- NOT DEPLOYED: Local Agent and ChatGPT Project Sources.
- NOT TESTED: Codex/other Agent access.

## 4. Personal Asset Storage Root
- VERIFIED: local physical storage root 个人创作素材总库 exists with categorized folders and README.
- VERIFIED: categories include intake inbox, personal original assets, reusable assets, AI-generated assets, learning/reference materials, tools/software, personal works/reviews, authorization/source evidence, historical archive, download staging and unconfirmed ownership.
- VERIFIED: root README, inbox README, unconfirmed-ownership README and download-staging README have been read back.
- VERIFIED: Personal Asset Library README and local Task root README reflect the storage root and download staging area.
- VERIFIED: local stage record was appended with the download-staging decision.
- VERIFIED: asset metadata CSV remains header-only; zero assets indexed.
- Existing scattered materials have not been inventoried or moved.

## 5. Download staging area clarification
- User clarified that the previously mentioned candidate directory 1-1自用笔画整理 is an incomplete download, not a completed asset collection.
- It must not be treated as ready-to-use material or inspected as a completed collection.
- A separate 09_下载暂存区 was created with:
  - 01_下载中
  - 02_下载中断待续传
  - 03_下载完成待整理
- Its README defines the status transition and says incomplete downloads are not asset-index candidates.
- The user's existing incomplete download was not inspected, moved, renamed, overwritten or deleted.
- No asset index record was created for it.
- Download staging creation note: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-download-staging-area-created.md (Blob c86d8ff5c8f479ffce6fb56c4c08e880f07bee9e; commit 35c3863a1c133c7310d87ec9e8a75142354ec981).

## 6. Public Task Hub records
- Latest download-staging note: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-download-staging-area-created.md (Blob c86d8ff5c8f479ffce6fb56c4c08e880f07bee9e; commit 35c3863a1c133c7310d87ec9e8a75142354ec981).
- Previous handoff R12: tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R12.md (Blob fa0b2ef1775e023827146a43e3f2431ff39835c0; commit 08574737737e5b68defb4759a7477e4ff6783525).
- Previous R01-R11 handoffs are preserved.
- Public Task Hub stores status and non-sensitive taxonomy only; no private absolute local path or detailed personal materials are uploaded.

## 7. Outstanding work and next phase
1. Select a different bounded folder containing completed materials for read-only inventory. Do not use the incomplete-download directory as a candidate.
2. Inspect direct contents only; do not recursively scan the whole drive.
3. Build a candidate inventory and classify owner, source, sensitivity, reuse value and permissions.
4. Do not index assets as reusable until rights and provenance are clear.
5. Move or copy files only if the user separately authorizes a specific migration plan.
6. Later register specialist Skills by reference and validate ChatGPT/Codex access separately.

## 8. Protection requirements
- Keep Personal Context V0.2-R3 read-only and frozen; later changes require V0.2-R4 or later.
- Preserve the R2 historical candidate and original user-provided draft.
- Do not upload Personal Context body, detailed personal facts, private local paths or sensitive asset details to the PUBLIC Task Hub.
- Employer, client, brand and project-specific assets are excluded by default unless explicit permission covers cross-Task reuse.
- Original files must not be moved, copied, renamed, altered or deleted without explicit authorization.
- Do not perform whole-disk scanning.
- Do not claim Local Agent, Codex, other Agent or ChatGPT Project Sources deployment.
- Keep all other Tasks and their source files independent.
- Do not merge/rebase/force-push the diverged Task branch without separate review.

## 9. New-chat takeover instructions
Continue PERSONAL-AI-FOUNDATION-001 in ChatGPT Project 全领域专家. Read current main governance and the Task README, latest notes and R13 handoff from the Task branch. Verify Blob SHAs and branch divergence. Read the private local README, frozen Personal Context V0.2-R3, Personal Asset Library README/CSV, physical Personal Asset Storage README, download-staging README and local stage record. Treat V0.2-R3 as approved/frozen. The physical asset storage root and separate download staging area are created. The user's incomplete download remains untouched and unindexed. The next action is to select a different bounded folder containing completed materials for read-only inventory. Preserve original assets and all Task boundaries.
