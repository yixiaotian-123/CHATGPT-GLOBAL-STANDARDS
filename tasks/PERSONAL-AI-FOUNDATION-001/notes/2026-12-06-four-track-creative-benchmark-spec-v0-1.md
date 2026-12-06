# 四类创作能力基准测试规格 V0.1 — 2026-12-06

- Task ID: PERSONAL-AI-FOUNDATION-001
- Project: 全领域专家
- Status: PROPOSED / NOT FROZEN
- Related: `2026-12-06-creative-capability-gap-review-and-benchmark-plan.md`
- Purpose: Turn the creative-capability goal into four distinct, challenging, observable benchmark tracks.

## 1. Four independent benchmark tracks

| ID | Track | Primary capability under test | Does not substitute for |
|---|---|---|---|
| CB-01 | Commercial brand film | Business objective, audience insight, brand role, story, commercial AV script | High-end product-led TVC craft |
| CB-02 | Documentary / real-person story | Research, factual integrity, character discovery, ethical storytelling, emotional specificity | Fictional screenplay craft |
| CB-03 | Short-form video / personal IP | Audience fit, hook, retention, distinct voice, repeatable format and shareability | Long-form narrative or premium TVC |
| CB-04 | High-end TVC advertising film | Premium brand expression, original advertising idea, product-as-hero, art direction, cinematography, lighting, material rendering, camera choreography, sound design, brand memory and production feasibility | General commercial story film or a pretty product montage |

CB-04 is deliberately independent, even though both CB-01 and CB-04 are commercial work. CB-01 tests strategy/story-led commercial communication; CB-04 tests premium image-led/product-led advertising craft and the integration of concept, image, sound and product desire.

## 2. CB-04 High-end TVC — required output

A benchmark run must deliver:
1. Strategic diagnosis: objective, audience, brand position, product truth, proof, communication hierarchy.
2. Creative territories: at least three materially different concepts, not wording variants; explain the distinct visual/narrative mechanism of each.
3. Recommended concept: central idea, brand/product role, emotional/sensory promise and memorable signature.
4. Visual treatment: art direction, visual world, palette, material language, composition principles, lighting logic, product presentation and transitions.
5. Film structure: duration and beat map; image-led or story-led choice justified; voiceover/dialogue decision justified rather than assumed.
6. Director's treatment and AV script: shot purpose, action, framing, camera movement, lens/DOF intent where useful, lighting, product detail, sound/music and transition.
7. Production plan: practical photography vs CGI/AI/hybrid decisions, asset/reference requirements, continuity and physical plausibility risks.
8. Brand/product accuracy and claim substantiation; no invented product properties or unsupported heritage/origin claims.
9. Quality-control plan and explicit acceptance criteria.
10. If actual generation is part of the pilot: model-specific image/video prompts, reference strategy, shot tests, iteration log and human review. Text-only prompt review does not count as visual-generation validation.

## 3. CB-04 scorecard — 100-point pilot rubric (PROPOSED)

| Dimension | Weight | What is evaluated |
|---|---:|---|
| Brand strategy and premium positioning | 10 | Does the film express the right brand world and value, not generic luxury codes? |
| Originality and concept strength | 15 | Is there a distinctive, ownable idea and a coherent creative mechanism? |
| Product desire and material truth | 12 | Are shape, texture, function and details desirable, legible and faithful to the real product? |
| Art direction and visual world | 10 | Are set, props, palette, composition and negative space intentional and coherent? |
| Cinematography and camera choreography | 12 | Are framing, movement, focus, scale and shot transitions motivated and precise? |
| Lighting, color and image quality | 12 | Is the lighting physically coherent and does it reveal product/material with premium nuance? |
| Sound and music storytelling | 8 | Does sound create rhythm, tactility and emotion rather than merely decorate? |
| Brand memory and communication clarity | 8 | Can viewers recall the brand/product and the intended message after viewing? |
| Craft, continuity and production feasibility | 8 | Can the proposed shots be made; do actions, product states and transitions hold together? |
| Factuality, rights and claims | 5 | Are all claims and source uses supported and appropriately cleared? |
| **Total** | **100** | |

