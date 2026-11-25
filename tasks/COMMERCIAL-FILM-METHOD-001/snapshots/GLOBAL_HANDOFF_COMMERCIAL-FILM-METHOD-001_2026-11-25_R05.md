# GLOBAL_HANDOFF_COMMERCIAL-FILM-METHOD-001 — R05
- Task ID: COMMERCIAL-FILM-METHOD-001
- Project: 商业短片创作方法研究与实战（Project UI/Sources本轮未独立回读）
- Benchmark: BENCH-REFERENCE-AD-001
- Date: 2026-11-25 Asia/Singapore
- Archive repo: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Branch: feat/commercial-film-method-handoff-2026-11-25 (not merged to main)
- AIFILM-SKILL-001 remains independent; no AIFILM code/Skill/Schema/Registry/Git changes.

## Goal and boundaries
Reverse-engineer the original commercial film and turn source-supported observations into director/production contracts; reuse existing professional Skills; assess visual quality only from actual generated/captured media. COMMERCIAL-FILM-CONTENT-001 remains separate.

## Verified sources
- Original video stodownload.mp4 SHA-256 f4aa837e777e80ff0a7ab25358e67c124c098999670c43f9bd595f494d430635; 720x1280, 9:16, 24fps, 2506 frames, ~104.42s.
- V1.2-R1 workbook SHA-256 5a3cb75adadd587ff47c17edd60f47d915cd828f44146906270b43c1e2ed8c2b.
- Directly reviewed workbook product/mirror action steps 8–15 and shot execution S14/S26–S30; adjacent source frames re-extracted.

## Current S04 candidate
- File S04_R0.2.1_SHOT_CONTRACTS_CANDIDATE.json; internal version 0.2.3-candidate.
- Raw bytes 558697; SHA-256 114b932a55934b6dc25b60575a7def57092719d887000a625ce6b4f094869f33.
- gzip bytes 46234; gzip SHA-256 8134c536abaa3a3c4bbaf780b2d8ea9a93982bc147a43de35b2853bd2ac99161; archive refreshed to 6 gzip+base64 parts plus manifest.
- ShotContract 16/16 PASS; ContinuityContract 16/16 PASS; SEQ-REF-A 5 shots/0 findings; SEQ-REF-B 11 shots/0 findings.

## Authoritative source corrections
- S26: woman's right index finger carries cream and touches upper cheek; left hand holds open gold tube. Husband holds mirror from offscreen; exact grip unknown.
- S26->S27: same husband holds mirror; no holder change/handoff. S27 reveals husband holding mirror with both hands.
- S28: preserve V1.2-R1 mirror-face inspection/reflected-face reading; exact optical geometry unknown.
- S14: separate rounded-rectangle/near-rectangle pale-wood-frame mirror, not same as S26-S30 square mirror. Woman face reflected and real head/shoulder foreground silhouette visible. Workbook allows handheld mirror/wall mirror; holder/mount unknown.
- S29: husband face main focus; partial reflected woman at screen-right; grip not visible in this close-up, do not infer two-hand grip.
- S30: husband screen-left, woman screen-right, table between them; one hand visibly supports square mirror; anatomical side unknown.
- Superseded Stage07 R0.1 conclusions retained as history but not authoritative for S26/S27/S28.

## Stage08B deliverable
- Editable screen-space SVG S26_S27_S28_SCREENSPACE_BLOCKING_R0.1.svg, 1800x1120, SHA-256 fd30818c73078d47dba8eb09f4458a7d8f7012dbade7425d44321638b8ced319; XML parse PASS.
- Not to scale, not a measured floor plan or solved 3D camera/mirror geometry.

## Stage08C spatial extension
- Audit: S14_S29_S30_MIRROR_SPATIAL_REVIEW_R0.1.md.
- Re-extracted S14 frames 34.0–37.5s and S29/S30 frames 70.5–75.5s at 0.25s intervals.
- S14 mount/holder unknown; S29 grip not visible; S30 one hand visible, anatomical side unknown.
- Updated S04 spatial records and synchronized state fields; validation all passed.

## Validation boundaries
- Structural/source consistency only. No 3D simulation, physical mirror mockup or image/video generation in this stage.
- Approved visual AssetVersions: 0.
- Product brand/category, HD front/back references and rights scope unknown; no third-party model upload.
- Visual quality not assessed.

## Local outputs
- .../S07_灯光映射与镜面资产审查/S26_S28_MIRROR_HAND_CONTINUITY_REVIEW_R0.2.md
- .../S07_灯光映射与镜面资产审查/S14_S29_S30_MIRROR_SPATIAL_REVIEW_R0.1.md
- .../S07_灯光映射与镜面资产审查/S26_S27_S28_SCREENSPACE_BLOCKING_R0.1.svg
- .../S04_R0.2_整合设计/S04_R0.2.1_SHOT_CONTRACTS_CANDIDATE.json
- Stage records 08, 08B and 08C in task snapshots.

## Next
1. Obtain genuine product front/back HD images and explicit rights scope before creating product AssetVersion.
2. Establish minimum real-source character/costume/location/mirror visual assets.
3. Complete S08/S09 plans for remaining 20 shots S01-S11, S17-S19, S31-S36, then extend S04 to 36 shots.
4. Only after approved assets, run a high-risk mirror shot test with an explicit model/version and assess actual output.

## Takeover instruction
Read R05, Stage08/08B/08C records, Stage07 report, S04 integration design and current local candidate. Preserve historical versions. Continue COMMERCIAL-FILM-METHOD-001; do not switch to content strategy or AIFILM development.