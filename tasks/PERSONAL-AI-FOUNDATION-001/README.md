# PERSONAL-AI-FOUNDATION-001｜个人AI上下文与创作资产基础系统

## Task identity
- **Task ID:** `PERSONAL-AI-FOUNDATION-001`
- **ChatGPT Project:** `全领域专家`
- **Task name:** 个人AI上下文与创作资产基础系统
- **Status:** `ARCHITECTURE_V0.1_CREATED / PERSONAL_CONTEXT_V0.2-R3_APPROVED_AND_FROZEN / R2_ARCHIVED_AND_PRESERVED / PERSONAL_ASSET_STORAGE_ROOT_CREATED / DOWNLOAD_STAGING_AREA_CREATED / PRIMARY_MEDIA_ROOT_FIRST_PASS_SCANNED / CANDIDATE_DIRECTORY_CATALOG_CREATED / ALPHA_PRORES_FIRST_BATCH_TECHNICALLY_VERIFIED / 51_PREVIEWS_GENERATED / INK_TRANSITIONS_SECOND_BATCH_TECHNICALLY_VERIFIED / 76_INK_PREVIEWS_GENERATED / GLOW_TRANSITIONS_THIRD_BATCH_TECHNICALLY_VERIFIED / 15_GLOW_PREVIEWS_GENERATED / 450_ALPHA_FRAMES_SCANNED / FIRE_EFFECTS_FOURTH_BATCH_TECHNICALLY_SCANNED / 101_FIRE_PREVIEWS_GENERATED / VFX010_FILM_FRAME_OVERLAYS_TECHNICALLY_VERIFIED / 25_VFX010_PREVIEWS_GENERATED / VFX013_SPACE_BACKGROUND_TECHNICALLY_VERIFIED / 3_VFX013_ACCURATE_PREVIEWS_GENERATED / VFX011_SKIPPED_BY_USER / CHAR001_STRUCTURE_INVENTORIED / CHAR001_11_SAMPLE_PREVIEWS_GENERATED / CHAR001_4_PROMPT_SAMPLES_REVIEWED / CHAR001_3_DUPLICATE_PAIRS_HASH_VERIFIED / 303_SAMPLE_FRAMES_REVIEWED / BLACK_BACKGROUND_OBSERVED / SCREEN_BLEND_RECOMMENDED / SOURCE_AND_RIGHTS_PENDING / RIGHTS_REVIEW_PENDING / BRUSH_BATCH_PAUSED / NO_ASSETS_INDEXED / NOT_DEPLOYED / FEATURE_BRANCH_DIVERGED_FROM_MAIN`
- **Task Hub:** `yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`（PUBLIC；仅存非敏感登记、决策摘要和交接）
- **Private local source of truth:** 用户控制的本地目录；具体路径仅保存在本地README，不写入公开Task Hub。
- **Current branch:** `feat/personal-ai-foundation-001-2026-12-05`
- **Base:** 当前main（创建分支时读取的main HEAD：`3a6c70c0644df3448e7e296b59195be5bca64832`）
- **Last verified:** 2026-12-05

## Goal
建设本地优先、跨Agent可调用、由用户控制的个人AI基础设施，为不同AI Agent按需提供个人上下文、个人素材资产检索入口，以及由专业Task独立维护的Skill目录和调用路由；通过标准接口供GPT-Codex工作台及其他Agent调用。

## Architecture
1. **Personal Context Library：** 个人长期背景、专业经历、兴趣、审美、目标和协作偏好；事实保留来源、日期和可信状态。
2. **Personal Asset Library：** 个人可复用素材的元数据索引和检索入口；保留原件、原路径、来源与使用权限。
3. **Skill Registry & Routing：** 登记专业Skill的Task归属、适用范围、输入输出、触发条件、版本和验证状态；不复制专业Skill正文。
4. **Agent Access：** 为ChatGPT、Codex及其他Agent分别建立访问适配和权限；逐个验证，不假定自动共享。

## Task boundaries
- 独立于 `GPT-CODEX-WORKBENCH-001`；工作台是执行与编排入口，只通过接口调用，不拥有本系统的唯一资料管理权。
- 不接管或合并 `AIVP-AGENT-001`、`IP-CONTENT-SYSTEM-001`、`COMMERCIAL-FILM-CONTENT-001` 等专业Task；只登记其Skill入口和调用契约。
- `IP-CONTENT-SYSTEM-001` 中的Wild Horse个人IP专用人物档案属于其原Task范围；本Task不自动导入，也不推定该档案主体与本Task主体相同。
- 客户、品牌和项目资料继续归各自Task管理；未经授权不跨项目共享。
- 原始素材不移动、不覆盖；索引不等于复制、授权或获得使用权。
- 本地资料不自动同步到GitHub或Project Sources；各通道分别验证。
- 本系统提供检索上下文，不训练模型权重，也不代表所有Agent自动读取全部资料。

