# STAGE RECORD｜COMMERCIAL-FILM-CONTENT-001｜Stage37 P3 35-BOUNDARY REVIEW

- Task ID：COMMERCIAL-FILM-CONTENT-001
- Project：商业产品短剧创作方法研究与实战
- Date：2026-12-01
- Status：P3_BOUNDARY_REVIEW_VERIFIED_35_OF_35 / P1_STRICT_CONTINUOUS_NOT_PASSED / P5_MANUAL_AUDIO_LISTEN_PENDING / P6_CANDIDATE_ONLY
- Canonical branch：main
- Detailed Note：tasks/COMMERCIAL-FILM-CONTENT-001/notes/2026-12-01-P3-35-boundary-review.md
- Note Commit：64a1e72ad08b4dd6ef73c48f1a70f11f6b1cf41c
- Note Blob：5a1bedb7f6d65fa6e68e06c91762a33cd8d68333

## 1. Objective

完成参考片36个主要镜头段之间35条相邻边界的源帧复核，形成可追溯的P3边界台账，校准工作簿中的近似起始时间与真实转场区间。

## 2. Source

- Original media：/Users/jitaji/Downloads/stodownload.mp4
- SHA-256：f4aa837e777e80ff0a7ab25358e67c124c098999670c43f9bd595f494d430635
- 720×1280 / 24fps CFR / 2506 frames / 104.416667s
- V1.2-R1 workbook directly read; 36 shot segments and start-state anchors recovered.

## 3. Execution

- Full 2506-frame difference scan performed as a candidate locator only.
- 35 boundary windows extracted from original source frames and visually inspected.
- Detailed source-frame sequences were added for fade-through-black, dissolve, foreground occlusion and timing discrepancies.
- All 35 rows were written to P3_boundary_ledger.csv.
- Local HQ artifact pack created and read back: 35 CSV rows; 24 SHA manifest entries; zero hash mismatches.

## 4. Verified result

- 35/35 boundary sequences reviewed.
- 31 HARD_CUT.
- 2 FADE_OUT_TO_BLACK + FADE_IN.
- 1 DISSOLVE.
- 1 FADE_OUT + FOREGROUND_OCCLUSION_REVEAL.
- B11/B16/B24/B30 retain UNKNOWN exact single-frame cut; transition type/range are recorded.
- P3 status: P3_BOUNDARY_REVIEW_VERIFIED_35_OF_35.
- This does not mean P1 full continuous viewing or FULL_PULL_VERIFIED.

## 5. Key corrections

- B11 fade-out/black/fade-in: outgoing fade begins about n714; black n718; incoming first visible n719; stable by n728.
- B16 fade-out/black/fade-in: outgoing fade begins about n1023; black n1030; incoming first visible n1031; stable by n1039.
- B24 dissolve: first mixed frame n1452 (60.500s), last mixed n1467, first fully stable macro n1468 (61.167s). V1.0 61.9s is not the transition start.
- B30 fade-out and foreground-occlusion reveal: n1794–n1808; exact cut hidden.
- B35 hard cut at n2434 (101.417s); product edge first visible n2447, clear at n2448, stable hero display about n2452.

## 6. Remaining limits

- P1 strict continuous full-film viewing remains NOT_PASSED. The archived Qwen3-VL 209-frame / 2fps run is sampled visual review, not continuous playback.
- P5 manual audio listening remains PENDING. Whisper 31 segments and A/B/C/D signal measurements do not equal human listening.
- P6 remains CANDIDATE_ONLY / NOT_CROSS_CATEGORY_VALIDATED.
- No Runtime, human blind test, platform Adapter, new product test, actual production result or commercial outcome was performed.
- No formal Skill installation or activation.

## 7. Branch and protection

- R2 candidate branch HEAD：208e7af9692bd30c522bd44245f77d5817ae0a93.
- This stage did not further modify the R2 candidate branch.
- R2 remains divergent from main; no merge/rebase/force-push.
- V0.1 and original source assets remain unchanged.

## 8. Next priority

1. Obtain a media input path that the current model can actually watch/listen to; complete P1 continuous viewing and P5 manual audio listening.
2. Complete P6 mechanism synthesis only after P1/P5.
3. Continue isolated Runtime acceptance later; do not install or activate formal Skill without separate approval.
