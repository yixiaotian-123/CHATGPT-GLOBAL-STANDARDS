# HANDOFF｜PERSONAL-AI-FOUNDATION-001｜R29｜2026-12-05

## 1. Task identity
- Task ID: PERSONAL-AI-FOUNDATION-001
- ChatGPT Project: 全领域专家
- Task name: 个人AI上下文与创作资产基础系统
- Originating chat title: NOT PROVIDED
- Current stage: PERSONAL_CONTEXT_V0.2-R3_APPROVED_AND_FROZEN; PERSONAL_ASSET_STORAGE_ROOT_CREATED; DOWNLOAD_STAGING_AREA_CREATED; PRIMARY_MEDIA_ROOT_FIRST_PASS_SCANNED; CANDIDATE_DIRECTORY_CATALOG_CREATED; ALPHA_PRORES_FIRST_BATCH_TECHNICALLY_VERIFIED; INK_TRANSITIONS_SECOND_BATCH_TECHNICALLY_VERIFIED; GLOW_TRANSITIONS_THIRD_BATCH_TECHNICALLY_VERIFIED; FIRE_EFFECTS_FOURTH_BATCH_TECHNICALLY_SCANNED; VFX010_FILM_FRAME_OVERLAYS_TECHNICALLY_VERIFIED; VFX013_SPACE_BACKGROUND_TECHNICALLY_VERIFIED; VFX011_SKIPPED_BY_USER; CHAR001_STRUCTURE_INVENTORIED; CHAR001_CATEGORY_MAP_CREATED_60_DIRS; CHAR001_3_IMAGE_PROMPT_SAMPLES_OBSERVED_ONCE; FREE_VECTOR_CODE_ANIMATION_ASSETS_DOWNLOADED; POLYHAVEN_28_ASSETS_DOWNLOADED; POLYHAVEN_149_SOURCE_FILES_MD5_VERIFIED; POLYHAVEN_16_MODELS_6_PBR_6_HDRI; POLYHAVEN_28_PREVIEWS_RENDERED; POLYHAVEN_SECOND_BATCH_5_MODELS_55_FILES_MD5_VERIFIED; POLYHAVEN_ONE_NEWER_BLEND_GLT F_FALLBACK; POLYHAVEN_COMBINED_REPORT_AND_31_CARD_GALLERY; QUATERNIUS_2_FREE_STANDARD_PACKS_DOWNLOADED; QUATERNIUS_43_FREE_ACTIONS_IMPORTED; QUATERNIUS_65_BONE_RIG_MATCH; QUATERNIUS_WALK_CARRY_DIRECT_ASSIGNMENT_RENDERED; MIXKIT_7_VFX_1080P_DOWNLOADED; MIXKIT_7_SHA256_FFPROBE_VERIFIED; LOCAL_ROOT_3D_VFX_GALLERIES_CREATED; DOWNLOADS_STAGING_ONLY; FIRST_2D_BATCH_QA_PENDING; FULL_VIDEO_ASSET_LIBRARY_INCOMPLETE; DOWNLOADS_LOCATION_APPROVED_BY_USER; 268_CANDIDATE_ASSETS_PREVIEWED
- Status: PERSONAL_CONTEXT_FROZEN / ALPHA_PRORES_BATCH_51_PREVIEWED / INK_BATCH_76_PREVIEWED / GLOW_BATCH_15_FULL_ALPHA_SCANNED / FIRE_BATCH_101_PREVIEWED / VFX010_25_FILES_TECHNICALLY_VERIFIED / VFX013_4K_SPACE_BACKGROUND_40S_TECHNICALLY_VERIFIED / VFX011_SKIPPED_BY_USER / CHAR001_5063_FILES_STRUCTURE_INVENTORIED / CHAR001_CATEGORY_MAP_CREATED_60_DIRS / CHAR001_3_IMAGE_PROMPT_SAMPLES_OBSERVED_ONCE / FREE_VECTOR_CODE_ANIMATION_ASSETS_DOWNLOADED / POLYHAVEN_28_ASSETS_AND_149_FILES_VERIFIED / POLYHAVEN_16_MODELS_6_PBR_6_HDRI / POLYHAVEN_28_PREVIEWS / QUATERNIUS_2_FREE_PACKS_AND_43_ACTIONS_VERIFIED / MIXKIT_7_COMMERCIAL_FREE_VFX_VERIFIED / FIRST_2D_BATCH_VISUAL_QA_PENDING / FULL_VIDEO_ASSET_LIBRARY_INCOMPLETE / DOWNLOADS_LOCATION_APPROVED / BLACK_BACKGROUND_OBSERVED / SCREEN_BLEND_RECOMMENDED / SOURCE_AND_RIGHTS_PENDING / BRUSH_BATCH_PAUSED / NO_FORMAL_ASSETS_INDEXED / NO_MIGRATION / NOT_DEPLOYED
- Last verified: 2026-12-05
- Task Hub: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Branch: feat/personal-ai-foundation-001-2026-12-05
- Branch remains DIVERGED from main. Last branch comparison before this R29 snapshot: 139 ahead / 26 behind. Recheck after the snapshot/README commits and before any branch integration. No merge, rebase, force-push or history rewrite performed.

