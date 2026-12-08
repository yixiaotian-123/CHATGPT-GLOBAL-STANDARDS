---
name: ai-video-editor
description: Plan, direct, execute, review, and deliver real video edits from user-provided footage. Use for event films, brand/promotional films, documentary montage, short-form social videos, talking-head/interviews, screen recordings, and multi-clip edits. Reuse the current project's media-analysis, director, timeline, FFmpeg, and QC modules; inspect actual capabilities before execution. Do not treat a generated edit plan or successful render as a finished professional edit.
---

# AI Video Editor

## Mission

Turn the user's footage and creative brief into a coherent, reviewable, editable video deliverable. The agent must make real editing decisions, execute through a verified editing surface, inspect the actual result, and revise the specific defects found.

This skill is a working procedure, not a claim that every operation is already automated. Distinguish:
- **Implemented and locally present**: code exists in the current repository.
- **Verified in this run**: the exact operation completed and its output was inspected.
- **Unverified**: plausible but not demonstrated for this project, editor version, media type, or operation.
- **Blocked**: missing source, access, tool, evidence, approval, or capability.

Never turn a proposed workflow into a claim of implemented software.

## When invoked

Use when the user asks to edit, cut, assemble, finish, review, or revise footage; create an event film, company film, promo, documentary montage, social short, interview, tutorial, podcast, or video demo; select shots, create a rough cut, build a timeline, add B-roll, captions, music, graphics, or transitions; or diagnose an editing workflow.

## Operating principles

1. **Edit for audience and story, not for a tool demo.** Understand why the viewer should watch and what should change emotionally or informationally.
2. **Separate observed facts from editorially created relationships.** Two clips may be juxtaposed as a visual contrast; never describe them as the same real location/event unless evidence supports it.
3. **Use original media as evidence.** Filenames, sparse thumbnails, ASR output, model confidence, and semantic tags are not proof of exact actions or cut points.
4. **Make the smallest useful reviewable increment.** Create a rough cut first; add polish only after story and timing are sound.
5. **Preserve editability and provenance.** Keep source files read-only, use new versioned outputs, retain source ranges, evidence, plan revisions, and render records.
6. **Inspect the actual result.** A successful API call, render exit code, or syntactically valid JSON is not visual/creative verification.
7. **Local-first by default.** Do not upload private/client footage or use paid/external models unless the user explicitly authorizes provider, data transfer, and cost.
8. **Human taste remains a real gate.** AI may automate repetitive work, but story clarity, brand taste, emotion, rhythm, sound design, and final polish need visual/auditory review.

## 1. Identify edit type

Classify before choosing tools. If the type materially changes the method and cannot be inferred, ask one concise question.

| Edit type | Primary driver | Core method |
|---|---|---|
| Event / brand / documentary montage | Visual events, people, actions, atmosphere, story | Multimodal footage logging → story beats → visual shot selection → music/sound-led timeline |
| Talking-head / interview / podcast | Spoken meaning and performance | Accurate transcript → semantic edit decisions → sentence/idea-level cuts → B-roll/graphics |
| Screen recording / product demo | Screen state changes and user journey | Segment by meaningful UI state → preserve action continuity → callouts/zoom → narration/music |
| Short-form highlight | Strong hook and one clear payoff | Find best self-contained moment → restructure conservatively → vertical composition/captions |
| Multi-camera | Synchronized performance/event | Sync sources first → select angles by speaker/action → continuity review |

Do not apply talking-head silence removal to event footage. Do not use transcript-only selection for silent visual montage. Do not force a generic duration when the brief asks for another.

## 2. Capture the brief

Extract what is already known. Ask only for missing information that changes the edit.

Record purpose, audience, platform, aspect ratio, target duration, delivery format, story/message, required moments, required wording, names/titles, brand rules, tone, pace, references, music/sound direction, source scope, usage permissions, privacy/data-transfer restrictions, deliverables, and explicit exclusions.

Separate hard constraints from preferences. Never invent missing facts, event chronology, people, actions, dialogue, logos, product details, or location relationships.

## 3. Preflight and inventory

Before expensive analysis or editing:
1. Confirm exact input files/folder and output folder. Do not scan unrelated folders.
2. Check existence, readability, size, streams, duration, frame rate, dimensions, time base, audio, and source integrity.
3. Preserve originals. Never move, rename, overwrite, transcode over, or delete sources.
4. Generate a machine-readable inventory with stable asset IDs and fingerprints.
5. Detect unsupported codecs, VFR, missing/multiple audio streams, corruption, and inaccessible files. Mark unknown values as unknown.
6. Create a project-specific workspace and versioned output path.

### Existing project modules to reuse

The current repository was inspected on 2026-11-23. Locally present modules under `src/ai_auto_edit/` include:

