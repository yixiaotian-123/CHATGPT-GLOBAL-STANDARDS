# GLOBAL_HANDOFF_COMMERCIAL-FILM-METHOD-001 — R03
- Task ID: COMMERCIAL-FILM-METHOD-001
- Project: 商业短片创作方法研究与实战（Project UI/Sources本轮未独立回读）
- Benchmark: BENCH-REFERENCE-AD-001
- Date: 2026-11-25 Asia/Singapore
- Archive repo: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Branch: feat/commercial-film-method-handoff-2026-11-25 (not merged to main)
- AIFILM-SKILL-001 remains independent; no code/Skill/Schema/Registry/Git changes in this task.

## Goal
Reverse-engineer the original commercial reference film, translate story/performance/cinematography/lighting/product/props/continuity into production contracts, reuse AIFILM Skills, and validate only through real generated/captured media. Related COMMERCIAL-FILM-CONTENT-001 remains a separate task.

## Verified source files
- Original video /Users/jitaji/Downloads/stodownload.mp4 SHA-256 f4aa837e777e80ff0a7ab25358e67c124c098999670c43f9bd595f494d430635; 720x1280, 9:16, 24fps, 2506 frames, ~104.42s.
- V1.2-R1 workbook SHA-256 5a3cb75adadd587ff47c17edd60f47d915cd828f44146906270b43c1e2ed8c2b; 10 sheets; Stage08 directly reopened product/mirror actions, shot execution, key action frames.

## Stage06/07 retained baseline
- S04 R0.2.0 candidate: 16 shots (S12-S16, S20-S30); upstream S09 snapshots 16/16 and S08 rows 16/16 retained.
- Stage07 structured S08 mapping 16/16; 29 extracted frames SHA-verified 29/29; 20 proposed asset identities; no approved visual AssetVersions.
- Stage07 S04 candidate structural checks previously passed; original R0.1 and R0.2.0 retained.

## Stage08 source correction — authoritative over Stage07 R0.1 interpretation
- S26: V1.2-R1 explicitly says woman's right index finger has cream; her other/left hand holds open gold tube. Husband holds mirror from offscreen in S26 (workbook inference from continuity plus existing S04 contract). Exact offscreen grip unknown.
- S26->S27: no mirror-holder change or handoff. Same husband holds mirror offscreen in S26 and is revealed holding it with both hands in S27.
- S28: V1.2-R1 describes mirror-face inspection/reflected face. Preserve this source wording in the contract; exact optical geometry is unresolved. Do not assert a confirmed direct-face shot.
- Superseded Stage07 conclusions: S26 woman holds mirror; mirror holder changes at S26->S27; S28 is confirmed direct-face rather than mirror-view. Stage07 original remains preserved as historical record.

## Current candidate and validation
- S04_R0.2.1_SHOT_CONTRACTS_CANDIDATE.json internal version 0.2.2-candidate; Stage08 source correction metadata embedded.
- Raw bytes 556359; SHA-256 740e045e4564710255bbe44013aade4804311579cfc2ffc52ba0cb9156ef7dcb.
- ShotContract 16/16 PASS; ContinuityContract 16/16 PASS; SEQ-REF-A 5 shots/0 findings; SEQ-REF-B 11 shots/0 findings.
- Validation is structural/source consistency only. No image/video generation; visual quality not assessed.

## Local outputs
- .../BENCH-REFERENCE-AD-001/S07_灯光映射与镜面资产审查/S26_S28_MIRROR_HAND_CONTINUITY_REVIEW_R0.2.md
- .../BENCH-REFERENCE-AD-001/S07_灯光映射与镜面资产审查/STAGE08_SOURCE_RECONCILIATION_REPORT_R0.1.md
- .../BENCH-REFERENCE-AD-001/S04_R0.2_整合设计/S04_R0.2.1_SHOT_CONTRACTS_CANDIDATE.json (internal version 0.2.2-candidate)
- Stage record: STAGE_RECORD_COMMERCIAL-FILM-METHOD-001_2026-11-25_08_S26_S28_SOURCE_RECONCILIATION.md

## Remaining blockers and next
1. Draw S26/S27/S28 blocking diagram with actor, mirror, camera, tube and sightlines; keep unresolved mirror normal/3D coordinates explicitly unknown.
2. Extend spatial review to S14 and S29/S30.
3. Obtain actual product front/back HD images and rights scope before creating product AssetVersion or external upload.
4. Establish minimal real-source character/costume/mirror/location visual assets.
5. Complete S08/S09 for remaining 20 shots, then extend S04 to all 36.
6. Run real image/video test only after approved assets and explicit model/version selection.

## Takeover instruction
Read this R03, Stage08 report, Stage07 report, S04 R0.2 integration design and current local candidate. Preserve historical versions. Continue COMMERCIAL-FILM-METHOD-001; do not switch to content strategy or AIFILM development.