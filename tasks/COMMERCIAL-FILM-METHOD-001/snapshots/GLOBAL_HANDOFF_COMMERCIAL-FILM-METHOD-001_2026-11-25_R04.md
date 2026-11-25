# GLOBAL_HANDOFF_COMMERCIAL-FILM-METHOD-001 — R04
- Task ID: COMMERCIAL-FILM-METHOD-001
- Project: 商业短片创作方法研究与实战（Project UI/Sources本轮未独立回读）
- Benchmark: BENCH-REFERENCE-AD-001
- Date: 2026-11-25 Asia/Singapore
- Archive repo: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Branch: feat/commercial-film-method-handoff-2026-11-25 (not merged to main)
- AIFILM-SKILL-001 remains independent; no code/Skill/Schema/Registry/Git changes.

## Goal and boundaries
Reverse-engineer the original commercial film, translate performance/camera/lighting/product/props/continuity into production contracts, reuse existing professional Skills, and validate visual quality only through real generated/captured media. COMMERCIAL-FILM-CONTENT-001 remains separate.

## Verified sources
- Original video /Users/jitaji/Downloads/stodownload.mp4 SHA-256 f4aa837e777e80ff0a7ab25358e67c124c098999670c43f9bd595f494d430635; 720x1280, 9:16, 24fps, 2506 frames, ~104.42s.
- V1.2-R1 workbook SHA-256 5a3cb75adadd587ff47c17edd60f47d915cd828f44146906270b43c1e2ed8c2b.
- Stage08 directly reviewed product/mirror actions steps 8–15, shot execution S26–S28, key action frames S26–S28 and re-extracted adjacent frames.

## Current S04 candidate
- File: S04_R0.2.1_SHOT_CONTRACTS_CANDIDATE.json; internal version 0.2.2-candidate.
- Raw bytes 556359; SHA-256 740e045e4564710255bbe44013aade4804311579cfc2ffc52ba0cb9156ef7dcb.
- GitHub compressed archive refreshed to six gzip+base64 parts and new manifest; every part read back exact. Historical S04 R0.1/R0.2.0 retained.
- ShotContract 16/16 PASS; ContinuityContract 16/16 PASS; SEQ-REF-A 5 shots/0 findings; SEQ-REF-B 11 shots/0 findings.

## Authoritative Stage08 corrections (supersede Stage07 R0.1 mirror conclusions)
- S26: woman's right index finger with cream touches upper cheek; left hand holds open gold tube. Husband holds mirror from offscreen (supported by V1.2-R1 and existing S04 continuity); exact offscreen grip unknown.
- S26->S27: no mirror-holder change or handoff; same husband holds mirror offscreen in S26 and appears holding it with both hands in S27.
- S28: preserve V1.2-R1 mirror-face inspection/reflected-face interpretation. Exact optical camera/mirror geometry remains unresolved.
- Superseded Stage07 statements: S26 woman holds mirror; holder changes at S26->S27; S28 confirmed direct-face shot. Original Stage07 audit preserved as historical record.

## Stage08B Blocking deliverable
- Local: .../S07_灯光映射与镜面资产审查/S26_S27_S28_SCREENSPACE_BLOCKING_R0.1.svg
- Editable SVG 1800x1120, three screen-space panels for S26/S27/S28.
- SHA-256 fd30818c73078d47dba8eb09f4458a7d8f7012dbade7425d44321638b8ced319; SVG XML parse PASS.
- Not to scale; not a measured floor plan, camera plot, or solved 3D geometry. No actual 3D simulation/physical mockup. Optical mirror normal remains unknown.

## Reports and handoffs
- Stage08 source report: S07_灯光映射与镜面资产审查/STAGE08_SOURCE_RECONCILIATION_REPORT_R0.1.md
- Stage08 mirror/hand audit: S07_灯光映射与镜面资产审查/S26_S28_MIRROR_HAND_CONTINUITY_REVIEW_R0.2.md
- Stage08 stage record: STAGE_RECORD_COMMERCIAL-FILM-METHOD-001_2026-11-25_08_S26_S28_SOURCE_RECONCILIATION.md
- Stage08B stage record: STAGE_RECORD_COMMERCIAL-FILM-METHOD-001_2026-11-25_08B_SCREENSPACE_BLOCKING_DIAGRAM.md

## Remaining blockers
- Approved visual AssetVersions: 0.
- Product brand/category, front/back HD references and rights scope unknown; no third-party model upload.
- Husband exact offscreen grip in S26 unknown; exact mirror normal and 3D camera/actor positions unknown.
- S14 and S29/S30 spatial/optical review still to extend.
- Remaining 20 shots S01–S11, S17–S19, S31–S36 lack full S08/S09 plans.
- No generated images/videos; visual quality not assessed.

## Next priority
1. Extend spatial/optical review to S14 and S29/S30.
2. Obtain product front/back HD references and rights scope; no product asset generation before that.
3. Establish minimal approved character/costume/mirror/location assets from real sources.
4. Complete remaining 20 shots' S09 then S08, and extend S04 to all 36 shots.
5. Test real generation only after approved assets and explicit model/version selection.

## Takeover instruction
Read R04, Stage08/08B records, Stage07 report, S04 R0.2 integration design and current local candidate. Preserve historical files. Continue COMMERCIAL-FILM-METHOD-001; do not switch to content strategy or AIFILM development.