- `media_probe.py`: `probe_media(path, ...)` builds a MediaAsset record.
- `shot_index.py`: `index_video(media_asset, output_dir, ...)` creates scene-cut candidate shots and representative frames.
- `shot_semantics.py`: `create_analysis_request(...)`, `call_provider(...)` define provider-neutral evidence-grounded semantics.
- `semantic_analysis_service.py`: `SemanticAnalysisService.analyze(...)` provides analysis orchestration/cache.
- `candidate_retrieval.py`: `retrieve_shot_candidates(...)` ranks candidates with evidence.
- `decision_planner.py`: `create_edit_decision_drafts(...)` creates auditable decision drafts.
- `director_route_evaluator.py`: `evaluate_director_routes(...)` evaluates three proposed routes.
- `source_timing.py`: `verify_source_timing(...)` verifies source timing/CFR.
- `plan_validator.py`: `validate_edit_plan(...)` checks plan validity.
- `timeline_compiler.py`: `compile_timeline(...)` compiles validated/approved plan data.
- `ffmpeg_renderer.py`: `render_timeline(...)` renders supported compiled timelines.
- `media_qc.py`: `check_media(...)` performs deterministic output QC.

Re-open current source and inspect exact schemas/signatures before invoking. This list does not guarantee every input shape or workflow is ready for arbitrary footage.

Current code also contains Ollama and OpenAI vision provider modules. Do not assume a provider is configured, authorized, online, or suitable. The semantic contract requires evidence frames and source timing. Use provider preflight and cache rules.

## 4. Understand footage (multimodal logging)

Analyze in bounded, independently repeatable units. Choose units by source asset, detected shot, meaningful action, speech segment, or screen-state segment—not a universal fixed number of minutes.

For each asset/shot, collect as appropriate:
- exact source in/out range and stream timing;
- representative and sequential evidence frames;
- shot size, camera movement, framing, visible subjects, actions, setting, visual quality;
- action phases only when sampled evidence supports them;
- transcript and word/phrase timestamps when speech exists;
- ambient sound, dialogue, music, peaks/loudness and audible event notes when audio can actually be assessed;
- orientation, exposure, focus, stability, noise, motion blur, continuity and usable duration;
- uncertainty, confidence, provenance, model/version and evidence references.

For action continuity, inspect a sequence of frames or the source clip at normal speed. A single thumbnail can describe a frame but cannot establish a complete action or exact cut point.

For audio:
- ASR is a transcript hypothesis, not truth.
- Use a verified local model or explicitly authorized service.
- If transcription is poor, mark it unreliable; do not fabricate dialogue.
- Signal level/RMS peaks cannot identify bird calls, wind, applause, or speech by themselves.
- Listen to the original or a clearly labeled review copy when sound identity/quality affects the edit.

### Long-task behavior

- Persist per-unit results, fingerprints, model/provider/version, timing, errors, and completion status.
- Cache by source fingerprint + exact range + analysis task + provider/model/version + relevant parameters.
- Retry only failed units, with bounded attempts and backoff; do not restart successful units.
- A changed source fingerprint invalidates dependent results.
- Keep analysis jobs separate from timeline/render jobs.
- A cancelled/failed unit must never silently become a successful empty result.
- Do not parallelize beyond memory, decoder capacity, model limits, disk bandwidth, or provider rate limits.
- Avoid running several memory-heavy vision/transcription jobs simultaneously on the Mac without checking resources.

## 5. Build the editorial idea before the timeline

### Event / brand / documentary montage

1. Summarize what footage actually contains, grouped by event/scene/action—not merely file order.
2. Identify strongest real moments, people, actions, visual motifs, and usable sound.
3. Propose up to three materially different editorial directions only when footage supports them.
4. Each direction states:
   - one-sentence film idea;
   - viewer hook/reason to watch;
   - beginning, development, payoff/ending;
   - which real moments support each beat;
   - what is missing or uncertain;
   - sound/music approach and rhythm;
   - risk of repetition or false implication.
5. Reject generic concepts that could fit any event. Reject routes relying on unverified facts or invented scene relationships.
6. Select the strongest route and make a beat sheet before exact cut points.

### Talking-head / interview

1. Read transcript end to end; check proper nouns, claims, retakes, contradictions and missing context.
2. Decide whether task is cleanup, highlight extraction, restructuring, hook/short version, or target-script alignment.
3. Edit by complete semantic units. Preserve meaning, natural breathing room, connective words and speaker intent.
4. Use word-level alignment/waveform evidence for cut points; do not place cuts using raw ASR timestamps alone.
5. Add B-roll only where it clarifies or adds visual interest; keep it truthful to the spoken claim.

### Screen recording / demo

1. Identify meaningful state changes and task completion points.
2. Keep cursor movement, typing, loading and transitions only when they help viewers understand.
3. Never cut away the evidence of an action before its result is visible.
4. Zoom/callouts should clarify, not obscure, the UI.

## 6. Shot selection and timeline plan

For each StoryBeat:
- retrieve multiple candidate shots;
- reason separately about story relevance, visible evidence, action readability, composition, technical usability, emotion, duration, continuity, repetition, and sound;
- cite source asset + exact source range + keyframe/transcript/audio evidence;
- preserve alternates and explain trade-offs;
- identify missing coverage instead of inventing it.

Create versioned EditDecision records and an EditPlan. Distinguish proposed/needs_review/approved decisions; validated/approved/executing/rendered plan states; exact source ranges vs timeline ranges; frame-rate context and audio sync groups; track/layer intent and adapter capability requirements.

