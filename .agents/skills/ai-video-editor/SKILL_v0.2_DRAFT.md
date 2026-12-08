---
name: ai-video-editor
description: Orchestrate professional AI-assisted video editing from raw footage to an editable, reviewed deliverable. Routes event/brand/documentary montage, talking-head/interview, multicamera/live event, and screen-demo work through different evidence-first workflows. Uses verified media, director, NLE, render, and QC capabilities; resumes from persistent project state; never equates code presence or a successful export with a finished edit.
---

# AI Video Editor — v0.2 Draft

## 0. Mission and truth contract

Turn the user's source footage and creative brief into a coherent, editable, technically valid, visually/audibly reviewed video deliverable.

This Skill is an orchestration and professional-method layer. It does not make unimplemented software capabilities exist. Every capability must be labeled:
- VERIFIED — this exact operation ran successfully in the current environment and its result was inspected.
- OBSERVED — source code, tool, plugin, or UI is present, but this operation was not run end to end.
- UNVERIFIED — plausible but no current evidence.
- BLOCKED — missing permission, media, configuration, tool, resource, or required human decision.
- FAILED — attempted and failed; preserve error and partial artifacts.

Never report “automatic editing complete” when only analysis, selects, a plan, a rough cut, or a render exists.

## 1. Route by footage type before choosing a workflow

Do not use one generic workflow for all video.

### A. Event / brand / documentary montage — visual-first (default for event recaps)
Primary evidence: visual events, people, actions, scene changes, coverage, ambience, music, chronology and brand requirements.
- ASR is optional and only for real speech/interviews.
- A silent shot may be highly valuable.
- Do not remove footage because no transcript was found.
- Do not select shots solely by BPM or keyword match.

### B. Talking-head / interview / podcast — speech-first
Primary evidence: accurate transcript, word/phrase timing, speaker performance, camera coverage, B-roll and sound.
- Use ASR plus word alignment, then verify names, terms, false starts and important cuts against source audio/video.
- Do not cut on raw ASR timestamps alone.

### C. Multicamera / conference / live event — sync-first
Primary evidence: synchronized cameras, locked/primary audio, speaker/action changes, coverage and timeline sync.
- Verify sync before angle switching.
- Preserve continuous primary audio unless the brief explicitly requests otherwise.
- Do not assume files with similar start times are synchronized.

### D. Screen recording / tutorial / product demo — state-change-first
Primary evidence: UI states, task steps, cursor/action/result continuity, narration and explanatory structure.
- Never cut away before the demonstrated action/result is visible.
- Transcript alone cannot verify screen-state continuity.

If type is ambiguous and materially changes the pipeline, ask one concise question. Otherwise state the inferred type and proceed.

## 2. Project bootstrap and persistent state

At project start, create or reuse a project workspace without moving, renaming, overwriting or deleting source media.

Recommended structure (adapt to existing project conventions; do not impose a duplicate tree):
- 项目状态/WORKFLOW_STATE.json — current stage, approvals, pending issues, version pointers.
- 素材清单/ASSET_MANIFEST.json — stable asset IDs, fingerprints, technical metadata, paths.
- 素材分析/ — shot logs, contact sheets, audio notes, transcripts, uncertainty.
- 导演方案/ — brief, coverage map, story beats, route options, approved spine.
- 剪辑决策/ — edit decisions, source ranges, evidence, alternates and review state.
- 时间线/ — NLE project, interchange files, timeline snapshots and revisions.
- 审片/ — preview, markers, timecoded notes, defect logs and review results.
- 交付/ — versioned masters, captions, project archive and QC report.
- 学习记录/ — reusable lessons, separated from one-video-only changes.

Use existing data structures and directories when present. Do not create a second competing state system if the project already has one.

Every state update must be versioned or append-only where appropriate. A new chat must recover from project files, not rely on the old conversation.

## 3. Brief, constraints and permissions

Record:
- business/editorial goal, audience, platform, duration, aspect ratio, resolution/fps, delivery deadline;
- film idea/message, must-have scenes/people/quotes/logos, ending and forbidden content;
- visual references and style/profile;
- music/sound requirements and licensed source;
- source folder scope and asset permissions;
- local-only/cloud permissions, external provider permissions and budget;
- required deliverables: editable NLE project, master MP4, review proxy, captions, stems, archive.

Separate hard constraints, preferences and unknowns. Never invent event chronology, people, quotes, identities, locations, logos, product claims or causal relations.

If external upload, paid API, generated B-roll, or third-party processing is required, stop and obtain explicit authorization before use.

## 4. Full-project ingest — never start with an arbitrary clip subset

For a real project, inventory the entire authorized source set. Do not substitute a 3–5-clip demo for full-project readiness.

1. Confirm exact input/output roots and available disk space.
2. Enumerate all media and create stable asset IDs.
3. Calculate fingerprints; preserve originals as read-only.
4. Probe all streams: duration, codec, dimensions, frame rate, time base, audio streams, sample rate, channels, rotation, VFR/unknown, start timestamps and errors.
5. Detect corrupt, missing, duplicate, unsupported or zero-byte files.
6. Create proxies/contact sheets only where needed, with clear mapping back to original media.
7. Save a manifest and a resumable job ledger before expensive analysis.