## 2. Goal and architecture
Build a local-first, user-controlled personal AI foundation:
1. Personal Context Library.
2. Personal Asset Library physical storage plus metadata index and retrieval.
3. Specialist Skill registry/routing; Skill bodies remain owned by their specialist Tasks.
4. Separate Agent access adapters and permissions.
5. Real-task testing to validate retrieval and output improvement.

The current active workstream is the Personal Asset Library. Preserve original locations and build a searchable metadata layer first. Do not bulk-copy the media drive. Work one bounded category at a time.

Keep GPT-CODEX-WORKBENCH-001 and specialist Tasks independent; integrate only through explicit interfaces. Do not merge client, brand, employer, project or specialist Task source materials into the generic personal asset pool without scope-specific authorization.

## 3. Personal Context V0.2-R3
- VERIFIED: user explicitly approved the complete V0.2-R3 candidate.
- VERIFIED: formal local file is 01_个人上下文库/个人上下文库.md (V0.2-R3; 437 lines; APPROVED / FROZEN).
- VERIFIED: V0.2-R2 is preserved unchanged as a historical candidate.
- VERIFIED: original user-provided historical draft remains preserved.
- NOT DEPLOYED: Local Agent and ChatGPT Project Sources.
- NOT TESTED: Codex/other Agent access.

## 4. Personal Asset Library structure and first-pass inventory
- VERIFIED: local physical storage root 个人创作素材总库 exists with categorized folders and README.
- VERIFIED: separate 09_下载暂存区 exists with 01_下载中, 02_下载中断待续传 and 03_下载完成待整理.
- VERIFIED: directory-level candidate catalog exists locally with 28 candidate rows.
- VERIFIED: detailed local first-pass inventory report exists.
- VERIFIED: formal per-asset metadata CSV remains header-only; zero individual assets indexed.
- NOT DONE: no original assets moved, copied, renamed, modified or deleted.
- NOT DEPLOYED: no Local Agent, Codex or ChatGPT Project Sources connection has been tested.

## 5. First Alpha/ProRes batch
- Scope: VFX-001 four alpha cloud-swoop MOVs; VFX-002 two alpha cloud-float MOVs; VFX-004 forty-five FootageCrate dust/debris ProRes MOVs; 51 files total.
- VERIFIED: 51/51 ffprobe reads succeeded; all 51 preview thumbnails generated; HTML browser page, technical CSV and contact sheets created locally.
- VFX-001: CFHD 1920×1080, 30000/1001 fps, gbrap12le.
- VFX-002: ProRes 4444 1920×1080, 30000/1001 fps, yuva444p12le.
- VFX-004: ProRes 4444 3840×2160, 30 fps, 10 seconds, yuva444p12le.
- 51/51 sampled alpha planes were non-constant at tested frames. This is not a full-frame alpha-edge quality review.
- User-reported usability is SOURCE_REPORTED; Baotu purchase/license scope and FootageCrate account/project scope remain unverified.
- These 51 candidates are not in the formal asset index.
- Task note: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-alpha-prores-candidate-technical-preview.md (Blob 43b6f224ffcafe2ae77a4a73c8c209a543d31789).

