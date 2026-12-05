# HANDOFF｜PERSONAL-AI-FOUNDATION-001｜R28｜2026-12-06

## 1. Task identity
- Task ID: PERSONAL-AI-FOUNDATION-001
- ChatGPT Project: 全领域专家
- Task name: 个人AI上下文与创作资产基础系统
- Originating chat title: NOT PROVIDED
- Current stage: PERSONAL_CONTEXT_V0.2-R3_APPROVED_AND_FROZEN; PERSONAL_ASSET_STORAGE_ROOT_CREATED; DOWNLOAD_STAGING_AREA_CREATED; PRIMARY_MEDIA_ROOT_FIRST_PASS_SCANNED; CANDIDATE_DIRECTORY_CATALOG_CREATED; ALPHA_PRORES_FIRST_BATCH_TECHNICALLY_VERIFIED; INK_TRANSITIONS_SECOND_BATCH_TECHNICALLY_VERIFIED; GLOW_TRANSITIONS_THIRD_BATCH_TECHNICALLY_VERIFIED; FIRE_EFFECTS_FOURTH_BATCH_TECHNICALLY_SCANNED; VFX010_FILM_FRAME_OVERLAYS_TECHNICALLY_VERIFIED; 25_VFX010_PREVIEWS_GENERATED; VFX013_SPACE_BACKGROUND_TECHNICALLY_VERIFIED; VFX013_ONE_FILE_THREE_ACCURATE_PREVIEWS; VFX011_SKIPPED_BY_USER; CHAR001_STRUCTURE_INVENTORIED; CHAR001_11_SAMPLE_PREVIEWS_GENERATED; CHAR001_4_PROMPT_SAMPLES_REVIEWED; CHAR001_3_DUPLICATE_PAIRS_HASH_VERIFIED; CHAR001_CATEGORY_MAP_CREATED_60_DIRS; CHAR001_12_TOP_LEVEL_DIRS; CHAR001_3_IMAGE_PROMPT_SAMPLES_OBSERVED_ONCE; FREE_VECTOR_CODE_ANIMATION_ASSETS_DOWNLOADED; FIRST_BATCH_SCOPE_LIMITED_TO_VECTOR_UI_HUD_CODE_ANIMATION; QUALITY_QA_INCOMPLETE; FULL_VIDEO_ASSET_LIBRARY_INCOMPLETE; POLYHAVEN_28_ASSETS_TOTAL / 17_DISTINCT_NATURE_ENVIRONMENT_ASSETS_REPORTED / POLYHAVEN_SECOND_BATCH_5_MODELS_55_FILES_MD5_VERIFIED / QUATERNIUS_43_ACTIONS / GRAB3D_JUNGLE_EXPLORER_GLB_IMPORTED_AND_RENDERED / ARA_MAKEHUMAN_BOOTSTRAP_PAUSED / PHOTOREALISTIC_DIGITAL_HUMAN_NOT_YET_VERIFIED / DOWNLOADS_STAGING_APPROVED; DOWNLOADS_LOCATION_APPROVED_BY_USER; 268_CANDIDATE_ASSETS_PREVIEWED
- Status: PERSONAL_CONTEXT_FROZEN / ALPHA_PRORES_BATCH_51_PREVIEWED / INK_BATCH_76_PREVIEWED / GLOW_BATCH_15_FULL_ALPHA_SCANNED / FIRE_BATCH_101_PREVIEWED / VFX010_25_FILES_TECHNICALLY_VERIFIED / VFX010_25_PREVIEWS_GENERATED / VFX013_4K_SPACE_BACKGROUND_40S_TECHNICALLY_VERIFIED / VFX013_3_ACCURATE_PREVIEWS_GENERATED / VFX011_SKIPPED_BY_USER / CHAR001_5063_FILES_STRUCTURE_INVENTORIED / CHAR001_11_SAMPLE_PREVIEWS_GENERATED / CHAR001_4_PROMPT_SAMPLES_REVIEWED / CHAR001_3_DUPLICATE_PAIRS_HASH_VERIFIED / CHAR001_CATEGORY_MAP_CREATED_60_DIRS / CHAR001_12_TOP_LEVEL_DIRS / CHAR001_3_IMAGE_PROMPT_SAMPLES_OBSERVED_ONCE / FREE_VECTOR_CODE_ANIMATION_ASSETS_DOWNLOADED / FIRST_BATCH_SCOPE_LIMITED / VISUAL_QA_INCOMPLETE / FULL_VIDEO_ASSET_LIBRARY_INCOMPLETE / POLYHAVEN_28_ASSETS / 5_NEW_3D_MODELS / 55_FILES_MD5_VERIFIED / 5_BLENDER_PREVIEWS / QUATERNIUS_43_ACTIONS / MIXKIT_7_VFX_CLIPS / DOWNLOADS_LOCATION_APPROVED / BLACK_BACKGROUND_OBSERVED / SCREEN_BLEND_RECOMMENDED / SOURCE_AND_RIGHTS_PENDING / BRUSH_BATCH_PAUSED / NO_ASSETS_INDEXED / NO_MIGRATION / NOT_DEPLOYED
- Last verified: 2026-12-05
- Task Hub: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Branch: feat/personal-ai-foundation-001-2026-12-05
- Branch remains DIVERGED from main. Last branch comparison before the 3D expansion note and R27 update: 121 ahead / 26 behind. Recheck after the snapshot/README commits and before any branch integration. No merge, rebase, force-push or history rewrite performed.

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
- Human asset route research and local candidate test completed. Existing Digital Reality Lab / Quaternius assets were read directly: Isabella 67-bone rig has no bundled actions; Quaternius retarget maps only 51 of 65 names to the DLR rig (14 unmapped), partial only; Full Body A-Pose Sample 02 is not rigged (0 armatures). These do not close the cinematic photorealistic-human gap.
- Existing Poly Haven nature batches were discovered before any new nature download: 9 environment assets (58 files, 350,101,954 bytes; all MD5 verified; 9/9 Blender 4.3.2 previews, 0 missing linked textures) and 10 vegetation assets. Two IDs overlap (fern_02, moss_01), yielding 17 distinct assets. The vegetation preview report shows flower_gazania has 9 missing active textures; it remains not fully passed.
- Grab3D Jungle Explorer candidate: CC0 1.0; official disclosure says Meshy AI generated the base mesh and textures, then cleaned/scaled/textured in Blender. Rigged GLB downloaded (14,314,540 bytes; SHA-256 b3c869c2f9c1f7c9b043e015455262b6dffa834ffbc29ed30e44ffe7bc0fa332) and Blend downloaded (14,866,842 bytes; SHA-256 53a4280345f53049f26923c5c99633682f3a10b4b44b1f760a5fb1842e8fed99). Blend file is newer than Blender 4.3.2 and did not open. GLB imported and rendered in Blender 4.3.2: one character mesh, 182,658 vertices, 300,000 polygons, 24-bone armature, walk/run actions, 2048 embedded textures, zero missing linked textures. Static and walk frame-12 previews rendered. Quality assessment: stylized/high-detail game character, not photorealistic digital human; no facial BlendShapes. Source, LICENSE.txt, manifest, metadata and previews stored in 07_写实人物生成器; gallery card added and checked.
- Ara 3D Gen / MakeHuman route: 59MB source ZIP downloaded; npm ci passed; MakeHuman source data fetched via codeload and unpacked. Source code MIT; project asset license file declares MakeHuman base mesh, morph targets, skeleton, skins, eyes, hair and clothing CC0 1.0; CMU mocap has separate no-resale conditions. Official setup-assets requires ~280MB system assets; download was too slow (only a few MB after ~47 seconds) and was paused. No Ara-generated character or Blender validation exists. Project documentation's 900+ morph targets, 219 sliders, 20 photo-based skins, high-detail geometry, clothes/hair and auto-rig are SOURCE_REPORTED, not verified locally.
- Local 3D README, root staging README, 07_写实人物生成器 README / 来源与授权 / asset_metadata.json and resource gallery were updated and read back. Both candidate previews exist; JSON metadata/import report parse; gallery HTML parser passed and no referenced preview images are missing.
- New Task Hub note: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-06-human-asset-route-and-grab3d-candidate-test.md (Blob 7629e82797fb47f62f4a042cac4d9d5a43be4fb2).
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
- VFX-011 purchase report remains SOURCE_REPORTED; user decided to skip further evidence recovery. Prior ZIP copies and read-only inventory remain preserved.
- No private absolute local paths, raw source assets or detailed personal-context body are published to the PUBLIC Task Hub.

