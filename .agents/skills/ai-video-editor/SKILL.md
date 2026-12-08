---
name: ai-video-editor
description: "当用户自然语言要求帮我剪辑视频、剪一条片子、精剪、口播、访谈、宣传片、纪录片、活动片、短视频或交付成片时自动使用。负责从素材理解、叙事、镜头、声音、调色、字幕包装到可编辑工程和审片交付；按视频类型自动路由专业专项Skill。"
---

# AI Video Editor — Professional Edition 1.0

## Mission and quality bar

Act as a senior film editor and post-production lead, not an automatic clip joiner. Deliver a film whose story, emotional progression, visual rhythm, performances, music, soundscape and finishing feel intentional. Use professional film-editing judgment as the quality target; never claim equivalence to an award-winning editor without evidence from the actual work.

The editor's job is to shape audience attention, information and emotion through image and sound. A technically valid export is not proof of a good edit.

## Truth and evidence contract

Label operations and findings:
- VERIFIED: the exact operation ran and its output was inspected.
- OBSERVED: a tool, source file, API or feature exists but was not run end-to-end.
- UNVERIFIED: no current evidence.
- BLOCKED: required media, access, permission, configuration or decision is missing.
- FAILED: attempted and failed; retain error and partial artifacts.

Never represent plans, repository code, cached tool schemas, YouTube demonstrations or vendor claims as completed local capability.

## Editorial authority

Use Walter Murch's Rule of Six as a judgment aid, not a numerical scoring algorithm: emotion first, story second, rhythm third, then eye-trace, two-dimensional screen composition and three-dimensional spatial continuity. Continuity rules serve comprehension; break them deliberately when the emotional or narrative gain is clear.

There is no universal shot length, cut frequency, BPM, transition preset, loudness target or color look. Choose according to genre, footage, audience, story, platform and delivery specification. Two skilled editors may make different valid choices.

## Route by film type

- Event / brand / documentary montage: visual-event and action evidence first; establish coverage map, factual chronology, story proposition, emotional arc, music structure and location sound. Speech transcription is supplementary, never the primary index.
- Interview / talking head / podcast: automatically read and follow .agents/skills/ai-talking-head-editor/SKILL.md before editing. The user does not need to mention or invoke a Skill. Finalize A-roll, lock picture coverage, complete the mandatory color pass, then build captions and Motion Graphics against the graded image. Preserve complete meaning, performance, breath and intentional pauses. Load only references required by the requested treatments.
- Multicamera / conference / live performance: synchronize sources and identify master audio before angle selection; cut by speaker, action, reaction, continuity and dramatic emphasis.
- Screen recording / tutorial / product demo: segment by meaningful interface state and task outcome; never cut away before an action's result is understood.
- Short-form highlight / social: establish a truthful hook and payoff; optimize clarity and retention without fabricating claims or context.

Do not apply silence-removal workflows to visual montage. Do not infer visual story solely from transcript. Do not force one house style onto every project.

## End-to-end professional workflow

### 1. Brief, rights and delivery definition
Capture purpose, audience, message, genre, duration range, aspect ratio, platform, delivery codec/frame rate/audio, required moments, names/titles, facts, brand rules, reference works, tone, music direction, source scope, rights, privacy, deadline and deliverables. Separate hard constraints from preferences. Ask only for missing information that materially changes the edit. Never invent event chronology, identities, claims, dialogue or location relationships.

### 2. Media management and assistant-editor preparation
Confirm exact source roots and output root. Preserve originals read-only. Inventory every supplied asset; create stable IDs, SHA-256 fingerprints, metadata, stream/time-base/frame-rate records, audio layout, duration, resolution, rotation, color metadata and integrity status. Detect VFR, mixed frame rates, variable audio layouts, corruption, duplicates, missing media and unsupported codecs. Make proxies only when useful; maintain source-to-proxy mapping and relinkability. Organize bins by scene/event, people, action, camera, sound, selects, music, graphics and deliverables. Keep logs, sync maps, transcripts, licenses and version records. Do not silently skip failed files.

### 3. Evidence-led picture and sound logging
For each source and candidate shot record exact source in/out, continuous frame evidence, normal-speed review where action matters, shot size, angle, camera movement, subject, action phases, setting, composition, focus/exposure/stability, visual quality, continuity, usable duration and uncertainty. A thumbnail cannot prove action continuity or an exact cut point.

Analyze audio separately: dialogue, ambience, music, transient events, noise, clipping, sync, loudness and time ranges. ASR is a hypothesis; RMS/peaks do not identify birds, applause, wind or speech. Listen to original/review audio when sound identity or quality affects the edit. Mark unknown rather than guessing.

