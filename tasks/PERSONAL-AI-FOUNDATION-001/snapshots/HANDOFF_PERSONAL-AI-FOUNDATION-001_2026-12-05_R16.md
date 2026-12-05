# HANDOFF｜PERSONAL-AI-FOUNDATION-001｜R16｜2026-12-05

## 1. Task identity
- Task ID: PERSONAL-AI-FOUNDATION-001
- ChatGPT Project: 全领域专家
- Task name: 个人AI上下文与创作资产基础系统
- Originating chat title: NOT PROVIDED
- Current stage: PERSONAL_CONTEXT_V0.2-R3_APPROVED_AND_FROZEN; PERSONAL_ASSET_STORAGE_ROOT_CREATED; DOWNLOAD_STAGING_AREA_CREATED; PRIMARY_MEDIA_ROOT_FIRST_PASS_SCANNED; CANDIDATE_DIRECTORY_CATALOG_CREATED
- Current status: PERSONAL_CONTEXT_FROZEN / PRIMARY_MEDIA_ROOT_FIRST_PASS_SCANNED / CANDIDATE_DIRECTORY_CATALOG_CREATED / RIGHTS_REVIEW_PENDING / BRUSH_BATCH_PAUSED / NO_ASSETS_INDEXED / NO_MIGRATION / NOT_DEPLOYED
- Last verified: 2026-12-05
- Task Hub: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Branch: feat/personal-ai-foundation-001-2026-12-05
- Branch status before R16 snapshot: DIVERGED from main, 77 commits ahead / 26 behind. No merge, rebase, force-push or history rewrite performed. Recheck after all R16 pointer updates.

## 2. Goal and architecture
Build a local-first, user-controlled personal AI foundation:
1. Personal Context Library.
2. Personal Asset Library physical storage plus metadata index and retrieval.
3. Specialist Skill registry/routing; Skill bodies remain owned by their specialist Tasks.
4. Separate Agent access adapters and permissions.
5. Real-task testing to validate retrieval and output improvement.

The current active workstream is the Personal Asset Library. Do not copy the entire media drive into a new folder. Preserve original locations and build a searchable metadata layer first. The user explicitly authorized a first-pass read-only search of their existing computer materials.

Keep GPT-CODEX-WORKBENCH-001 and specialist Tasks independent; integrate only through explicit interfaces. Do not merge client, brand, employer, project or specialist Task source materials into the generic personal asset pool without scope-specific authorization.

## 3. Personal Context V0.2-R3
- VERIFIED: user explicitly approved the complete V0.2-R3 candidate.
- VERIFIED: current formal local file is 01_个人上下文库/个人上下文库.md (V0.2-R3; 437 lines; APPROVED / FROZEN).
- VERIFIED: V0.2-R2 is preserved unchanged as a historical candidate.
- VERIFIED: original user-provided historical draft remains preserved.
- NOT DEPLOYED: Local Agent and ChatGPT Project Sources.
- NOT TESTED: Codex/other Agent access.

## 4. Personal Asset Library structure
- VERIFIED: local physical storage root 个人创作素材总库 exists with categorized folders and README.
- VERIFIED: separate 09_下载暂存区 exists with 01_下载中, 02_下载中断待续传 and 03_下载完成待整理.
- VERIFIED: formal per-asset metadata CSV remains header-only; zero individual assets indexed.
- VERIFIED: new directory-level candidate catalog created locally: 02_个人素材资产库/候选素材目录清单.csv (29 lines, 28 candidate rows).
- VERIFIED: detailed local first-pass inventory report created: 05_来源与版本记录/2026-12-05_个人素材资产库首轮素材盘点报告.md (244 lines).
- VERIFIED: local Task root README and Personal Asset Library README updated and read back.
- NOT DONE: no original assets moved, copied, renamed, modified or deleted.
- NOT DONE: no broad file-content, visual or audio review of all assets.
- NOT DEPLOYED: no Local Agent, Codex or ChatGPT Project Sources connection has been tested.