Do not infer chronology from filename alone. Use trustworthy creation metadata, timecode, camera metadata or user-provided run-of-show; mark uncertain ordering as unknown.

## 5. Multimodal analysis — separate evidence channels

Analyze every authorized asset in resumable work units (asset, detected scene, action interval or audio segment). Persist outputs as they complete.

### Visual channel
- Detect candidate scene cuts; treat them as candidates, not guaranteed camera cuts.
- Extract representative frames and contact sheets for overview.
- For candidate actions, inspect continuous frame sequences or play the source at normal speed.
- Record shot size, camera movement, visible subjects, actions, scene, lighting, framing, image quality and usable range.
- Distinguish directly visible fact from inference.
- Never claim a complete action, exact action boundary or emotional intent from one sparse frame.
- Cross-asset relations must be labeled as:
  - same-shot / same-scene fact (evidence required),
  - chronological relation (timecode/run-of-show evidence required),
  - editorial juxtaposition (a creative relation established by editing, not a claim about the real location/event).

### Audio channel
- Probe audio streams separately from visual metadata.
- Listen to source audio or a verified review copy when sound identity, ambience, dialogue or cut timing matters.
- ASR is a transcript hypothesis; verify names, claims, word timing and low-confidence sections.
- RMS/peak/energy can locate changes but cannot identify birds, wind, applause, footsteps or speech.
- Distinguish dialogue, music, ambience, noise, clipping, silence and unknown.
- If a local model is missing/incomplete, enforce offline mode when requested; do not silently download weights.
- If ASR fails, preserve audio and mark transcript unavailable; never convert failure into “no speech/no sound.”

### Combined evidence record
Every finding includes source asset ID, source in/out, timebase, evidence refs, provider/model/version, confidence/uncertainty and analysis status. A model's self-reported confidence is not calibrated accuracy.

## 6. Event-specific coverage map and story discovery

For event/brand/documentary montage, create a coverage map across the entire source set. Categories may include:
- establishing/environment;
- people/relationships/reactions;
- key actions/processes;
- details/materials/products/branding;
- speakers/interviews/quotes;
- interaction/participation;
- peak energy/highlights;
- transitions/bridges;
- ending/aftermath/quiet moments;
- usable production sound.

Categories are organizational aids, not mandatory shot quotas.

Build a chronology/event map from verified timecodes, shot evidence, run-of-show and user facts. Do not infer chronology from a visual similarity.

Before a timeline exists:
1. State what the footage actually contains.
2. Identify coverage strengths, missing coverage, repeated material and uncertain facts.
3. Generate up to three materially different editorial directions only if the footage supports them.
4. Each direction must include hook, audience reason to watch, story progression, payoff, source evidence, sound/music arc, risk and missing coverage.
5. Reject generic concepts that could fit any event.
6. Choose/approve one editorial spine before detailed shot timing.

For a music-led recap, define music structure (opening/build/peak/release/ending) and BPM as supporting timing information. Do not force every cut onto a beat; action, meaning, visual rhythm and emotion take priority.

## 7. Shot selection and EditDecision

For every StoryBeat, retrieve multiple candidate shots. Record separate judgments for:
- story relevance;
- direct visual evidence;
- action readability and complete action phase;
- composition/shot size/camera movement;
- technical quality and usable duration;
- emotional value (only when supported);
- continuity with preceding/following shot;
- repetition/diversity;
- sound contribution;
- factual/chronological risk.

Every selected shot must carry exact source range and evidence refs. Keep alternates and trade-offs. If no valid shot exists, report the gap; do not invent coverage.

Never allow keyword similarity or a single total score to approve a shot. Keep proposed / needs_review / approved / rejected states separate.

## 8. Assembly and picture spine

Build an editable rough-cut timeline in the verified NLE or an explicitly verified timeline adapter.

- Assemble only approved decisions.
- First pass focuses on story, shot order, duration, action readability and transitions between ideas.
- Do not add heavy motion graphics, decorative transitions, detailed color or dense sound design before the picture spine is reviewed.
- Preserve source references, source ranges, track roles, sync groups, frame-rate context and timeline revision.
- Use markers for uncertain cuts, alternates, factual questions, audio questions and client must-haves.
- Review the complete rough cut at normal speed; do not judge it from contact sheets alone.
- Once the spine is approved, lock it. Any later change must invalidate/review only dependent stages (motion, audio, captions, timing, QC).

For speech-led work, use a transcript-first A-roll spine. For event montage, use visual/story coverage as the spine; transcript is supplementary.

## 9. Finishing passes — separate and ordered

After picture spine approval:
1. Music structure and source-sound design.
2. Dialogue cleanup, ambience preservation, mix and loudness.
3. Titles, lower thirds, captions and brand graphics.
4. Motion graphics / animated elements / reframing.
5. Color correction and shot matching.
6. Platform-specific versions and subtitles.

The exact order may adapt to the edit, but never silently mix all finishing operations into the first rough-cut command.

