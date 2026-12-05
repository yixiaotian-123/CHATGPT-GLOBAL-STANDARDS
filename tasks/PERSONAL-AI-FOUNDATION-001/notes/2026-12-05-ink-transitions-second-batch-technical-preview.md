# Ink Transitions and Liquid Ink — Second-Batch Technical Review

- Task ID: PERSONAL-AI-FOUNDATION-001
- ChatGPT Project: 全领域专家
- Date: 2026-12-05
- Status: VERIFIED / CANDIDATE_PREVIEWS_GENERATED / SOURCE_REPORTED / RIGHTS_PENDING / NOT_INDEXED

## Scope and source directories
- VFX-005: 36 4K ink-diffusion transition MOVs in the directory 36组4K水墨晕染转场视频素材. A Baotu copyright agreement DOC is present.
- VFX-006: 40 Liquid Ink MP4s in the actual directory 40个水墨溶解4K视频素材 Liquid Ink Kit 25641712: 20 Background + 20 Drop.
- Correction: the local candidate catalog had incorrectly recorded suffix 25694909 for VFX-006. The actual observed directory suffix is 25641712. The separate 60-dark-fluid encrypted archive has suffix 25694909 and is a different candidate.

## File-level technical results
- VFX-005: 36/36 ffprobe successful; H.264; 4096×2160; 60000/1001 fps; yuv420p; no Alpha; duration 2.002–3.003 seconds; total size 238,155,231 bytes.
- VFX-006: 40/40 ffprobe successful; H.264; 3840×2160; 25 fps; yuv420p; no Alpha; duration 13.20–33.64 seconds; total size 988,757,569 bytes.
- 76/76 three-point preview strips generated from approximately 15%, 50%, and 85% of each source clip.

## Visual review and intended use
- VFX-005 shows black-and-white ink diffusion/edge wipes. It is a full-frame H.264 clip, not an alpha overlay. It may be tested as a luminance matte/transition source in editing software.
- VFX-006 shows green-tinted liquid ink backgrounds and drops. It is full-frame footage, not an alpha overlay. It may be used as a dynamic background; isolating the ink would require separate keying/matte tests, not yet performed.
- Multiple IDs from both groups were visually spot-checked using the three-point preview strips. The complete runtime of all 76 clips has not been manually watched.

## Preview deliverables
- Local preview directory: 02_个人素材资产库/候选预览/2026-12-05_水墨转场与水墨动画第二批/
- 76 file-level technical records in 水墨素材第二批_76条技术核验与预览索引.csv.
- Browser preview in 水墨素材第二批_预览目录.html.
- Contact sheets: VFX-005_36条水墨晕染联系表.jpg and VFX-006_40条LiquidInk联系表.jpg.
- 76 individual three-point preview strips across the two category subfolders.
- Local detailed note: 05_来源与版本记录/2026-12-05_水墨转场与水墨动画第二批技术核验记录.md.

## Rights and asset-index status
- The user says the materials are usable. Record as SOURCE_REPORTED / USER_REPORTED_PERMISSION.
- The VFX-005 Baotu agreement states copyright remains with Baotu, template content should be modified before use, and included photography is for contracted Baotu designers only. The document does not establish the user's purchase record, account authorization or company/client project scope.
- The VFX-006 direct folder listing contains no separate license document; source and purchase evidence remain unverified.
- Both groups remain PREVIEWED / RIGHTS_PENDING. No asset is added to the formal per-asset index.
- The formal asset CSV remains header-only.

## Protection
- No original video or copyright agreement was moved, copied, renamed, modified or deleted.
- No extraction, installation, color-keying, luminance-matte compositing or full-runtime QC was performed.
- The brush/brushstroke batch previously confirmed incomplete remains paused and untouched.

## Next priorities
1. Review VFX-007: 15 red/blue glow transition MOVs, verify Alpha and generate previews.
2. Review VFX-003: approximately 101 fire-effect MP4s; focus on backgrounds, blend/keying behavior and representative previews.
3. Review AE/MOGRT templates only after checking archive contents and purchase/license evidence. Do not install plugins or execute project files.
4. Keep the formal asset index empty until each item passes source, ownership, sensitivity and permitted-use checks.