## 5. Primary media root first-pass scan
The primary user media root was scanned read-only by filename/extension, excluding macOS AppleDouble sidecars. These are file counts, not deduplicated or rights-cleared assets:
- WAV 72,527
- MP3 48,425
- JPG 7,870
- PNG 7,800
- MP4 1,088
- MOV 1,002
- PSD 221
- ABR 46
- ZIP 79
- FLAC 63
- AEP 1
- PRPROJ 2
- AI 14
- SVG 2
- WEBM 10
- MKV 19

Nine incomplete .qkdownloading files and seven Baidu upload-state .uploading.cfg files were observed and left untouched.

### High-value animation/VFX candidates discovered
- 4 alpha-channel cloud MOVs, sampled CFHD/gbrap12le, 1920×1080.
- 2 alpha-channel cloud MOVs, sampled ProRes/yuva444p12le, 1920×1080.
- About 101 fire-effect MP4s; sampled H.264/YUV420P, no alpha.
- 45 FootageCrate-named dust/debris MOVs; sampled ProRes/yuva444p12le, 3840×2160.
- 36 4K ink-diffusion transition MOVs; sampled H.264, 4096×2160.
- 40 liquid-ink transition MP4s; not technically sampled yet.
- 15 red/blue glow transition MOVs; sampled PNG/RGBA, 1920×1080.
- 10 old-film scratch/flicker MOVs and 21 Film Burns MOVs with LookAE disclaimers.
- A camera-viewfinder overlay archive with about 90 files, including AEP/MOGRT/MOV/PNG.
- A film-collage transition archive with about 43 files.
- A 4K space/starfield background clip.
- A large static character reference and prompt collection; this is not a ready-made character animation pack.
- AI-generated video, raw camera footage, sound effects, music, voice samples, reference films and project-specific assets in separate folders.

### Rights findings
- The user says the assets are usable. Record this as SOURCE_REPORTED / USER_REPORTED_PERMISSION, not as independent proof of each third-party license.
- Some LookAE materials include a clear disclaimer: learning/research only, no commercial use, delete within 24 hours. They are BLOCKED for commercial work unless the user has a separate original-marketplace license.
- Baotu copyright notices are present in some packs, but no user-specific purchase proof was verified. Do not mark them as commercially cleared.
- FootageCrate assets need account-tier and project-scope verification. Current ProductionCrate terms contain additional restrictions for employer/corporate work.
- Motion Array terms prohibit warehousing or downloading for contingent future use; do not bulk-download it to build an offline stockpile.
- Envato licenses are project-specific; do not assume one download covers unrelated future projects.
- Music and third-party voice samples remain restricted until their specific rights and consent are verified.
- Employer/client/brand/project assets remain in their own Task boundaries; do not automatically add them to the generic personal library.

### Original 2D animation reference
The initial Huawei MatePad Pro 13.2 reference is an approximately 2:51 extended campaign version. Public production material shows dedicated 2D production roles for the campaign. The narrative 2D character/scene sequence should be treated as custom animation reference, not as a ready-made stock pack. Local materials are mainly VFX/motion-graphic overlays and static character references rather than a complete equivalent character-animation package.

## 6. Additional directories and task boundaries
- Downloads was extension-counted and selected folders were listed. It contains reference videos, personal IP materials, images, courses and separate Task outputs; it is not a homogeneous asset library.
- Documents/匠仓文化内容生产中台 contains company/project-specific vector and rendered materials; keep it separate.
- AIFILM-ANALYSIS-001/Pass15_Tears_of_Steel is a separate film-analysis Task; keep its source film and contact sheets within that Task.
- Desktop/HQ was only listed at its root; no recursive scan of all Task folders was performed.
- Music, third-party voice samples and reference videos are not generic reusable stock assets by default.

## 7. Paused/incomplete materials
- The previously identified brush/brushstroke candidate batch was confirmed by the user as not fully downloaded. It remains paused: do not inspect, open, test, copy, move, rename, edit, delete or index it until the user confirms download completion.
- Other incomplete download files (including TIFF poster downloads and other qkdownloading/uploading items) were left untouched.
- The 50-gold-flare archive is identified as unknown data; no contents listed.
- The 60-dark-fluid archive is GPG encrypted; it was not decrypted or bypassed.
- No archive was extracted or installed.