## Current progress
- GitHub canonical registry and current main governance read in this execution.
- No duplicate Task ID or existing Personal Context/Asset Library Task found in the canonical registry.
- Task-specific feature branch created from current main.
- Local directory scaffold and architecture V0.1 created and read back.
- User-supplied Personal Context V0.2-R2 was saved to the private local source path and read back in full (419 lines); it is preserved as a historical DRAFT candidate.
- The user approved the complete V0.2-R3 candidate. The 437-line R3 file was promoted to the canonical local filename, marked APPROVED / FROZEN, and read back successfully. R2 remains preserved unchanged under a versioned historical filename.
- The earlier V0.2 user-provided draft remains preserved as a separate local historical file. The full R2 body is not published to this PUBLIC Task Hub.
- Personal Asset Library physical storage root 个人创作素材总库 was created locally with a categorized folder structure and README instructions; directory tree and README files were read back. The user explicitly authorized a first-pass read-only inventory of the primary media root. Filesystem extension counts and selected directory/codec/license checks are complete; a private directory-level candidate catalog and detailed local inventory report were created and read back. No original assets were moved, copied, renamed, modified or deleted. The formal per-asset metadata CSV remains header-only; zero individual assets indexed. Most files have not been individually viewed/listened to or rights-verified. Skill registry implementation, Agent adapters and real-task validation are not built.
- User clarified that the previously mentioned candidate folder 1-1自用笔画整理 is an incomplete download, not a completed asset collection. It was not inspected or touched. A separate 09_下载暂存区 was created with 01_下载中, 02_下载中断待续传 and 03_下载完成待整理; its README and the storage/asset-library documentation were read back. No download was indexed or moved.
- A different bounded candidate folder for brush/brushstroke resources was inventoried read-only. The user then clarified that this batch has not finished downloading and instructed that it not be processed yet. The earlier counts are only a snapshot of visible filenames, not evidence of a complete batch. Processing is paused: do not inspect, open, test, copy, move, rename, edit, delete or index the batch; wait until the user confirms download completion. Correction note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-brush-assets-download-incomplete-pause.md`.
- First Alpha/ProRes VFX batch technically reviewed: 51/51 ffprobe reads succeeded; 51/51 sampled alpha planes were non-constant; 51 previews and an HTML browser page, technical CSV and contact sheets were generated locally. Candidate rows VFX-001, VFX-002 and VFX-004 are PREVIEWED / RIGHTS_PENDING. User-reported usability is SOURCE_REPORTED; Baotu purchase/license scope and FootageCrate account/project scope remain unverified. The formal asset index remains header-only; no original files were changed. Task note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-alpha-prores-candidate-technical-preview.md`.
- Second ink-transition/Liquid Ink batch technically reviewed: VFX-005 36 MOVs and VFX-006 40 MP4s, 76/76 ffprobe reads and 76/76 three-point previews succeeded. VFX-005 is H.264 4096×2160/60000/1001/yuv420p; VFX-006 is H.264 3840×2160/25/yuv420p; neither group has Alpha. VFX-005 is a black/white ink-edge/luminance-matte candidate; VFX-006 is full-frame liquid-ink footage. Actual VFX-006 folder suffix is 25641712 (catalog typo corrected; 25694909 is a separate encrypted archive). User-reported permission is SOURCE_REPORTED; Baotu and VFX-006 license scope remain pending. Formal asset index remains header-only; originals unchanged. Note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-ink-transitions-second-batch-technical-preview.md`.
- Third glow-transition batch VFX-007 technically reviewed: 15/15 MOVs are PNG codec, 1920×1080, RGBA, 29.97 fps, 30 frames, approximately 1.001 seconds. All 450/450 frames were decoded and Alpha-extracted: 419 frames have non-constant Alpha, 15 are fully transparent and 16 fully opaque. 15 checkerboard composite previews, 15 Alpha grayscale previews, two contact sheets, a browser page and a file-level CSV were generated locally. The set contains warm gold/orange/red/blue-cyan/purple flares. Source and permitted-use scope remain pending; no purchase/license file was observed in the source directory. Formal asset index remains header-only; originals unchanged. Note: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-glow-transitions-vfx007-full-alpha-review.md.
- Fourth fire-effects batch VFX-003 technically reviewed: 101/101 numbered MP4s are H.264/YUV420P/30fps, no Alpha and no audio; 91 landscape 4096×2304 and 10 portrait 2304×4096; 133,434 total frames; 1.3–122.9 seconds, mean 44.04 seconds, approximately 37.27 GB. 101/101 three-point preview strips (303 sampled frames), a contact sheet, browser page and file-level CSV were generated. Contact-sheet review found black/near-black backgrounds in the sampled frames. Screen is the default first blend-mode test; Add/Linear Dodge is optional for selected highlights with overexposure control. No Premiere/After Effects import test or full-duration review has been performed. Source and permitted-use scope remain pending; no purchase/license file was observed in the source directory. Formal asset index remains header-only; originals unchanged. Note: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-vfx003-fire-effects-fourth-batch-technical-preview.md.
- VFX-010 film-frame overlays technically reviewed: 25 actual files (8 MOV + 17 PNG); 5 H.264 MOVs have no Alpha; 3 ProRes 4444 MOVs have Alpha variation in all 250/250 frames each; 15 PNGs have varying Alpha and 2 are fully opaque. 25/25 previews, contact sheet, HTML browser page, technical CSV and Alpha CSV created locally. VFX-010 remains PREVIEWED / RIGHTS_PENDING; no formal assets indexed and no original files changed. Local report: 05_来源与版本记录/2026-12-05_VFX-010_电影胶片边框素材技术核验记录.md.
- VFX-011 AE/MOGRT template: user reports purchase but has no remaining proof; at user's explicit request, further evidence recovery and preview/import work are skipped. Status SKIPPED_BY_USER / RIGHTS_UNVERIFIED / NOT_PREVIEWED. Original ZIP copies and prior read-only inventory remain preserved.
- VFX-013 4K space/galaxy background technically reviewed: one H.264 4096×2304 yuv420p MP4, 25fps, 40 seconds, 1,000 frames, no Alpha; AAC 48kHz stereo audio track. All 1,000 frames decoded and framemd5 checked; three accurate 15%/50%/85% sample previews generated by sequential decoding. Visual changes across samples are subtle. Source directory contains a Baotu copyright agreement; purchase/project scope remains RIGHTS_PENDING. No formal indexing or original-file changes. Local note: 05_来源与版本记录/2026-12-05_VFX-013_宇宙空间星空背景技术核验记录.md.
- CHAR-001 static character-reference collection first-pass inventory: 5,063 actual files (4,277 PNG, 785 TXT, 1 DOCX), 60 directories, approximately 20.63 GB; 5,135 macOS sidecar/metadata entries excluded. Eleven representative images previewed, four prompt samples reviewed, and three sampled filename-duplicate pairs confirmed byte-identical by SHA-256. 707 filenames contain duplicate markers but no full-collection dedup was run. Both photorealistic live-action and Chinese 3D game-CG routes are present and must remain separate. Rights remain pending; no formal indexing or original-file changes. Local report: 05_来源与版本记录/2026-12-05_CHAR-001_角色参考素材首轮结构与样本盘点.md.


## Latest records
- Personal Context V0.2-R2 private save/read-back note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-personal-context-v0.2-r2-local-save-and-readback.md` (Blob `838fd31bc65e38290099cef7bc2a33d39c6e5a7a`; commit `d273052627e5ec551b8c342874189f9da268ad74`)
- Personal Context V0.2-R2 content-audit metadata note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-personal-context-v0.2-r2-content-audit.md` (Blob `dc1d5f93e7211a70a18878bcb66aee8f69870b8b`; commit `b265cf27f6867c36c6abca46a60a22fe1ea1485f`)
- Personal Context V0.2-R3 candidate status metadata note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-personal-context-v0.2-r3-candidate-created.md` (Blob `30cd6b1e925879f70620908bc4e3bf4a8d6b06a3`; commit `39a1fd6ab86c3dac2327aef680b87add776bd737`)
- Personal Context V0.2-R3 approved/frozen metadata note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-personal-context-v0.2-r3-approved-frozen.md` (Blob `58eb63dcd308db12f885621569d63fb6b3c93cc9`; commit `4187f924de75bd4778d4c1be260077017e3de453`)
- Personal Asset Storage Root creation note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-personal-asset-storage-root-created.md` (Blob `bd9ceae800a5ddcca22eee7af402f83053b01ac9`; commit `0b970a60e60f03ca7924b612274aa21580e5a4b3`)
- Latest handoff R12: `tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R12.md` (Blob `fa0b2ef1775e023827146a43e3f2431ff39835c0`; commit `08574737737e5b68defb4759a7477e4ff6783525`)
- Latest R12 final readback/branch-status note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-r12-final-readback-and-branch-status.md` (Blob `5a69a28ce0964cceb72a11503fda1b4884a5b1ac`; commit `0c6174290cd47bbf883c0aecb82a78fbcd1b7076`).
- Download staging area creation note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-download-staging-area-created.md` (Blob `c86d8ff5c8f479ffce6fb56c4c08e880f07bee9e`; commit `35c3863a1c133c7310d87ec9e8a75142354ec981`).
- Brush assets candidate read-only inventory note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-brush-assets-candidate-readonly-inventory.md` (Blob `2dfa74d67febaf8ae95d178b9857765f391d30d3`; commit `38f12d5e757a87bb7544027ff88a76dd130664ca`).
- Brush assets download-incomplete pause note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-brush-assets-download-incomplete-pause.md` (Blob `b2e13196ebe08f581b3eaf052f2863a9ecc041a0`; commit `f762a1eb3be987c78b7fe0e562c6b6d0b0cc9919`).
- Primary media root first-pass inventory note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-primary-media-root-first-pass-inventory.md` (Blob `9bd3ae9b1b606fcc0bd7c35df9863b86731276fd`; commit `6deab43d9bc3bdacbd445a64ce94b441617ee19f`).
- Alpha/ProRes candidate technical-preview note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-alpha-prores-candidate-technical-preview.md` (Blob `43b6f224ffcafe2ae77a4a73c8c209a543d31789`; commit `34912ee23dddbdd8f9d0112cb53055eca0e6fff2`).
- Historical handoff R17: `tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R17.md` (Blob `f51393efac55c54414fbe1e1d658af5a786ec4bc`; commit `e2b24ff7c6a0f9fa4ea9589c837ea4d2b386e513`).
- Ink transition/Liquid Ink technical-preview note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-ink-transitions-second-batch-technical-preview.md` (Blob `f79bc1c53efd1a61d5fa775523ff37a872287aed`; commit `af40de9cd08399ebfa0e09db14dd81f0fd64ca4f`).
- VFX-007 full-frame Alpha technical-preview note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-glow-transitions-vfx007-full-alpha-review.md` (Blob `6da8824ac2a98247ee3e7bbc99c2b1b589a8c72a`; commit `92411c0e75750e076ffc07cdcbe6482d43859037`).
- VFX-003 fire-effects fourth-batch technical preview note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-vfx003-fire-effects-fourth-batch-technical-preview.md` (Blob `91a0dcbc64aa04ea81cccc22277a811ab27e3ca7`; commit `8195dba8b0befc512419f403fb1eb92563bbfd1e`).
- Latest handoff R23: `tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R23.md` (Blob `f563472ef36e774b45c262638001dc8a08341def`; commit `22ba17ac63bd65214116abd727612046c72e09a8`).
- CHAR-001 static character-reference first-pass inventory note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-char001-static-character-reference-first-pass-inventory.md` (Blob `12690fd1f7968bb874554abffaa47bc47dbe818a`; commit `b3078332d05d747e4b36feed066e18d8cfecafa0`).
- Historical handoff R22: `tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R22.md` (Blob `78e6b4664090fdd76370acf441ce5f299a8a0782`; commit `28d37087621df30d600e24853a6c5bff46472e57`).
- VFX-013 4K space-background technical-review note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-vfx013-space-background-technical-review.md` (Blob `3c51e7bba1316b5b794de8f6da5ed05454ab21b8`; commit `06917b55e11cb9ddd65703eb613c021f0a9a2b78`).
- Historical handoff R21: `tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R21.md` (Blob `1c26387975fdf950bdc4176746beffe4c8d75d14`; commit `5805dfceb35a9dcedb7700e02ef8c6c1d803d2c9`).
- VFX-010 technical review and VFX-011 skip-decision note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-vfx010-film-frame-overlays-and-vfx011-skip-decision.md` (Blob `cafdda856d1a3358067e7328bc3fa70b38419c17`; commit `56524ac0504cea9f401201e206b8945acb53994b`).
- Historical handoff R20: `tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R20.md` (Blob `c74dff9d3b8bd8f63a4fb40f773535fb79e52888`; commit `0c4341a1ed96583a79a58cd95aa2a67380af00ba`).
- Historical handoff R19: `tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R19.md` (Blob `b5fbfa6c5b99a635d4e7f5e62027cf8b0c9b248c`; commit `00f5c70fe213811563ac36b38307d21bde88c06a`).
- Historical handoff R18: `tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R18.md` (Blob `541c6ea13e27b0bf2f2e6b70e43aae1104540fca`; commit `5c4d34c512f02f09ee3c24a322c01b054b24f9c9`).
- Historical handoff R16: `tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R16.md` (Blob `a4a6208bd40b08e8cb3bff780f477a461fbedab0`; commit `36e3a68beff03f384a6ac73fb2d1e8b1586a533f`).
- Historical handoff R15: `tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R15.md` (Blob `d119d3468e7c93f03b33998f37c03a41638be6e2`; commit `5b31e733fec2229775a2e2035936f5065d6a77f3`).
- Latest handoff R14: `tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R14.md` (Blob `1ec14161a3c59814d3550f42b07c82376c7dc527`; commit `32cf594c4fd56703fd9a65ff8340ddd05741536a`).
- Latest handoff R13: `tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R13.md` (Blob `200cb5206c1ab6e93976e83b1346f92e9b44d18e`; commit `78cd04ce931e3a5e29bac266600d60dc7e0a7127`).
- Previous R01-R11 handoffs are preserved.
- Personal Asset Library pilot preparation note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-personal-asset-library-pilot-prepared.md` (Blob `d4c2f1df52a327c31cdf161d2c0424ccb794fdc4`; commit `923acb2ed5f039a697de156ecb06dbc0832f68f7`)
- Previous R01-R10 handoffs are preserved.
- Latest R11 final readback/branch-status note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-r11-final-readback-and-branch-status.md` (Blob `dc90d1d880c2ea6fedec01ee99ae716d42c7cd81`; commit `a73fefefdbd9da28f8d2970087f12cdfc0ff44b9`).
- Latest R10 final readback/branch-status note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-r10-final-readback-and-branch-status.md` (Blob `ea5c2737a4c322b2f2b59e92f597c8b0305af0d4`; commit `b32f4296bfa3fcbf3284e63c383417c64ab760db`).
- Latest final Task index/branch verification note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-r10-final-task-index-and-branch-check.md` (Blob `829137be6a92d85fefc4aa21535784b69a0eebae`; commit `1c5a428e261d02288e2f4f46433e549af035ef99`).
- Branch status: DIVERGED from main; no merge/rebase performed. Exact comparison evidence is recorded in the latest Task-scoped branch-check note; do not infer that this feature branch is synchronized with main.
- Feature branch/main divergence check: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-feature-branch-main-divergence-check.md` (Blob `513de46155b7084fe0ffeaa61dac4d9dd107d97e`)
- Local scaffold and GitHub read-back verification note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-local-scaffold-and-github-readback-verification.md` (Blob `ad80391e9411279384261f6938527b2fa58503dd`)
- Architecture and boundary note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-architecture-and-task-boundary.md`

## Next priorities
1. Create the CHAR-001 first-level category map, separating photorealistic live-action character sheets, Chinese 3D animation/game-CG characters, historical/modern categories, three-view sheets, character cards and prompt documents.
2. Continue bounded category sampling to verify image/prompt correspondence and numbering; do not bulk-open the full 4,277 PNG / 785 TXT collection.
3. Evaluate broader hash-based dedup separately. 707 filenames contain duplicate markers, but only three sample pairs were hash-verified; do not delete, merge or rename originals.
4. VFX-011 is SKIPPED_BY_USER; do not resume purchase-proof recovery or preview/import work unless the user explicitly reopens it.
5. Keep VFX-008, VFX-009 and VFX-012 blocked for commercial use due to their LookAE non-commercial restrictions unless separate original licenses are produced.
6. Keep VFX-014 unknown-format and VFX-015 encrypted archives untouched; do not attempt to bypass encryption.
7. Do not block technical sorting on license recovery. Keep third-party items RIGHTS_PENDING and out of the formal asset index until their permitted-use scope is established.
8. Keep music, third-party voice samples, reference videos and company/client/project assets segregated.
9. Leave incomplete brush/brushstroke downloads untouched until the user confirms the download is complete.
10. Later register specialist Skills by reference and validate ChatGPT/Codex access separately.
