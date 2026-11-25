# GLOBAL HANDOFF — COMMERCIAL-FILM-METHOD-001 — R08

- Task ID: COMMERCIAL-FILM-METHOD-001
- Project: 商业短片创作方法研究与实战
- Benchmark: BENCH-REFERENCE-AD-001
- Date: 2026-11-25 20:11 +08:00
- Status: ACTIVE / S04 R0.6 PROMPT MASTER CANDIDATE / SEEDANCE 2.5 SELECTED BY USER / ADAPTATION PENDING / NOT GENERATED
- Branch: feat/commercial-film-method-handoff-2026-11-25
- Previous snapshot: R07
- Latest stage: Stage10-4 / Seedance 2.5 model selection

## Goal and task boundary
Reverse-engineer a real commercial reference film, extract transferable story/directing/production methods, reuse existing AIFILM specialist skills as interfaces, and validate with actual generated/shot results. This task covers reference reverse engineering, director/visual production methods and practice validation. COMMERCIAL-FILM-CONTENT-001 independently owns business goals, audience, story and copywriting. AIFILM professional Skill system remains independent.

## Completed baseline
S04 R0.6 contains 36 static image/keyframe prompts, 36 video prompts and 36 acceptance sections (72 platform-neutral prompt entries). 21 shots use dedicated R0.5 Blocking; remaining 15 use conservative R0.4 contract-derived Blocking. Lighting coverage includes all 36 shots. Critical mirror continuity and S36 locked-off product shot constraints are retained.
Actual local prompt master SHA-256: 5a800384ede880234ce4eb7226eeaab630593c8cc64a2939d34dc0f8800e0aae.
Local validator rerun: 11 checks PASS.
Historical Stage10-3 local record has an inconsistent SHA value; preserve it. The actual local file hash and GitHub Stage10-3 record agree on the value above; Stage10-4 documents this correction.

## Current model decision
User explicitly selected **Seedance 2.5** in the current chat. This is VERIFIED as a user decision.
Whether the user's account currently exposes this exact model/version, its current UI entrypoint, official feature limits and prompt syntax are UNVERIFIED. Do not infer Seedance 2.5 details from other versions.

## Next actions
1. Verify official Seedance 2.5 documentation and the user's actual available interface: exact model name, generation modes, image/video reference inputs, duration/aspect ratio/resolution constraints, audio and camera controls.
2. Create a minimal Seedance 2.5 adaptation layer from R0.6; preserve platform-neutral R0.6 unchanged.
3. Test a small high-risk batch: S14, S26–S30, S17/S19, S35. Generate still/keyframes first where supported, inspect, then generate short videos.
4. S36 product shot is gated on authentic product image, confirmed identity and third-party upload rights; approved AssetVersion remains 0.
5. Record actual model/version, settings, prompt version, input asset versions, outputs, defects, targeted repairs and retests.
6. No visual-quality PASS until real generated outputs are inspected. Human audio review remains separate and incomplete.

## Hard constraints
- S14 rectangular mirror is distinct from S26–S30 square handheld mirror.
- S26/S27: husband holds mirror offscreen in S26 and appears holding it in S27; no filmed handoff.
- S28 mirror-inspection meaning retained; exact reflection geometry unknown.
- S36 locked-off static product shot; no push-in or rotation.
- Do not invent product identity, packaging text, claims, credentials, testimonials or sales.
- Do not upload authentic product imagery externally until identity and upload/publication rights are verified.
- Preserve source video, V1.2-R1 workbook, historical R0.1–R0.6 candidates, specialist reports and uncommitted local work.

## Evidence status
- VERIFIED: R0.6 local hash and validator; Stage10-3 GitHub record; user selected Seedance 2.5; Stage10-4 local and GitHub record.
- UNVERIFIED: Seedance 2.5 availability and official capability details; product asset/rights; human audio review; all actual generation and visual quality.
- PROPOSED: high-risk test shot order and model-adaptation workflow.

## Takeover instruction
Continue from Stage10-4. Do not rebuild the 36-shot Prompt master and do not create another generic prompt document. Verify Seedance 2.5 official/current capability, adapt the existing R0.6, and proceed to real small-batch generation.