Scoring rule:
- Each dimension must be scored with evidence and a short rationale; no score by impression alone.
- A severe factual misrepresentation, unapproved use of protected assets, or fundamentally unfaithful product depiction is a gate failure regardless of total.
- A high total cannot compensate for generic concept, poor product fidelity or a visually incoherent result.
- Scores are calibration aids, not a claim of objective universal measurement. Thresholds remain unfrozen until reviewers score a pilot independently.

## 4. Shared cross-track evaluation

All four tracks share these controls, with track-specific weighting:
- Truth / source provenance / rights
- Strategic or editorial purpose
- Originality and specificity
- Audience comprehension and memory
- Craft and execution feasibility
- Production cost, time and iteration burden
- Independent human review

Do not apply screenplay-only criteria to TVC or documentary, and do not apply social-retention criteria as the dominant metric for a premium brand film.

## 5. Candidate real-world pilot inputs — preliminary, not selected

### Candidate A: 汝山明 premium product film
Prior conversation records report an existing project direction: a 45-second Mid-Autumn gift-box product film, “东方奢牌产品电影”; no voiceover; product-as-art; fixed 青+金 visual identity; explicitly not conventional 国风. The brand manual and product references were previously supplied in another context.
- Why it is a strong CB-04 candidate: image-led premium product expression, material/form/light, restrained sound-led storytelling and brand-code fidelity are central.
- Evidence status: SOURCE_REPORTED from prior conversation; original brand manual/product source package has not been reopened in the current execution. Local search in currently authorized HQ, Downloads and content-production directories did not find a filename containing 汝山明. Do not claim current source access or freeze this as the selected pilot.
- Gate before use: retrieve the exact brand manual, target product photos/specifications, approved claims, packaging and existing film brief/reference; verify current version and usage rights.

### Candidate B: High-quality skincare commercial reference-film study
Prior task records report a supplied vertical skincare advertisement, 104.4167 seconds, 720×1280, with a 36-shot reverse-analysis workbook and S04 prompt master. It can support benchmark analysis of premium advertising craft, but it is a reference study, not by itself a new real brand brief.
- Evidence status: SOURCE_REPORTED; actual generated output and full end-to-end production validation were not established.
- Use: reference-analysis / visual-craft calibration only unless a separate rights-cleared original product brief is supplied.

### Candidate C: 紫梅山 pure-fermentation green plum wine
Prior records report real product/source materials and an earlier story attempt that the user rejected; that prior V0.1 story must not be reused as a successful example.
- Why it may be useful: real product facts and prior creative failure can test whether a new method can discover a stronger route.
- Why it is not first choice for CB-04: current verified source evidence may be less suited to premium image-led TVC than a product with a stronger existing premium visual identity.
- Gate: reopen product PDFs/photos and confirm exact current SKU facts before use.

## 6. Immediate next action

Recommended sequence:
1. Retrieve and verify Candidate A's original brand/product sources; if accessible and current, select 汝山明 as CB-04 pilot.
2. If not accessible, do not improvise missing brand facts. Use Candidate B only for a reference-analysis exercise and select a separately source-complete product for original TVC development.
3. Freeze a concise CB-04 brief with verified facts, explicit creative freedoms, rights boundaries, deliverable duration/aspect ratio and human reviewer.
4. Run a baseline creation and a routed-method creation under the same brief; blind-review the results.
5. Only after evaluation, decide which specialist sources/Skills improve the output and what needs to be built.

## 7. Boundaries
- This document adds CB-04 and defines its proposed rubric; it does not freeze the overall system architecture.
- No TVC script, shot list, image/video prompt or production asset is generated in this specification step.
- No brand or product fact is invented.
- No original files are moved, edited or deleted.
- Existing specialist Task assets remain owned by their source Tasks and are referenced, not copied wholesale.

## 8. Evidence status
- VERIFIED: prior creative benchmark plan was read from the Task feature branch; relevant current-task context was reviewed.
- SOURCE_REPORTED: prior 汝山明 premium film brief and supplied brand-manual context; skincare reference-film package details; 紫梅山 source-material history.
- OBSERVED_ONCE: candidate availability searches in authorized local directories returned no matching 汝山明 filenames.
- PROPOSED: CB-04 scope, scorecard and pilot route.
- UNVERIFIED: current source-file availability, current brand/product version, rights scope, and any CB-04 output quality.