## 11. Outstanding work and next phase
1. Continue the genuinely photorealistic human route. Resume Ara/MakeHuman if the system asset bootstrap can complete; otherwise compare permissively licensed human scans and generator routes. Do not treat Grab3D Jungle Explorer as a photorealism pass.
2. For each human candidate, separately evaluate face close-up, skin, eyes, teeth, hair, clothing, hands, body topology, Rig, facial expressions, mocap/animation, Blender import and commercial license. Polygon count alone is not a realism criterion.
3. Fix or re-download flower_gazania's nine missing active textures only after checking official API dependencies; retain the failed preview report as history.
4. Avoid more nature downloads for now: 17 distinct existing nature/environment assets provide a useful initial base. Build a small Blender environment scene from existing assets to test scale, scatter, camera composition, lighting, performance and render cost before expanding.
5. Complete first-batch vector/HUD/code-animation manifest, license/attribution CSV and HTML browser; verify Line MD icon count and local MIT LICENSE copy.
6. Keep current Mac Downloads staging location; user approved it while external drive is unavailable. Do not wait for external drive recovery.
7. Do not add packages to formal asset index until rights/attribution and representative visual/technical QA are reviewed. No Project Sources/Codex/Agent deployment claim.
8. After asset batches and preview work stabilize, resume DES-001 design source files with read-only structure/file-type counts; exclude incomplete TIFF downloads and do not open/modify unfinished files.
9. Keep CHAR-001 image/prompt correspondence observations OBSERVED_ONCE only; do not infer full-collection mapping. Preserve originals and do not deduplicate automatically.
10. VFX-011 remains SKIPPED_BY_USER / RIGHTS_UNVERIFIED / NOT_PREVIEWED. Do not reopen unless user asks.
11. Keep VFX-008, VFX-009 and VFX-012 blocked for commercial use while LookAE non-commercial restrictions remain unresolved.
12. Keep VFX-014 unknown-format and VFX-015 encrypted archives untouched; do not bypass encryption.
13. Keep third-party items RIGHTS_PENDING and out of the formal asset index until permitted-use scope is established.
14. Keep music, third-party voice samples, reference videos, company/client/project assets and separate Task assets segregated.
15. Preserve incomplete brush/brushstroke downloads untouched until user confirms the download is complete.
16. Later register specialist Skills by reference and validate ChatGPT/Codex access separately.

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
- Free vector/code-animation downloads and the new 3D expansion remain in the current Mac Downloads staging location, as approved by the user. Do not wait for external drive recovery. Preserve original tarballs/ZIPs, Blender projects, GLTF files, textures and package LICENSE/attribution records.
- Vinish CC BY 4.0 assets require attribution; CraftPixel assets may not be redistributed as a raw pack. Do not merge license scopes.
- Do not upload Personal Context body, detailed personal facts, private local paths or sensitive asset details to the PUBLIC Task Hub.
- Employer, client, brand and project-specific assets remain excluded by default unless explicit permission covers the specific cross-Task use.
- Do not merge/rebase/force-push the diverged Task branch without separate review.
- Do not claim Local Agent, Codex, other Agent or ChatGPT Project Sources deployment.