## 6. Second ink-transition/liquid-ink batch
- Scope: VFX-005 36 MOVs in 36组4K水墨晕染转场视频素材; VFX-006 40 MP4s in the actual directory 40个水墨溶解4K视频素材 Liquid Ink Kit 25641712.
- VERIFIED: 76/76 ffprobe reads succeeded and 76/76 three-point preview strips were generated at approximately 15%, 50% and 85% of each clip.
- VFX-005: H.264 4096×2160, 60000/1001 fps, yuv420p, no Alpha; duration 2.002–3.003 seconds.
- VFX-006: H.264 3840×2160, 25 fps, yuv420p, no Alpha; duration 13.20–33.64 seconds; 20 Background + 20 Drop.
- Visual spot-check across multiple IDs:
  - VFX-005 shows black-and-white ink diffusion/edge wipes; candidate for luminance-matte transitions, not transparent Alpha overlay.
  - VFX-006 shows green-tinted liquid ink backgrounds/drops; full-frame dynamic footage, not transparent Alpha overlay. Keying/matte extraction not tested.
- A local HTML browser preview, file-level technical CSV, 36-item contact sheet, 40-item contact sheet and 76 preview strips were generated.
- The actual VFX-006 folder suffix is 25641712. The earlier catalog entry 25694909 was incorrect and has been corrected. The separate encrypted 60-dark-fluid archive uses 25694909 and must not be confused with VFX-006.
- The VFX-005 folder contains a Baotu copyright agreement stating rights remain with Baotu, template content should be modified before use, and included photography is restricted to contracted Baotu designers. This does not prove the user's purchase or specific project scope.
- The VFX-006 direct folder listing contains no separate license document. Source/purchase evidence remains unverified.
- Both groups remain PREVIEWED / RIGHTS_PENDING.
- Formal asset index remains header-only; no assets have been added.
- Local detailed note: 05_来源与版本记录/2026-12-05_水墨转场与水墨动画第二批技术核验记录.md.
- Public Task Hub note: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-ink-transitions-second-batch-technical-preview.md (Blob f79bc1c53efd1a61d5fa775523ff37a872287aed; commit af40de9cd08399ebfa0e09db14dd81f0fd64ca4f).

## 7. Third glow-transition batch — VFX-007
- Scope: 15 MOVs, Transition 01.mov through Transition 15.mov, from the source folder 15个1080P红蓝炫光转场素材.
- VERIFIED: 15/15 ffprobe reads succeeded; 15/15 are PNG codec, 1920×1080, RGBA, 29.97 fps, 30 frames, approximately 1.001001 seconds.
- VERIFIED: all 450/450 frames were decoded and Alpha-extracted for full-frame statistics.
- Full-frame Alpha results: 419/450 frames have non-constant Alpha; 15 frames are fully transparent; 16 frames are fully opaque. All 15 files contain actual non-opaque Alpha values. Five files have non-constant Alpha in every frame.
- VERIFIED: 15 checkerboard composite preview JPGs, 15 Alpha grayscale PNGs, a checkerboard contact sheet, an Alpha contact sheet, a browser preview and a 15-row file-level technical CSV were generated.
- Visual contact sheet shows warm gold, orange, red, blue/cyan and purple flares/light streaks. The set is broader than only red-blue hues.
- Use judgment: suitable candidates for short light-flare/lens-glow overlays in workflows supporting transparent video. No Premiere/After Effects import/composite test has been run. RGB edge quality and every-frame visual appearance have not been manually reviewed.
- Source folder direct listing showed no independent purchase/license document. Source and permitted-use scope remain PENDING_VERIFICATION / RIGHTS_PENDING.
- The formal asset index remains header-only; no assets have been added.
- Original 15 MOVs, descriptive MP4 and macOS sidecars were not moved, copied, renamed, modified or deleted.
- Local detailed note: 05_来源与版本记录/2026-12-05_红蓝炫光转场第三批技术核验记录.md.
- Public Task Hub note: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-glow-transitions-vfx007-full-alpha-review.md (Blob 6da8824ac2a98247ee3e7bbc99c2b1b589a8c72a; commit 92411c0e75750e076ffc07cdcbe6482d43859037).