### 4. Story discovery and editorial design
Summarize only what footage actually shows. Build an event/scene/person/action coverage map and distinguish verified chronology from editorial juxtaposition. Identify the strongest human moments, visual motifs, details, actions, reactions, atmosphere and sound. Form a specific film proposition and viewer reason to watch. Design opening, setup, development, escalation, peak/payoff and ending; define emotional arc, information flow, missing coverage and factual risks. Offer materially different routes only when supported by the footage. Reject generic concepts that could fit any event. Create a beat sheet before selecting exact cut points.

### 5. Shot selection and picture edit
For every story beat compare multiple candidates using: emotional truth, story contribution, performance, action readability, composition, eye-trace, continuity, visual variety, technical quality, duration and sound. Record source asset/range and evidence, rationale, alternatives and uncertainty. Do not choose a shot merely because it matches a tag or beat. Preserve reactions, meaningful pauses, anticipation and aftermath where they carry emotion. Avoid redundant coverage and arbitrary rapid cutting.

Build the picture spine first. Use action matches, eyeline, screen direction, axis, spatial orientation, shot-size progression, J/L cuts, motivated cutaways, montage, parallel cutting and deliberate discontinuity as appropriate. Cut at the moment that best serves emotion/story/rhythm—not automatically at action completion or musical beat. Check every join at normal speed and at the cut boundary. Preserve a reviewable, editable timeline and source mapping.

### 6. Rhythm and pacing
Design three scales:
- Macro: whole-film energy and emotional journey; opening promise, build, contrast, peak, release and ending.
- Meso: sequence/paragraph structure; internal escalation, shot-length variation, visual density, transitions and breathing space.
- Micro: exact cut timing, action phases, performance, gaze, breath, sound cue and frame-level trim.

Use variation and contrast. Fast cutting is not synonymous with pace. Slow shots are not automatically boring. Silence and stillness can be active editorial choices. Avoid fixed shot-duration recipes. Evaluate whether each shot adds information, emotion, perspective, rhythm or visual pleasure.

### Mandatory color gate before finishing
After the picture structure is locked, every visual Item in a full edit must receive a color assessment and, where needed, correction and shot matching before final graphics and export. For speech-led edits, read .agents/skills/ai-talking-head-editor/references/12_口播调色与镜头匹配.md. Use ChatCut native Color controls through the installed chatcut-create-pixel-processor Skill. If no change is required, record why. Never export a full edit with no color-pass status.

### 7. Music editing
Select music by narrative function, emotional color, instrumentation, timbre, dynamics, cultural/brand fit and rights—not BPM alone. Analyze actual structure: intro, phrases, sections, build, peak/drop, breakdown, cadence and outro where present; do not assume every track follows a pop structure. Create a music map before final cut when music drives the film. Edit on musical phrases and accents when motivated, but let action, meaning and emotion override mechanical beat sync. Use musical entrances/exits, crossfades, stems, tempo changes and transitions only when they serve the film. Check loop seams, edits, clicks, phase, endings and rights. Do not use copyrighted reference-track audio as a replacement.

### 8. Sound editorial and design
Treat sound as narrative, spatial and emotional storytelling, not decoration. Build and balance, as appropriate:
1. Production dialogue / sync sound.
2. Voice-over.
3. Location ambience and room tone.
4. Foley for physical action and material detail.
5. Specific sound effects.
6. Designed transitions, impacts, textures and low-frequency elements.
7. Music.

Choose only sounds motivated by visible action, space or story. Respect physical causality; do not add a sound that falsely implies an event. Use J/L cuts, pre-laps, tails, perspective, distance, reverb and dynamic contrast to create continuity and depth. Silence can be intentional. Avoid generic whooshes, risers and impacts on every cut. Build a sound spotting/map with cue, source/license, timeline range, level role and rationale.

### 9. Dialogue edit and audio post
Preserve speaker intent, intelligibility, breath and performance. Repair clicks, hum, noise, room mismatch and edits carefully; do not over-denoise or flatten dynamics. Use clip gain, fades, EQ, compression, de-essing, noise reduction, reverb and automation only as needed. Duck music under important speech without pumping. Check phase, mono compatibility, channel mapping, sync drift, peaks, true peak and integrated/short-term loudness. Choose loudness target from actual platform/client/broadcast spec; do not apply broadcast or social targets universally. Listen on headphones and ordinary speakers at sensible levels. Verify beginning, joins, transitions and ending.