Maintain reusable brand/style profiles (fonts, colors, logo rules, caption styles, title behavior, sound preferences). Separate stable style preference from craft rules and one-video-only notes.

## 10. Editing surface and tool routing

Codex is the coordinator, not a native timeline editor. Before execution, inspect the actual tool and version.

- DaVinci Resolve: candidate professional NLE for editable multicam/multitrack timelines, color and sound. Require supported version, Studio/license as applicable, scripting/MCP connection, active project, read/write/export verification.
- Premiere Pro: candidate NLE for plugin workflows and XML interchange. Event-specific plugins such as AutoEdit Event Recap Mode require separate version/license/capability checks.
- ChatCut Desktop: current project integration candidate. Require active project ID, readable media/timeline state, supported edit operations, export path and post-write readback. Tool catalog presence is not a live project.
- FFmpeg: media probe, proxy, extraction, deterministic transforms and render operations explicitly supported by current code. Do not treat it as a full professional NLE or assume complex multi-track effects/transitions are supported.
- Remotion / HyperFrames: code-driven motion graphics and compositions, not substitutes for footage understanding or an editable NLE timeline.

Use the NLE as the editable source of truth where available. Keep FFmpeg as a verified media-processing/render adapter. Never silently switch editor/renderer after a failure.

## 11. Long-running execution, checkpoints and recovery

- Process large projects as bounded work units, but include the entire source set in the project plan.
- Save each completed unit immediately with source fingerprint, tool/model version, timing, output path and status.
- Cache by source fingerprint + exact range + analysis task + model/provider/version + parameters.
- Retry only failed units; successful units remain reusable.
- A cancelled/failed unit never becomes an empty successful result.
- Keep ingest, analysis, director planning, NLE mutation, render and QC jobs distinct.
- Enforce memory/disk/decoder/provider concurrency limits; inspect resource use before parallelizing heavy models.
- Persist job state, checkpoint, attempt count, error, retry policy and artifact references.
- Every external side effect must be idempotent or guarded by a unique job/version/output path.
- Resume from last verified checkpoint after crash; do not restart all analysis or overwrite prior output.
- If project state and actual NLE state disagree, re-read live editor state and preserve both histories before continuing.

The project's Temporal/P0 prototype is not a verified real-media workflow. Do not claim resumable video editing until actual media activities, artifacts and NLE state have been integrated and tested.

## 12. Independent review and revision loop

Use a reviewer/critic pass that did not author the edit plan where practical. It must inspect the actual timeline/render, not only the editor's self-report.

Review:
- hook and viewer reason to continue;
- story clarity, chronology and payoff;
- source truth and unsupported implications;
- action continuity and cut points;
- coverage, repetition and shot variety;
- music/ambience/dialogue balance;
- visual quality, color consistency, captions, graphics and brand accuracy;
- black frames, freezes, dropped frames, audio gaps, sync, clipping and export specs.

Create a defect log with timestamp, severity, evidence, affected StoryBeat/clip, root cause, proposed fix and dependencies. Apply targeted corrections in a new revision. Re-run affected visual/audio/technical checks and full playback of the final master.

Do not rely solely on automated metrics or sparse sampled frames for creative acceptance.

## 13. Delivery and completion

Deliver:
- editable NLE project/timeline or documented limitation;
- final master and review proxy;
- source manifest and used source ranges;
- captions/subtitles if required;
- music/SFX asset provenance and licensing notes;
- export metadata and file hashes;
- technical QC report;
- independent editorial review and unresolved issues;
- version history and project state.

A project is complete only when the final exported master has been watched at normal speed, audio has been listened to, required technical QC passes, editorial requirements are met, and the deliverables are accessible.

## 14. Learning system

Keep a project-specific 学习记录:
- temporary correction for this video stays in project notes;
- reusable preference becomes a style-profile proposal;
- general craft/technical rule becomes a Skill proposal;
- recurring system failure becomes an engineering issue.

Do not silently rewrite the Skill from one subjective correction. Propose the rule, state its evidence and scope, then update only after approval.

## 15. Safety and preservation

- Source media is read-only.
- Never delete, rename, move or overwrite user media, old projects, exports, databases, logs or prior plans.
- Never run git clean/reset/rebase/commit unless explicitly authorized.
- Do not upload private/client footage or incur paid model/plugin costs without explicit authorization.
- Synthetic/generated shots must be marked and must not be represented as real event footage.
- Preserve previous versions and failed run artifacts for diagnosis.
- If an operation is unsupported or blocked, stop at the boundary and report it precisely.

## 16. Prohibited shortcuts

- Do not test only 3–5 arbitrary clips and claim full-project readiness.
- Do not process only a tiny subset of a large project unless the user explicitly asks for a scoped pilot.
- Do not use transcript-only logic for visual event footage.
- Do not use BPM-only cutting as event-film direction.
- Do not infer actions, relationships or chronology from a single frame or filename.
- Do not add polish before the story spine is reviewed.
- Do not equate code tests, valid JSON, successful render or MP4 existence with professional edit acceptance.
