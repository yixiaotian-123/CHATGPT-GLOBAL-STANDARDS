# GLOBAL HANDOFF — COMMERCIAL-FILM-METHOD-001 — R07

- Task ID: COMMERCIAL-FILM-METHOD-001
- Project: 商业短片创作方法研究与实战
- Benchmark: BENCH-REFERENCE-AD-001
- Date: 2026-11-25
- Status: ACTIVE / S04 R0.6 PROMPT MASTER CANDIDATE / 36-SHOT COVERAGE PASS / NOT MODEL-ADAPTED / NO GENERATION
- Branch: feat/commercial-film-method-handoff-2026-11-25
- Previous handoff: R06
- Latest stage: Stage10-3 / S04 R0.6 36-shot prompt master

## Goal and task boundary
Reverse-engineer a real commercial reference film, extract transferable story/directing/production methods, reuse existing AIFILM specialist skills as interfaces, and validate with actual generated/shot results. This task covers reference reverse engineering, director/visual production methods and practice validation. COMMERCIAL-FILM-CONTENT-001 remains independent. AIFILM-SKILL-001 remains an independent professional capability project.

## Completed
- S04 R0.4: 36-shot / 9-sequence contracts, structural validation passed; no actual generation.
- Stage10-1: R0.4 director first pass; 40 targeted corrections. ShotContract 36/36, ContinuityContract 36/36, Sequence 9/9 PASS; 0 findings. SHA256 ba359fd714de38a61bacf1fc4992d7283b66e4bdf9817d0cf6674bb2979a137d.
- Stage10-2: R0.5 Blocking candidate. Dedicated Blocking for 21 priority shots (S06–S11, S14, S17–S19, S26–S36). SHA256 238f7271321fa8cd7006e88b71dd32c80c5aa69c04a78676cfb10022fe425036.
- Stage10-3: R0.6 prompt master created:
  - 36/36 static image/keyframe prompts
  - 36/36 video generation prompts
  - 36/36 acceptance sections
  - 72 platform-neutral prompt entries total
  - each shot contains narrative purpose, source observation, scale/composition/focus, action/performance, blocking, lighting/material, start/end state, continuity and prohibitions.
  - 21 shots reference dedicated R0.5 Blocking; remaining 15 use conservative R0.4 contract-derived Blocking.
  - lighting coverage: S12–S16 and S20–S30 use structured S08 mapping; S01–S11, S17–S19, S31–S36 use the remaining-20 S08 LightingPlan table (not S09 performance fields).
  - S26/S27 mirror holder correction: husband holds mirror offscreen in S26 and appears onscreen holding it in S27; no handoff.
  - S28 retains mirror-inspection semantics; exact reflection geometry unknown.
  - S14/S29/S30 follow specialist mirror source reviews.
  - validator PASS: 36 unique shots, 36 image prompts, 36 video prompts, 36 acceptance sections, critical source/asset/audio gates preserved.
  R0.6 SHA256: 5a800384ede880234ce4eb7226eeaab630593c8cc64a2939d34dc0f8800e0aae.

## Local outputs
Under BENCH-REFERENCE-AD-001/S04_R0.2_整合设计:
- S04_R0.6_36镜头平台无关图片与视频Prompt母稿_R0.1.md
- S04_R0.5_BLOCKING_SOURCE_ERRATA_R0.2.md
- S04_R0.6_PROMPT_MASTER_REVIEW_REPORT.md
- validate_s04_r0_6_prompt_master.py

Stage record:
- STAGE_RECORD_STAGE10_3_S04_R0.6_PROMPT_MASTER_2026-11-25.md

## Not done / blockers
- Target model and version not selected; no model-specific prompt syntax/adapter.
- No real image or video generation; no visual quality pass.
- No full 3D mirror solve or physical previsualization.
- Human audio listening, final dialogue, speaker attribution, lip-sync, music and SFX review remain incomplete.
- Approved visual AssetVersion remains 0.
- Authentic product identity, high-resolution product/packaging image and third-party upload rights remain unverified.
- No finished-film evaluation or cross-category transfer test.
- Project migration/UI/Project Sources remain SOURCE_REPORTED unless separately read back.

## Hard constraints
- S14 rectangular mirror is separate from S26–S30 square handheld mirror.
- S26/S27: same holder (husband); S26 offscreen, S27 onscreen. No filmed handoff.
- S28 mirror-inspection meaning retained; exact reflection geometry UNKNOWN.
- S29 holder hands off-frame.
- S30 husband screen-left, woman screen-right; anatomical hand side UNKNOWN.
- S36 static product hero, locked camera, no push-in/rotation.
- No invented brand, category, product efficacy, ingredients, certifications, sales, testimonial or packaging text.
- Do not upload authentic product imagery to external model services until product identity and upload/publication rights are verified.
- No forced dialogue/lip-sync until human audio review.
- Preserve source video, V1.2-R1 workbook, historical R0.1–R0.5 candidates, AIFILM independent project and uncommitted files; do not overwrite/delete/clean/commit unrelated work.

## Next action
The 36-shot prompt-master drafting stage is complete. Move to model adaptation and real generation validation:
1. Determine target model/version actually available to the user.
2. Adapt a small high-risk test batch (S14, S26–S30, S17/S19, S35, S36).
3. Generate still keyframes first, inspect identity/wardrobe/space/props/mirror geometry, then generate short videos for motion/continuity.
4. Diagnose failures, repair targeted prompts and retest.
5. Complete human audio review separately and resolve product asset/rights gates.
Do not claim visual quality until actual outputs are reviewed.

## Takeover instruction
Continue COMMERCIAL-FILM-METHOD-001 from Stage10-3. Read this R07 snapshot, task README, Stage10-3 record, R0.6 master and validation report. Do not restart R0.4/R0.5 drafting. The next work is target-model selection/adaptation and real generation, not another prompt-document stage.