## 8. External asset sources researched
- Envato Elements 2D animation templates: https://elements.envato.com/video-templates/2d-animation
- Motion Array 2D animation search: https://motionarray.com/browse/search/2d%20animation/
- Mixkit animated After Effects templates: https://mixkit.co/free-after-effects-templates/animated/
- FootageCrate / ProductionCrate VFX: https://footagecrate.com/
- Pixabay: https://pixabay.com/
- Pexels video: https://www.pexels.com/videos/
- LottieFiles free animations: https://lottiefiles.com/free-animations

These are sourcing entry points, not blanket permission to bulk-download. Read the specific item license and project-scope terms before each commercial use.

## 9. Local records and protection
Private local records (absolute paths remain only in the local Task README):
- Personal Asset Library README: 02_个人素材资产库/README.md
- Formal per-asset index: 02_个人素材资产库/资产索引.csv (header only)
- Directory-level candidate catalog: 02_个人素材资产库/候选素材目录清单.csv
- First-pass inventory report: 05_来源与版本记录/2026-12-05_个人素材资产库首轮素材盘点报告.md
- Brush incomplete-download pause record: 05_来源与版本记录/2026-12-05_笔画笔触素材未下载完成暂停处理补充记录.md
- Local Task root README: README.md

Public non-sensitive note:
- tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-primary-media-root-first-pass-inventory.md (Blob 9bd3ae9b1b606fcc0bd7c35df9863b86731276fd; commit 6deab43d9bc3bdacbd445a64ce94b441617ee19f).

No absolute local paths, raw private source files or detailed personal material contents were uploaded to the public Task Hub.

## 10. Outstanding work and next phase
1. Update the Task README and authoritative PROJECT_REGISTRY row with R16 status and pointers; read back exact content.
2. Keep the formal asset index empty until individual assets pass source, ownership, sensitivity and permitted-use checks.
3. First deep-review batch should prioritize alpha-channel cloud elements, FootageCrate ProRes VFX, ink transitions, fire/glow elements and AE/MOGRT templates.
4. Verify Baotu purchase/license records, FootageCrate account/project scope and VideoHive purchase evidence. Keep LookAE learning-only resources blocked for commercial use unless separate original license is produced.
5. Review static character-reference assets separately from animation clips.
6. Keep music, voice samples, reference videos, company/client assets and separate Task assets segregated.
7. Do not download more stock assets until existing high-value materials have been catalogued and duplication needs are known.
8. If expanding beyond the already authorized roots, keep the search limited to relevant media directories; do not scan system or private application data.

## 11. Protection requirements
- Keep Personal Context V0.2-R3 read-only and frozen; later changes require V0.2-R4 or later.
- Preserve the R2 historical candidate and original user-provided draft.
- Preserve the original media files and their paths; no bulk migration or cleanup.
- Do not touch incomplete downloads or encrypted archives.
- Do not use LookAE learning-only assets in commercial work without a separate original license.
- Do not upload Personal Context body, detailed personal facts, private local paths or sensitive asset details to the PUBLIC Task Hub.
- Employer, client, brand and project-specific assets are excluded by default unless explicit permission covers the specific cross-Task use.
- Do not merge/rebase/force-push the diverged Task branch without separate review.
- Do not claim Local Agent, Codex, other Agent or ChatGPT Project Sources deployment.

## 12. New-chat takeover instructions
Continue PERSONAL-AI-FOUNDATION-001 in ChatGPT Project 全领域专家. Read current main governance, current PROJECT_REGISTRY.md, the Task README and latest R16 handoff, then read notes added after R16. Verify the branch's current ahead/behind status and Blob SHAs. Read the private local Task README, frozen Personal Context V0.2-R3, Personal Asset Library README, formal CSV, candidate directory catalog, first-pass inventory report, physical asset storage README and download-staging README. Treat V0.2-R3 as approved/frozen. The primary media root has been scanned read-only and candidate directories catalogued; no assets have been indexed or migrated. The brush/brushstroke batch and other incomplete downloads remain untouched. Next work is to deep-review one high-value VFX/animation category at a time, verify rights and then index approved assets. Preserve all Task boundaries and the diverged feature branch; do not merge or rebase.
