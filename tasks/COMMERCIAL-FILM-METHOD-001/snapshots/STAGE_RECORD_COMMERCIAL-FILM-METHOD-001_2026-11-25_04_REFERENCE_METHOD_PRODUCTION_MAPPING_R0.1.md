# STAGE_RECORD_COMMERCIAL-FILM-METHOD-001 — 2026-11-25 — 04 REFERENCE METHOD PRODUCTION MAPPING R0.1

- Task ID: COMMERCIAL-FILM-METHOD-001
- Project: 商业短片创作方法研究与实战
- Local project output: /Users/jitaji/Documents/ChatGPT/商业短片创作方法研究与实战/03_参考方法生产化映射/R0.1/
- Archive branch: feat/commercial-film-method-handoff-2026-11-25
- Status: R0.1 PROPOSED, not frozen.

## Sources reopened and checked
- Finished reference ad stodownload.mp4: 104.441905s, 720x1280, 24fps.
- Tutorial video stodownload (1).mp4: 115.587007s, 576x1024, 30fps.
- Read all sheets of 上下视频方法论映射与复做路径_V1.0.xlsx (31 tutorial segments).
- Read 新视频逐画面逐字导演解析_V1.1_半秒索引版.xlsx and V1.2 report.
- Read 视频逆向导演执行拆解_V1.2-R1_动作事实修订.xlsx: 36 principal shots, 108 start/peak/end anchors, product/mirror actions and subtitle evidence.

## VERIFIED
- Tutorial and finished ad are separate media; their timecodes must not be mixed.
- Source six-layer structure preserved: ①镜头；②人物；③光与场景；④服化与道具；⑤情绪时间轴；⑥收尾与限制。
- Tutorial character example visually shows front portrait/face, side profile/detail and front full-body; it does not prove standard front/side/back orthographic views.
- Emotion poster claims 32 prompts/8 sections; readable items include six crying arcs and five laughing arcs, with some laugh-row leading text unclear. A partial “03 本能反应：先写身体，再写第二反应” heading is visible. No missing items invented.
- Finished-film workbook contains 36 principal shots and 108 representative anchors, not full frame-by-frame reconstruction.
- Embedded subtitles are not audio ASR; speakers/name readings remain unverified.
- S25 conflict resolved in favor of explicit V1.2-R1 correction and product/mirror sheet: original shows fingertip cream plus open tube mouth; full extrusion would be a new added shot.

## Deliverables
- GitHub artifact: tasks/COMMERCIAL-FILM-METHOD-001/artifacts/REFERENCE_METHOD_PRODUCTION_MAPPING_R0.1.md
- Excel download delivered in conversation: 7 sheets covering six-layer mapping, all 36 shots, character assets, visible emotion arcs, 17 key-shot proposed timelines, 31 tutorial segments, source/conflict register.
- Markdown full mapping and Excel reopened/validated; counts: 36 shots, 31 tutorial segments, 17 timelines.
- Local project README and this stage record written and read back.

## Decisions and boundaries
- Preserve source six-layer order and wording; action beats, continuity and generation QC are project additions, not original tutorial layers.
- Do not mechanically apply crying/laughing arcs to this ad; derive restrained scene-specific arcs.
- CHAR-F01 / CHAR-M01 / CHAR-F02 / PROD-REF-01 are placeholder IDs only, not generated/registered assets.
- Product identity/brand/category/ingredients/claims/permissions remain UNVERIFIED.
- No image/video generation; no actual model performance/lighting/mirror/continuity tests; no AIFILM code or Skill changes; S04 R0.1 untouched.
- Project Sources deployment remains SOURCE_REPORTED, not independently verified in UI.

## Evidence status
- VERIFIED: source files reopened, media metadata checked, workbooks read, output Excel reopened and validated, local README and stage record read back.
- PROPOSED: 17 key-shot micro-beats and production mapping.
- INFERRED: internal character motives where not directly visible.
- UNVERIFIED: full 32/8 emotion dictionary, audio speakers, product claims, generated media quality and complete finished film.

## Next
1. Design S04 new-version integration so every shot consumes the full S08 LightingPlan and S09 PerformancePlan, not short summaries only.
2. Define AssetManifest/AssetVersion binding; bind only actual approved assets.
3. Reconcile mirror geometry, hand assignment, product states, costume/time jump and shot-to-shot end/start continuity.
4. Preserve S04 R0.1; any change is a new version.