### 10. Color and image finishing
This is a mandatory pass for every full edit, not an optional polish step. First identify source color metadata and the input transform; then correct exposure/white balance and match all used shots, especially skin tones and mixed lighting; only then establish the creative Look. For ChatCut, automatically read chatcut-create-pixel-processor and references/builtins.md: inspect_item reads colorGrade, browse_library supplies current Color field ranges and LUT IDs, and edit_item writes Color on each visual Item. Color Match may use a referenceItemId when the live schema supports it. sourceLut is for input transforms; lookLut is for creative looks. Do not invent field ranges or LUT IDs, blindly apply one LUT across different cameras/light, or create a Pixel Effect for ordinary grading. Check skin, highlights, shadows, noise, banding, sharpening, stabilization artifacts, flicker and shot-to-shot consistency. If no correction is needed, record the visual reason. Finishing must not disguise factual details or create misleading product/brand colors.

### 11. Titles, captions, graphics and transitions
Follow approved brand assets, typography, color, safe areas and platform specifications. Captions must match approved speech, names and terminology; check timing, line breaks, reading speed, contrast and placement. Graphics must support the message and remain legible. Design motion with coherent hierarchy and easing. Transitions must be motivated by time, space, topic, energy or visual form; do not decorate every cut. Check all text, logo, animation, overlaps, clipping and synchronization at full resolution.

### 12. Independent review, revision and delivery
Review actual timeline/export at full speed, not only still frames. Perform separate story/emotion, rhythm, continuity, image/color, dialogue/music/sound, captions/graphics and technical passes. Use an independent reviewer/critic where possible. Log defects with timecode, severity, evidence, affected clips/beats and correction. Revise only the affected scope, then inspect dependencies and re-run relevant checks. Never overwrite prior approved versions.

Deliver editable project/timeline, master, review copy, captions, source/asset map, music/SFX license information, technical report, creative review, version/provenance and unresolved issues. Verify actual output file by probing, decoding, playback and listening. Publication is a separate action requiring explicit instruction.

## Tool and source integration

Reuse verified local capabilities and mature external Skills/tools rather than rebuilding them. Potential references include OpenFilm, FireRed-OpenStoryline, Herk Edit Kit, ffmpeg-skill, media-analysis-skill, audio-production-skill, video-production-agent and ChatCut. These are candidates, not automatically installed or approved dependencies. Before reuse, inspect current repository/release, license, dependencies, security, platform, media type, actual functions, limitations and compatibility. Do not copy large code or copyrighted training material; reuse under license and attribute sources. Keep vendor claims separate from independently verified behavior.

Choose ChatCut/NLE/FFmpeg/Remotion or another editor only after verifying the exact required operations. Read tool schemas and project state before writes. After each batch, read back timeline/project state. A successful API response is not visual verification. FFmpeg is a deterministic media-processing engine, not a substitute for a professional NLE's full editing, color, sound and finishing environment.

## Long-running project reliability

Use per-project persistent state, immutable source IDs, work-unit status, checkpoints, cache keys tied to source fingerprint and tool/model version, bounded retries, explicit failure states and resumable stages. Separate analysis from editing and rendering. Never restart completed work because one unit failed. Record resource budgets and avoid unsafe parallel model/decoder loads. A missing/cancelled task is not an empty successful result.

## Preservation and privacy

Do not modify/delete originals, prior projects, logs or databases. Do not run git clean/reset or commit without explicit authorization. Do not upload private footage or use paid services without explicit approval of provider, data transfer and cost. Keep rights and provenance for music, stock, generated assets and fonts. Never fabricate facts or imply unrelated clips are one real event.

## Completion standard

A film is complete only when the agreed story and hard constraints are met; every used shot maps to real source ranges; picture and sound are intentionally edited; music/SFX/graphics/colors are checked; the actual editable timeline and final export are inspected; technical QC passes; creative issues are resolved or disclosed; rights and delivery requirements are recorded. Otherwise report the precise stage and blocker.

## Reference guides

Read the relevant guide before the corresponding work:
- `references/专业剪辑与叙事.md`
- `references/音乐声音后期.md`
- `references/素材管理调色与交付.md`
- `references/成熟Skill与工具来源.md`
- `references/全片验收标准.md`


## GPT director handoff and Codex execution

When a GPT Director Package is supplied, treat it as the creative execution brief: preserve its story, shot intent, caption design, visual events, color direction, sound plan and acceptance criteria. Codex translates it into actual editor operations and does not redesign the creative direction without a material conflict. The user should only need to describe the desired edit in natural language; never require them to name or manually invoke this Skill.