## 8. Fourth fire-effects batch — VFX-003
- Scope: 101 numbered MP4 files (001–101) in the fire-effects candidate folder. One macOS ._ sidecar and one proxy MOV under Proxies were excluded; the proxy was not processed.
- VERIFIED: 101/101 ffprobe reads succeeded; all 101 are H.264, YUV420P, 30 fps, with no Alpha-capable pixel format and no audio stream.
- Resolution: 91 landscape 4096×2304; 10 portrait 2304×4096. Total 133,434 frames. Duration 1.3–122.9 seconds, mean 44.04 seconds; total source size 37,265,691,626 bytes (~37.27 GB).
- VERIFIED: 101/101 three-timepoint preview strips were generated at approximately 15%, 50% and 85% (303 sample frames), plus one contact sheet, one HTML browser preview and a file-level CSV.
- Visual contact-sheet review found black or near-black backgrounds in sampled frames. Observed visual families include flame walls/curtains, isolated flame tongues/columns, flowing flame ribbons, sparks/embers, fireballs/bursts and low ground-fire trails. This is a sampled visual review, not full-duration review or final per-file semantic tagging.
- Recommendation: Screen is the default first compositing test for black-background fire; Add/Linear Dodge is an optional stronger highlight treatment for sparks/bursts, with overexposure control.
- A representative sample from 001_FumingLegacy.mp4 has Screen and Add checkerboard-composite comparison images. Browser CSS Screen rendering is a preview aid only.
- No Premiere/After Effects import/compositing test or full RGB edge-quality review has been performed.
- Source directory listing showed no independent purchase/license record. Source, ownership and permitted-use scope remain PENDING_VERIFICATION / RIGHTS_PENDING.
- Formal asset index remains header-only; no assets were added. Original MP4s, sidecar and proxy were not moved, copied, renamed, modified or deleted.
- Local technical report: 05_来源与版本记录/2026-12-05_火焰燃烧特效第四批技术核验记录.md.
- Local preview directory: 02_个人素材资产库/候选预览/2026-12-05_火焰燃烧特效第四批/.
- Public Task Hub note: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-vfx003-fire-effects-fourth-batch-technical-preview.md (Blob 91a0dcbc64aa04ea81cccc22277a811ab27e3ca7; commit 8195dba8b0befc512419f403fb1eb92563bbfd1e).

## 9. Brush/brushstroke candidate batch — paused
- User confirmed that the brush/brushstroke batch previously observed has not finished downloading and explicitly instructed that it not be processed yet.
- Do not inspect, open, test, copy, move, rename, edit, delete or index this batch.
- Leave the original folder and files unchanged.
- Re-inventory only after the user confirms downloading is complete.
- Public pause note: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-brush-assets-download-incomplete-pause.md (Blob b2e13196ebe08f581b3eaf052f2863a9ecc041a0).

