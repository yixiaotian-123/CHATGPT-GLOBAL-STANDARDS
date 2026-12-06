# 创作能力目标复盘、现有方法评估与能力缺口基线 — 2026-12-06

- Task ID: PERSONAL-AI-FOUNDATION-001
- Task name: 个人AI上下文与创作资产基础系统
- ChatGPT Project: 全领域专家
- Branch: feat/personal-ai-foundation-001-2026-12-05
- Status: VERIFIED source inspection / PROPOSED capability model / NOT FROZEN
- Purpose: Correct the recent drift from “creative capability construction” toward superficial file collection.

## 1. Goal correction

The intended outcome is not a large writing-document repository. It is a personal AI infrastructure that lets capable agents retrieve and apply the right professional knowledge, methods, examples and user context to produce consistently high-level creative work. Asset discovery and indexing are support infrastructure, not the final outcome.

“Top-tier creative capability” must be operationalized as observable performance across real tasks, not claimed from the size of a library or the number of Skills.

## 2. Current project state — verified from current Task README and local evidence

### Platform / personal context / asset infrastructure
- Architecture V0.1 exists.
- Personal Context V0.2-R3 is APPROVED / FROZEN; R2 and earlier drafts preserved.
- Local Personal Asset Library storage root and Downloads staging area exist.
- The formal per-asset metadata CSV remains header-only; zero individual assets indexed.
- Numerous visual assets have been technically catalogued or previewed (VFX, 3D, characters, vector/UI, etc.), but whole-library completeness, rights and formal integration remain incomplete.
- External media volume was not mounted at last check.
- MetaHuman is a face-first candidate route on M2 Max; Unreal is not installed; performance and Blender interoperability remain untested.
- Skill Registry implementation, Agent adapters, Project Sources deployment and real-task end-to-end validation are not complete.

### Text / knowledge inventory
- Bounded file manifest: 747 candidate records (Downloads 434, HQ 113, local .agents/skills 200); not a whole-computer inventory.
- Exact SHA-256: 639 distinct hashes, 73 duplicate groups, 181 records within duplicate groups; no source files changed.
- Four writing/film sources sampled earlier; further expanded review in this stage.
- No final knowledge taxonomy, semantic retrieval, formal source registry or creative capability benchmark has been deployed.

## 3. Three source families actually inspected and their professional value

### A. COMMERCIAL-FILM-CONTENT-001 — insight/story discovery + commercial AV Script research
Evidence: story discovery R0.1 (264 lines) fully read; AV Script research R0.1 (447 lines) read across opening, central body and final workflow/checklist sections.
Strengths:
- Distinguishes consumer insight, creative concept and story execution; explicitly prevents confusing an insight with a slogan or story.
- Starts from real consumer context, observed behavior, tension, workarounds and evidence; distinguishes verified observations from inferred insight hypotheses.
- Requires brand/product to have a genuine role tied to substantiated product benefit.
- Separates creative brief, synopsis, literary screenplay, commercial AV Script and director's shooting/storyboard work.
- Maps visible action, dialogue, VO, screen text, sound, product claims/evidence and narrative/commercial function.
- Includes a 10-step candidate workflow and a 22-item quality checklist.
Limitations:
- Both R0.1 documents are explicitly PROPOSED, not cross-category validated.
- No multi-category production results, actor read-through evidence, finished-film testing or commercial performance data.
- Belongs to a separate specialist Task; cannot be silently adopted as a frozen universal standard.
Judgement: strongest currently inspected source for commercial strategy-to-story and AV copy architecture.

### B. JT人物故事策划与编剧方法 V0.1.2
Evidence: 580 lines; actual opening and full heading map inspected in prior pass.
Strengths:
- Explicitly separates transferable principles, conditional methods and case-specific elements.
- Includes story discovery, insight, route development, structure, first-person VO, brand integration, fact-checking, review and handoff.
- Marks itself READY_FOR_HANDOFF, not READY_FOR_EDIT; the 野马 case is a learning/diagnostic sample, not a universal template.
Limitations:
- Specialist to its source project/column; its sample and editorial constraints are not universal.
Judgement: useful specialist module and case-based diagnostic source; preserve ownership and call by reference.

### C. 电影编剧一体版 R6 Skill
Evidence: 761 lines; opening 120 lines and extensive later sections including detailed role/audit rules were read.
Strengths:
- Separates outline development from screenplay execution, with stage gates.
- Uses distinct roles for concept, world rules, character, structure, scene design, hot drafting, dialogue, directing, logic audit, emotional audit and final edit.
- Explicitly separates generation from review; audit produces pinpoint repair orders instead of rewriting.
- Strong continuity ledgers, scene-end accounting, causal/motivation/escalation/information/cost chains, emotional specificity, silence tests and style blind tests.
- Has a clear craft philosophy: checklists can prevent basic failures but cannot manufacture a story's soul; the writing process needs a hot-write/cold-review separation.
Limitations:
- This is a monolithic, prescriptive Skill with substantial workflow overhead. Its own trigger/parameter assumptions are tied to Seedance 2.5 (single generation ~30 seconds) and may be stale.
- Some rules are genre/format-specific; the same requirements cannot be imposed on every ad, documentary, short-form social video or brand film.
- Author/source license, independent benchmark performance and current model compatibility are not verified.
Judgement: the richest currently inspected film-screenwriting process asset, worth adapting selectively after challenge testing; do not install wholesale or equate its length/checklists with demonstrated top-tier writing quality.