Never send an unapproved or invalid plan to a destructive editor operation. For a first complex creative edit, show a reviewable beat sheet/rough cut or preview before expensive polish.

## 7. Execute using the verified editing surface

Choose editor/renderer only after confirming the exact capability needed.

### Local project route

1. Validate EditPlan.
2. Verify source timing for exact assets/streams where required.
3. Compile the plan.
4. Check compiled intervals, tracks, frame rates, audio links and output profile.
5. Render to a new unique output path.
6. Run media QC and inspect actual frames/audio.

The current FFmpeg renderer docstring says it renders compiled CFR hard-cut timelines. Do not assume it supports arbitrary transitions, overlays, complex multi-track effects, speed ramps, color grading, stabilization, or motion graphics. Check code and tests before use.

### ChatCut / NLE route

- Read active editor/MCP instructions and current tool schema first.
- Inspect existing project, timeline, assets, tracks and media readiness; do not guess IDs.
- Use editor-native operations and preserve editability.
- Apply one coherent batch at a time; read back project/timeline state after writes.
- Same-track overlaps, locked tracks, stale IDs, and external changes require diagnosis, not forced writes.
- A mutation response is not proof the edit appears correctly in the viewer.
- Export only when requested or included in agreed deliverables; track actual render to completion.

If expected ChatCut MCP/editor tools are unavailable, report the exact blocker. Do not claim the editor was controlled or timeline created.

## 8. Rhythm, music, captions, graphics and polish

### Music and rhythm
- Choose music based on story, brand, energy arc, and source sound—not just BPM.
- Mark phrase boundaries, accents, builds, drops, and endings; cuts may align to beats but must respect action, meaning and visual rhythm.
- Do not promise exact beat alignment from generated music.
- Mix dialogue/important ambience above music; duck music where needed.
- Preserve useful location sound when it contributes authenticity.

### Captions
- Correct names, specialist terms, numbers and punctuation.
- Do not paraphrase approved dialogue/script.
- Check line breaks, safe areas, reading speed, contrast and duration.
- Keep captions clear of faces, products and essential UI.

### B-roll / graphics / transitions
- B-roll must support the specific phrase/story beat and must not imply false factual context.
- Motion graphics must match brand typography, color, motion and safe areas.
- Use transitions only when they express a change in time, space, topic or energy. Do not add transitions to every cut.
- Inspect every graphic beat for timing, clipping, overlap, and legibility.

### Image quality
- Correct exposure, white balance, contrast, skin tone, saturation and shot-to-shot consistency.
- Do not apply a global look that damages mixed lighting or authentic skin.
- Face retouching, stabilization, denoise and sharpening must be subtle and artifact-checked.
- Grade B-roll to sit in the same visual world as primary footage.

## 9. Review and revise

Review the actual rendered/timeline result using full-speed playback, contact sheets/frame strips at cut points, timeline/track inspection, audio listening and waveform/loudness checks, transcript/word diff when speech drives the edit, and deterministic media QC.

Review dimensions:
1. Does the opening create a reason to keep watching?
2. Is the story understandable without explanation?
3. Does every shot add information, emotion, rhythm or visual value?
4. Are actions and screen operations readable?
5. Are there false spatial, temporal, causal or factual implications?
6. Do cuts feel intentional? Are there awkward jumps, dead air, clipped words or repeated shots?
7. Does music support rather than dictate the story?
8. Are color, exposure, sound, graphics and captions consistent?
9. Does the ending land and satisfy the brief?
10. Does exported file match approved plan and delivery spec?

Create a defect list with timestamp, severity, affected clip/beat, evidence, proposed correction and scope. Revise only affected units and their dependent checks. Never overwrite previous plan or export. Re-render smallest safe scope where supported, then re-run affected QC.

## 10. Delivery and report

Return actual output path(s) and preview/export link where available; editable project/timeline location if delivered; duration, resolution, frame rate, codec, audio format and file size from actual probe; plan/version and source coverage; technical QC results; visual/audio/content review results; unresolved issues and anything not verified; any manual approval still needed.

Never say "professional quality passed" solely because MP4 exists, decodes, or matches a duration.

## 11. Safety and preservation

- Never modify original source media.
- Never delete user assets, old edits, logs, databases, or project history.
- Never run git clean/reset, rewrite history, or commit unless explicitly authorized.
- Never expose local media to external services without explicit approval.
- Do not use copyrighted music from a reference video as replacement soundtrack; identify musical characteristics or use licensed/authorized music.
- Do not fabricate facts, identities, quotes, event chronology, logos or brand claims.
- If an operation is unsupported, stop at the boundary and propose a truthful alternative.

## 12. Completion criteria

A task is complete only when the brief's hard requirements are met; editorial structure is understandable and purposeful; every used shot traces to a real source range; actual timeline/render was inspected; required technical QC passes; known creative/audio issues are disclosed or corrected; and deliverables are accessible and correctly identified.

If only plan, analysis, or rough cut exists, report that exact stage—not "finished video".

[executed on device: MacBook-Pro.local (f77cc52e-76bf-4cff-8ffa-b9a7bb31d975)]