## 10. Local records
- Personal Context: 01_个人上下文库/个人上下文库.md (V0.2-R3; APPROVED / FROZEN).
- Personal Asset Library README: 02_个人素材资产库/README.md.
- Formal asset index: 02_个人素材资产库/资产索引.csv (header only).
- Directory-level candidate catalog: 02_个人素材资产库/候选素材目录清单.csv (28 candidate rows; VFX-003, VFX-005, VFX-006 and VFX-007 updated).
- Alpha/ProRes preview directory: 02_个人素材资产库/候选预览/2026-12-05_Alpha与ProRes特效首批/.
- Ink preview directory: 02_个人素材资产库/候选预览/2026-12-05_水墨转场与水墨动画第二批/.
- Glow preview directory: 02_个人素材资产库/候选预览/2026-12-05_红蓝炫光转场第三批/ (15 composite previews, 15 Alpha mattes, 2 contact sheets, HTML, CSV).
- Fire preview directory: 02_个人素材资产库/候选预览/2026-12-05_火焰燃烧特效第四批/ (101 three-timepoint strips, contact sheet, HTML, CSV, Screen/Add sample comparisons).
- First-pass inventory report: 05_来源与版本记录/2026-12-05_个人素材资产库首轮素材盘点报告.md.
- Ink technical review report: 05_来源与版本记录/2026-12-05_水墨转场与水墨动画第二批技术核验记录.md.
- Glow technical review report: 05_来源与版本记录/2026-12-05_红蓝炫光转场第三批技术核验记录.md.
- Fire technical review report: 05_来源与版本记录/2026-12-05_火焰燃烧特效第四批技术核验记录.md.
- Local Task root README: README.md.
- VFX-010 local technical report: 05_来源与版本记录/2026-12-05_VFX-010_电影胶片边框素材技术核验记录.md.
- VFX-010 local preview directory: 02_个人素材资产库/候选预览/2026-12-05_VFX-010电影胶片边框素材/ (25 thumbnails, contact sheet, HTML, technical CSV, Alpha CSV).
- VFX-010 local candidate catalog and Personal Asset Library README were updated and read back.
- VFX-013 local technical report: 05_来源与版本记录/2026-12-05_VFX-013_宇宙空间星空背景技术核验记录.md.
- VFX-013 local preview directory: 02_个人素材资产库/候选预览/2026-12-05_VFX-013宇宙空间星空背景/ (three accurate sampled frames, contact sheet, HTML, technical CSV).
- VFX-013 local candidate catalog and Personal Asset Library README were updated and read back.
- CHAR-001 local first-pass report: 05_来源与版本记录/2026-12-05_CHAR-001_角色参考素材首轮结构与样本盘点.md.
- CHAR-001 local preview directory: 02_个人素材资产库/候选预览/2026-12-05_CHAR-001角色参考首轮样本/ (11 sample previews, contact sheet, HTML, technical CSV).
- CHAR-001 candidate catalog and Personal Asset Library README were updated and read back. No original character images or prompt files were changed.
- CHAR-001 directory map: 02_个人素材资产库/候选预览/2026-12-05_CHAR-001角色参考首轮样本/CHAR-001_目录分类映射.csv (60 directory rows, 12 top-level directories: 11 character collections plus one ancillary DOCX-only directory).
- CHAR-001 image/prompt sample table: CHAR-001_图片提示词对应抽样核验.csv (two xianxia individual-prompt pairs plus one Chinese 3D grouped-prompt first-entry observation; all OBSERVED_ONCE).
- Free vector/code-animation asset batch is staged in Mac 的 Downloads/个人AI素材库_免费矢量与代码动画素材_首批/; user explicitly confirmed this location is acceptable while the external drive is unavailable. The batch is limited to vector icons/UI, small animated icons, code-driven UI effects and sci-fi HUD. It does not contain a meaningful 3D collection and is not a complete asset library for varied video production. Full visual QA and application-import tests remain incomplete. See notes: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-free-vector-code-animation-assets-first-download.md and tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-free-asset-library-scope-quality-gap-assessment.md.
- Subsequent 3D/VFX batch: 11 Poly Haven models, 6 PBR materials and 6 HDRIs (23 assets, 94 source files, 789.57 MiB); all source files passed API MD5 checks, 17 Blender projects and 6 HDRIs passed file-header checks, and all 23 assets were opened/rendered in Blender 4.3.2. See local 3D README, CSV/JSON manifest, validation report and searchable HTML gallery under Mac Downloads/个人AI素材库_免费矢量与代码动画素材_首批/05_三维影视资产/.
- Quaternius free Standard downloads: Universal Base Characters contains two actual free base characters (male/female), 112 extracted files; Universal Animation Library 2 free Standard package imported 43 actions, 13 extracted files. Both package licenses state CC0. Male/female rigs have 65 bones; exact 65-bone name-set match with UAL2 animation rig was verified. Walk_Carry_Loop was directly assigned to the male character and frame 20 rendered. Only this one character/action pair is tested; the free package is stylized/game-ready, not photoreal. Derived .blend files, action CSV and reports are retained locally under 04_角色与动作/Quaternius/.
- Mixkit VFX batch: 7 item-level Free License clips, all 1080p H.264 MP4, 429.13 MiB; SHA-256, MP4 signature and ffprobe checks passed. All have no Alpha and no audio. Commercial use is allowed in finished projects, but raw-item redistribution as stock/in a tool/template/source package is prohibited. Keep raw files private and use only in finished productions. Local README, license summary, CSV/JSON verification report and HTML gallery are under 06_VFX合成素材/01_Mixkit_免费商业授权/.
- Root Downloads README and HTML overview, 3D HTML gallery and VFX HTML gallery were created and read back. The external drive remains unavailable; all new resources stay in the user-approved Downloads staging directory. No formal asset index, Project Sources, Codex or Agent deployment was performed.
- Detailed batch note: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-polyhaven-quaternius-mixkit-free-asset-batch.md (Blob 3655d5b573c18b38b124b0a6656681d2a12ae675).
- Poly Haven combined 3D inventory: 28 assets / 149 source files / 16 models / 6 PBR / 6 HDRI / 28 local previews; combined size 1,280.50 MiB (1.25 GiB). Consolidated local report: 05_三维影视资产/PolyHaven_全部批次合并核验报告.json; the 3D HTML gallery now contains 31 cards (28 Poly Haven previews + 2 Quaternius characters + 1 action test).
- Second Poly Haven batch: five architecture/environment/transport/prop models (Dutch ship, large castle door, modular fort, modular urban apartments facade, vintage grandfather clock), 55 files, all MD5-verified. Four .blend projects opened/rendered in Blender 4.3.2; the grandfather-clock .blend is newer than 4.3.2, so its same-asset GLTF fallback was imported/rendered. All five assets have local previews. GitHub note: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-polyhaven-3d-architecture-environment-expansion.md (Blob 574650bb91c6c38f6553aef3b8b6c79d9a9674e3; commit b3521dac3c389c28e3735344f69010897124d7b2).
- Consolidation note: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-polyhaven-28-asset-consolidation-and-gallery.md (Blob 5b85938a1ae30b3660dc9c07921666c884140c24; commit 318ef9cad7df2dfe9aacaf3f0ee37d774885d6b6).
- VFX-011 purchase report remains SOURCE_REPORTED; user decided to skip further evidence recovery. Prior ZIP copies and read-only inventory remain preserved.
- No private absolute local paths, raw source assets or detailed personal-context body are published to the PUBLIC Task Hub.

