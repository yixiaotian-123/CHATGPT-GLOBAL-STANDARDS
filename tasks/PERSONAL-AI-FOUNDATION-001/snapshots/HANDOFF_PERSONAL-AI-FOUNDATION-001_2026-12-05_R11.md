# HANDOFF｜PERSONAL-AI-FOUNDATION-001｜R11｜2026-12-05

## 1. Task identity
- Task ID: PERSONAL-AI-FOUNDATION-001
- ChatGPT Project: 全领域专家
- Task name: 个人AI上下文与创作资产基础系统
- Originating chat title: NOT PROVIDED
- Current stage: PERSONAL_CONTEXT_V0.2-R3_APPROVED_AND_FROZEN; PERSONAL_ASSET_LIBRARY_PILOT_PREPARED
- Status: PERSONAL_CONTEXT_APPROVED / FROZEN / LOCAL_READBACK_VERIFIED / R2_PRESERVED / ASSET_INDEX_PILOT_PREPARED / SOURCE_PATH_PENDING / NO_ASSETS_INDEXED / NOT_DEPLOYED
- Last verified: 2026-12-05
- Task Hub: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Branch: feat/personal-ai-foundation-001-2026-12-05
- Branch is known to be DIVERGED from main; no merge, rebase, force-push or history rewrite performed. Use the latest branch-check note for exact counts.

## 2. Goal and architecture
Build a local-first, user-controlled personal AI foundation:
1. Personal Context Library.
2. Personal Asset Library metadata index and retrieval.
3. Specialist Skill registry/routing; Skill bodies remain owned by their specialist Tasks.
4. Separate Agent access adapters and permissions.
5. Real-task testing to validate retrieval and output improvement.

Keep GPT-CODEX-WORKBENCH-001 and specialist Tasks independent; integrate only through explicit interfaces. Do not merge client, brand, project or specialist Task source materials.

## 3. Completed: Personal Context V0.2-R3
- VERIFIED: user explicitly approved the complete V0.2-R3 candidate with “审核通过”.
- VERIFIED: current formal private local file is 01_个人上下文库/个人上下文库.md (V0.2-R3; 437 lines; APPROVED / FROZEN).
- VERIFIED: V0.2-R2 was preserved unchanged as 个人上下文库_V0.2-R2_历史候选稿.md.
- VERIFIED: original user-provided historical draft remains preserved.
- VERIFIED: local formal approval/freeze record and root README were updated and read back.
- VERIFIED: public Task Hub contains only status/handoff metadata; no Personal Context body or detailed personal profile facts were uploaded.
- NOT DEPLOYED: Local Agent and ChatGPT Project Sources.
- NOT TESTED: Codex/other Agent access.

## 4. Completed: Personal Asset Library pilot preparation
- VERIFIED: existing 02_个人素材资产库 directory was empty before this preparation.
- VERIFIED: prior personal context search found no exact user-designated personal-only source folder path.
- VERIFIED: reviewed the Task architecture, which requires a reviewable Markdown/CSV index, no indiscriminate whole-disk scan, and preservation of original file locations.
- VERIFIED: local 02_个人素材资产库/README.md created with inclusion criteria, protection rules, metadata fields, verification states and bounded pilot workflow.
- VERIFIED: local 02_个人素材资产库/资产索引.csv created with headers only; zero asset rows.
- VERIFIED: local root README updated to ASSET_INDEX_PILOT_PREPARED / SOURCE_PATH_PENDING / NO_ASSETS_INDEXED.
- VERIFIED: local record 05_来源与版本记录/2026-12-05_个人素材资产库试点准备与来源待确认记录.md created and read back.
- VERIFIED: public non-sensitive status note created and read back: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-personal-asset-library-pilot-prepared.md.
- No asset files were scanned, opened, copied, moved, renamed, modified, deleted or uploaded.

## 5. Index metadata schema
Asset ID, asset name, asset type, original path, source/owner, source description, creation/acquisition date, version, keywords, applicable scenarios, ownership status, sensitivity level, permitted use scope, authorization evidence, verification status, last verification date, notes.

Verification states: VERIFIED, SOURCE_REPORTED, PENDING_VERIFICATION, BLOCKED, NOT_REVIEWED.

## 6. Current blocker and next step
A user-designated personal-owned or explicitly authorized source directory is still required. Do not guess a path from the existence of the storage volume or other project folders. Once the user provides one bounded directory:
1. Inspect only that directory in read-only mode.
2. List direct contents first; avoid broad recursive scanning.
3. Select a small sample.
4. Verify owner, sensitivity, source and permitted reuse scope.
5. Add metadata only for approved assets and verify the CSV readback.
6. Run a practical retrieval test.

## 7. Protection requirements
- Keep Personal Context V0.2-R3 read-only and frozen; later changes require V0.2-R4 or later.
- Preserve R2 and the original user-provided draft.
- Do not upload Personal Context body, detailed personal facts, private local paths or sensitive asset details to the PUBLIC Task Hub.
- Employer, client, brand and project-specific assets are excluded by default unless explicit permission covers cross-Task reuse.
- Original files must not be moved, copied, renamed, modified or deleted.
- Do not perform whole-disk scanning.
- Do not claim any Agent deployment or cross-Agent access until separately tested.
- Keep all other Tasks and their source files independent.
- Do not merge/rebase/force-push the diverged Task branch without separate review.

## 8. New-chat takeover instructions
Continue PERSONAL-AI-FOUNDATION-001 in ChatGPT Project 全领域专家. Read current main governance and current Task README, latest notes and R11 handoff from the Task branch. Verify Blob SHAs and branch divergence. Read the private local README, frozen Personal Context V0.2-R3, preserved R2, original user-provided draft, Personal Asset Library README, header-only CSV and local version log. Treat V0.2-R3 as approved/frozen. Asset indexing is prepared but blocked on the user's explicit source directory; do not guess or scan other directories. Preserve original assets and all Task boundaries.