### D. Downloaded short-video automation Skills
Evidence: video-script-generator-workflow 78 lines fully read; youtube-content-pipeline 86 lines fully read; auto-content-creation-pipeline 100/147 lines read.
Judgement: mostly workflow/integration examples (topic discovery, hooks, batching, distribution, automation), not deep creative craft. External tool names and execution assumptions are unverified. They should not be treated as core writing knowledge.

## 4. Independent diagnosis: why the current approach cannot yet deliver top-tier capability

1. We have useful method fragments, but no integrated creative operating model connecting research → human truth → strategy → original concept → story mechanism → script → visual/audio execution → audience response.
2. No robust way yet to distinguish a true consumer insight from a generic pain point, brand slogan, fashionable phrase or AI-invented pseudo-insight.
3. No disciplined concept-generation and selection process proven to generate genuinely different creative territories, rather than three superficial wording variants.
4. No explicit cross-format routing: commercial brand film, documentary/character portrait, narrative fiction, social short-form, humor/satire and product demonstration need different engines.
5. No systematic case-analysis method that separates the work's observable mechanics from guesses about the original creator's intention or effectiveness.
6. No real benchmark with blind evaluation against strong human work; there is no evidence yet that the current Skills improve originality, emotional truth, strategic fit, memorability, craft or production feasibility.
7. No validated learning loop connecting audience/production results back to methods and retrieval.
8. More documents or a large universal prompt would not close these gaps.

## 5. Proposed capability architecture (direction for evaluation; not frozen)

A high-level creative system should route by task and coordinate distinct capabilities, rather than one universal “copywriter” prompt:

1. **Creative intelligence & research** — audience/context research, cultural signals, category conventions, real behavior, evidence grading, source reliability.
2. **Strategic diagnosis** — business objective, audience, product truth, brand role, insight hypothesis, strategic tension and creative brief.
3. **Concept & originality development** — multiple materially different creative territories, metaphor/structure/format exploration, novelty and strategic-fit evaluation.
4. **Narrative & writing craft** — story engines, character, conflict, causality, dialogue, VO, documentary ethics, humor, rhetoric, pacing and ending.
5. **Audiovisual translation** — AV Script, visual storytelling, scene/shot design interface, sound, rhythm, platform constraints and production feasibility.
6. **Editorial & quality review** — independent logic, emotion, originality, specificity, fact/claim, brand integration, audience clarity and craft audits.
7. **Audience learning & iteration** — pretests, watch/retention/recall/brand attribution, feedback interpretation and evidence-based revision.

Cross-cutting controls: source provenance, factuality, rights, style/voice, user-specific context, model/version adapters and cost/time/production constraints.

This is a proposed capability map, not a directory taxonomy and not yet a final architecture.

## 6. Next execution: build a hard creative benchmark, not more file lists

Before expanding collection or freezing architecture, create a benchmark protocol using at least three contrasting real tasks:
- Commercial product/brand film: a real brief with verified product facts and evidence, testing insight → concept → story → AV Script.
- Documentary/character story: real source material/interview facts, testing discovery, specificity, ethics and emotional truth.
- Social short-form or personal IP: real account/audience context, testing hook, distinct voice, retention logic and non-generic shareability.

For each task:
1. Freeze the input brief and source evidence.
2. Ask the current baseline model/Skill and a proposed routed method to produce outputs under comparable constraints.
3. Blind-score outputs against explicit dimensions: truth/evidence, strategic fit, originality, narrative causality, emotional specificity, voice/dialogue, audiovisual feasibility, audience clarity/memorability and production cost/time.
4. Use at least one independent human review or real audience/production feedback; model self-rating alone is not valid.
5. Record failure modes and whether a specific source/Skill actually improves the output.
6. Keep the benchmark task-specific; do not force screenplay metrics onto ads or documentary work.

No numerical score thresholds are frozen yet. Define them only after a pilot and reviewer calibration.

## 7. Immediate priority decision

Recommended next step: pause broad inventory expansion. Complete the three-task benchmark specification and select source material/rights-cleared inputs. Then run one challenging pilot task end-to-end before designing the final skill routing and knowledge retrieval architecture.

Why: this tests actual creative capability, reveals missing knowledge and tool interfaces, and prevents building a large library that does not improve output.

## 8. Boundaries / preservation
- Do not edit, relocate, delete, consolidate or overwrite any source files.
- Do not copy entire specialist Task Skills into the personal library; register references and ownership only.
- Do not call any proposed method “approved”, “top-tier” or “validated” before benchmark evidence.
- Keep personal, employer, client and project assets separate.
- No Project Sources deployment, Agent adapter implementation or software changes in this review.

## 9. Evidence status
- VERIFIED: current Task README and branch head read; local source files inspected as specified; prior manifest/duplicate counts inherited from read-back-verified records.
- OBSERVED_ONCE: source-quality judgments based on inspected portions; R6 was not audited line-by-line in this pass.
- INFERRED: integrated routing and evaluation are the largest current capability gaps.
- PROPOSED: capability architecture and three-task benchmark protocol.
- UNVERIFIED: actual uplift from any Skill; third-party licenses; current Seedance compatibility; external media completeness; whole-machine corpus completeness.
- NOT DONE: benchmark execution, human blind review, final architecture freeze, source registry deployment, migration, Project Sources or agent integration.