## 11. Outstanding work and next phase
1. Expand 3D with selected vegetation/environment assets and a higher-quality photorealistic human/wardrobe route. Keep stylized/game-ready Quaternius assets separate from photoreal film assets.
2. Add selected ambientCG PBR materials and representative Blender demo scenes; prioritize assets that fill real category gaps rather than mass-downloading large libraries.
3. Expand professional VFX: prioritize 4K ProRes 4444/EXR/PNG-sequence Alpha assets, particles, smoke, fire, atmospheric effects and transitions. Verify item-level commercial terms. FX Elements may require account/newsletter access; do not fabricate access or download subscription-only files.
4. Complete the first 2D vector/HUD/code-animation batch: verify Line MD icon count, copy its MIT LICENSE locally, create the Chinese resource manifest/license-attribution CSV and searchable local preview gallery.
5. Add stock footage, sound effects/ambience/music, typography, LUT/grading and editing/compositing templates as separate categories.
6. Keep Mixkit raw MP4s private. They may be used in finished productions under the Free License, but must not be redistributed as raw stock, exposed as a downloadable third-party tool/template or included in a redistributable source package.
7. Maintain category-specific manifests and preview browsers. Root, 3D and VFX galleries exist; 2D gallery remains pending. Keep per-asset source/license/format/quality/software compatibility fields.
8. Do not add assets to the formal asset index until provenance, rights/attribution and representative visual/technical QA are reviewed. Do not claim Project Sources, Codex or Agent deployment.
9. Keep the current Mac Downloads staging location; the user explicitly confirmed it is acceptable while the external drive remains unavailable. Do not block on external-drive recovery.
10. After the new asset batches and preview work stabilize, resume DES-001 design source files with read-only directory structure and file-type counts; exclude incomplete TIFF downloads and do not open or modify unfinished files.
11. Keep CHAR-001 image/prompt correspondence observations at OBSERVED_ONCE only; do not infer full-collection mapping. Preserve originals and do not deduplicate automatically.
12. Evaluate broader CHAR-001 hash-based dedup separately. 707 filenames contain duplicate markers, but only three sample pairs were hash-verified; do not delete, merge or rename originals.
13. VFX-011 is SKIPPED_BY_USER; do not resume purchase-proof recovery or preview/import work unless the user explicitly reopens it.
14. Keep VFX-008, VFX-009 and VFX-012 blocked for commercial use due to their LookAE non-commercial restrictions unless separate original licenses are produced.
15. Keep VFX-014 unknown-format and VFX-015 encrypted archives untouched; do not attempt to bypass encryption.
16. Keep third-party items RIGHTS_PENDING and out of the formal asset index until permitted-use scope is established.
17. Keep music, third-party voice samples, reference videos, company/client/project assets and separate Task assets segregated.
18. Leave incomplete brush/brushstroke downloads untouched until the user confirms the download is complete.
19. Later register specialist Skills by reference and validate ChatGPT/Codex access separately.

