# VFX-003 Fire Effects — Fourth Batch Technical Review

- Task ID: PERSONAL-AI-FOUNDATION-001
- ChatGPT Project: 全领域专家
- Date: 2026-12-05
- Status: VERIFIED / 101_FILES_PROBED / 303_SAMPLE_FRAMES_PREVIEWED / BLACK_BACKGROUND_OBSERVED / SCREEN_BLEND_RECOMMENDED / RIGHTS_PENDING / NOT_INDEXED

## Scope and count
- Candidate: VFX-003, 101 numbered MP4 files (001–101) in the fire-effects candidate directory.
- One macOS ._ metadata sidecar and one proxy MOV under Proxies were excluded from the 101-file count. The proxy was not processed.
- Original media, sidecar and proxy were not moved, copied, renamed, modified or deleted.

## File-level technical scan
- 101/101 ffprobe reads succeeded.
- 101/101 H.264, YUV420P, 30 fps.
- 0/101 have an Alpha-capable pixel format; this is not a transparent-video pack.
- Resolution: 91 landscape 4096×2304; 10 portrait 2304×4096.
- Total frames: 133,434.
- Duration: 1.3–122.9 seconds; mean 44.04 seconds.
- Duration bands: 13 under 10s; 21 from 10–30s; 38 from 30–60s; 29 over 60s.
- 0/101 audio streams.
- Total source size: 37,265,691,626 bytes (~37.27 GB).

## Visual previews and background review
- Three sample frames per clip were extracted at approximately 15%, 50% and 85%, for 303 sample frames.
- 101/101 three-point preview strips were generated.
- A 101-item contact sheet and a browser preview page were generated. The HTML page displays filenames, resolution, duration, frame count, file size and raw sample strips.
- Visual review of the contact sheet found black or near-black backgrounds in the sampled frames, with fire/flame/ember highlights over them. This is based on three sampled timepoints per clip, not full-duration or frame-by-frame visual review.
- Observed visual families include broad flame walls/curtains, isolated flame tongues and vertical columns, flowing/ribbon-like flames, sparks/embers/particles, fireballs/bursts, and low horizontal/ground fire trails. These are preliminary visual families, not final per-file semantic tags.

## Compositing recommendation
- Default first test: Screen blend mode. Black backgrounds are largely suppressed while the flame highlights remain.
- Optional comparison: Add/Linear Dodge for selected sparks, hot highlights or bursts; control overexposure and highlight clipping.
- A representative three-timepoint sample from 001_FumingLegacy.mp4 was composited over a grayscale checkerboard using Screen and Add; both comparison images are included in the local preview directory.
- The browser preview also includes a CSS Screen blend simulation. This is a visual aid, not an NLE compatibility test.
- No Premiere, After Effects or other named editor import/playback/compositing test has been performed. RGB edge quality and black-level residue have not been fully reviewed.

## Local deliverables
- Local preview directory: 02_个人素材资产库/候选预览/2026-12-05_火焰燃烧特效第四批/
- VFX-003_101条火焰特效浏览器预览.html
- VFX-003_101条火焰特效逐文件技术核验.csv
- VFX-003_101条火焰特效原始三时点联系表.jpg
- 101 per-file three-timepoint preview strips.
- VFX-003_001_Screen滤色合成示例.jpg
- VFX-003_001_Add相加合成示例.jpg
- Detailed local report: 05_来源与版本记录/2026-12-05_火焰燃烧特效第四批技术核验记录.md.

## Rights and asset-index status
- The source directory listing did not show an independent purchase record or license document. Source, ownership and permitted-use scope remain unverified.
- Keep RIGHTS_PENDING. Do not infer personal, commercial, employer or client-project reuse permission from local file presence.
- Candidate preview only; no entry was added to the formal asset index. The formal asset index remains header-only.
- No original source media or proxy was altered.

## Next
1. Review VFX-011 AE/MOGRT templates by read-only archive inventory, project-version dependencies, tutorial/source links and purchase/license evidence. Do not install plugins or execute project files.
2. Keep VFX-008, VFX-009 and VFX-012 blocked for commercial use while their LookAE non-commercial restrictions remain unresolved.
3. Continue keeping the formal asset index empty until source, ownership, sensitivity and permitted-use checks pass.