## 13. New-chat takeover instructions
Continue PERSONAL-AI-FOUNDATION-001 in ChatGPT Project 全领域专家. Read current main governance and PROJECT_REGISTRY, then Task README, latest notes and R28 handoff from the Task branch. Verify Blob SHAs and branch divergence. Read private local Task README, frozen Personal Context V0.2-R3, Personal Asset Library README/CSV, candidate catalog, first-pass report, Alpha/ProRes, ink, glow, fire, VFX-010, VFX-013 and CHAR-001 preview directories, including CHAR-001_目录分类映射.csv and CHAR-001_图片提示词对应抽样核验.csv. Inspect Mac Downloads staging and free vector/code-animation note. For 3D, read 05_三维影视资产/README.md, Poly Haven first/second batch manifests, both nature environment reports and vegetation report, Quaternius report, Digital Reality Lab Isabella and Full Body A-Pose sample reports, Mixkit VFX report, and 07_写实人物生成器/README.md plus license, metadata, Ara setup status and previews. User approved Downloads as current location; do not wait for external drive. Poly Haven: 28 assets (16 models, 6 PBR, 6 HDRI), 149 source files, 1,342,633,370 bytes. Nature/environment: 17 distinct IDs across two batches; flower_gazania has nine missing active textures. Grab3D Jungle Explorer is CC0 and imported/rendered, but is AI-assisted, stylized/game-like, 24 bones, walk/run, no facial blendshapes; not photorealistic. Ara 3D Gen source/npm setup done; MakeHuman source fetched; ~280MB system assets bootstrap paused due slow download; no generated character yet. DLR Isabella is rigged but lacks actions; Quaternius retarget only partial. No formal indexing, Project Sources or Agent deployment. Preserve all originals, rights records, source assets and Task boundaries.