## 12. Protection requirements
- Keep Personal Context V0.2-R3 read-only and frozen; later changes require V0.2-R4 or later.
- Preserve all historical context drafts and previous handoffs.
- Preserve original media files and their paths; no bulk migration or cleanup.
- Do not touch incomplete downloads or encrypted archives.
- Do not use LookAE learning-only assets in commercial work without separate original licenses.
- VFX-011 is skipped at the user's direction; do not spend more time recovering its purchase record unless the user explicitly reopens it.
- VFX-010 remains PREVIEWED / RIGHTS_PENDING; do not mark it as commercially cleared or add it to the formal asset index.
- CHAR-001 remains STRUCTURE_REVIEWED / SAMPLE_PREVIEWED / RIGHTS_PENDING / DEDUP_PENDING; do not bulk-open, move, rename, delete or merge its original files.
- Three byte-identical sample pairs are recorded only as duplicate candidates; preserve all copies until separately authorized.
- CHAR-001 image/prompt correspondence samples are OBSERVED_ONCE only; do not claim complete mapping based on three samples.
- Free vector/code-animation downloads remain staged in Downloads only until the external asset-library volume is mounted and a verified copy is made. Preserve original tarballs/ZIPs and package LICENSE files.
- Vinish CC BY 4.0 assets require attribution; CraftPixel assets may not be redistributed as a raw pack. Do not merge license scopes.
- Do not upload Personal Context body, detailed personal facts, private local paths or sensitive asset details to the PUBLIC Task Hub.
- Employer, client, brand and project-specific assets remain excluded by default unless explicit permission covers the specific cross-Task use.
- Do not merge/rebase/force-push the diverged Task branch without separate review.
- Do not claim Local Agent, Codex, other Agent or ChatGPT Project Sources deployment.
- Preserve the five second-batch Poly Haven originals and all texture/GLTF fallback dependencies. The vintage grandfather-clock .blend is a verified download but is newer than Blender 4.3.2; do not replace or overwrite it. Use the separately downloaded GLTF fallback in Blender 4.3.2.
- The consolidated Poly Haven count is 28 assets / 149 source files; the first-batch and second-batch reports remain separate historical evidence, with PolyHaven_全部批次合并核验报告.json as the local combined summary.
- Mixkit Free License clips may be used in finished productions, but raw MP4s must remain private; do not redistribute them as stock, as a raw asset bundle, inside a tool/template for third parties, or with source files.
- Quaternius downloads are only the public free Standard packages; do not assume access to or license for the paid Source pack. Keep stylized/game-ready character assets separate from photoreal film assets. The 43-action count is the actual free Standard import result; only one action/character pairing has been tested.
- Poly Haven assets are CC0; retain each asset's source/license metadata and do not confuse local API downloads with live API deployment.
- Keep the new 3D/VFX downloads in the user-approved Downloads staging directory. Do not migrate, rename or merge them into the formal asset library until the external drive is available and a separate copy verification is completed.

## 13. New-chat takeover instructions
Continue PERSONAL-AI-FOUNDATION-001 in ChatGPT Project 全领域专家. Read current main governance and current PROJECT_REGISTRY, then this Task README, latest notes and R29 handoff on the Task branch; preserve branch divergence and do not merge/rebase without review. R28 and earlier handoffs remain historical. Verify current Blob SHAs and branch comparison before any further write. Read the private local Task README, frozen Personal Context V0.2-R3, Personal Asset Library README/CSV, candidate catalog, first-pass report and the Alpha/ProRes, ink, glow, fire, VFX-010, VFX-013 and CHAR-001 preview directories, including CHAR-001_目录分类映射.csv and CHAR-001_图片提示词对应抽样核验.csv. Also inspect the user-approved Mac Downloads staging directory 个人AI素材库_免费矢量与代码动画素材_首批/: root README/HTML, first 2D vector/UI/HUD packages, 05_三维影视资产/ (Poly Haven combined 28 assets / 149 source files / 16 models / 6 PBR / 6 HDRI / 28 previews; first and second batch reports; 31-card HTML gallery; Quaternius free character/action packages and derived Blender files), and 06_VFX合成素材/01_Mixkit_免费商业授权/ (seven 1080p H.264 clips, per-item source/rights records and VFX gallery). Use notes/2026-12-05-polyhaven-quaternius-mixkit-free-asset-batch.md, notes/2026-12-05-polyhaven-3d-architecture-environment-expansion.md and notes/2026-12-05-polyhaven-28-asset-consolidation-and-gallery.md as evidence. Treat V0.2-R3 as approved/frozen. The broader Personal Asset Library remains incomplete: first 2D batch needs manifest/Line MD license/gallery; 3D needs more vegetation/environment and photorealistic character/wardrobe assets; one grandfather-clock .blend requires the GLTF fallback in Blender 4.3.2; Mixkit clips have no Alpha and must remain private raw assets; high-quality 4K ProRes/EXR VFX, stock footage, audio, typography, LUTs and editing templates remain future work. All new resources remain in Downloads because the external drive is unavailable; no formal asset index, external-drive migration, Project Sources or Agent deployment has occurred. VFX-011 remains skipped by user decision. Preserve original assets, ZIPs, tarballs, FBX, BLEND files, private local paths and all Task boundaries.

## 14. Poly Haven second-batch and consolidated 3D inventory (2026-12-05)

- Combined Poly Haven inventory: 28 assets = 16 models + 6 PBR materials + 6 HDRIs; 149 source files; 1,280.50 MiB (1.25 GiB); all 149 source files passed API MD5 verification.
- First batch: 11 models + 6 PBR + 6 HDRIs, 94 files, 23 previews.
- Second batch: five models, 55 files, 5 Blend files and 45 texture/dependency files plus the grandfather-clock GLTF fallback and four dependencies. All 55 files passed MD5 verification.
- Second-batch models: Dutch ship, large castle door, modular fort, modular urban apartments facade and vintage grandfather clock.
- Four second-batch .blend files opened/rendered in Blender 4.3.2. The fifth .blend was saved in a newer version; its same-asset GLTF fallback imported/rendered successfully. All five assets have local previews.
- Total Poly Haven previews: 28. Local 3D gallery: 31 cards, adding two Quaternius character previews and one action-test preview.
- Local combined report: 05_三维影视资产/PolyHaven_全部批次合并核验报告.json. First- and second-batch source reports remain preserved separately.
- This expands the starter library but does not complete the requested coverage of photorealistic people, vegetation, full architecture, vehicles, scenes, professional VFX, footage or audio.
