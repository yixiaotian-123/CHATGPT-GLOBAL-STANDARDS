# CB-04 导演意图—最终成片差异审查表 V0.1 — 2026-12-06

- Task ID: PERSONAL-AI-FOUNDATION-001
- Benchmark: CB-04 High-end TVC
- Status: PROPOSED / PILOT TEMPLATE / NOT FROZEN
- Use: compare the frozen creative intent and director's treatment with actual generated/edited output.
- This is an evidence and diagnosis instrument, not a prompt template or a replacement for the director.

## 1. Version and evidence control
- Project / anonymous work ID:
- Brief version:
- Approved concept version:
- Director's treatment version:
- Shot list / AV script version:
- Storyboard / keyframe version:
- Prompt package version:
- Model / model version / settings:
- Generation date:
- Edit version:
- Final film duration / aspect ratio / resolution:
- Source assets and rights status:
- Output file identifier / checksum:
- Reviewer:
- Evidence package location:

## 2. Intent-to-output traceability matrix
Complete one row per intended shot/beat. Do not combine shots if they have different creative purposes.

| Shot ID / time | Intended audience effect | Intended story/brand function | Product/object state and action | Intended composition / lens perspective | Camera movement / focus | Lighting / color / material behavior | Intended sound / music | Actual result (describe, don't assume) | Difference | Severity | Evidence/timecode | Root cause hypothesis | Corrective action |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

Difference categories:
- INTENT_LOST — the intended meaning or effect is absent.
- INTENT_WEAKENED — present but less clear or less powerful.
- INTENT_DISTORTED — output changes the intended meaning, product truth or visual logic.
- TECHNICAL_FAILURE — artifact, geometry, motion, focus, lighting, sound or continuity defect.
- UNPLANNED_BUT_BETTER — an emergent result improves the film; must be consciously accepted and recorded.
- MATCHED — intention is materially realized.

Severity:
- Critical — breaks product truth, core idea, brand identity, comprehension or hero-shot credibility.
- Major — materially reduces emotional/visual effect or continuity.
- Minor — noticeable but does not undermine the beat's purpose.
- Opportunity — a controlled emergent improvement worth preserving.

## 3. Cross-shot continuity audit
| Continuity domain | Required invariant / planned evolution | Actual evidence across shots | Result | Severity | Repair / reshoot decision |
|---|---|---|---|---|---|
| Product geometry, markings and proportions | | | | | |
| Product state, contents and orientation | | | | | |
| Surface/material/texture and reflections | | | | | |
| Lighting direction, color and exposure logic | | | | | |
| Spatial axis, screen direction and geography | | | | | |
| Camera/lens perspective and depth of field | | | | | |
| Human identity, wardrobe, gesture and eyeline (if present) | | | | | |
| Motion, gravity, contact and timing | | | | | |
| Palette, contrast and grade | | | | | |
| Sound perspective, ambience, music and transitions | | | | | |
| Brand/logo/packaging legibility and placement | | | | | |

## 4. Image and motion craft audit
For every hero or high-risk shot, inspect:
- Framing and visual hierarchy: is the intended subject dominant and readable?
- Lens perspective and scale: do proportions and spatial relationships remain credible?
- Focus and depth of field: does focus guide attention and behave consistently?
- Lighting: are key/fill/rim/practical sources motivated; are highlights, shadows and reflections plausible?
- Material response: does the surface read as the intended material rather than generic plastic/gloss?
- Camera movement: does it have a clear start, path, acceleration, deceleration and motivated endpoint?
- Subject movement: are contact, weight, inertia, gravity and deformation believable?
- Temporal stability: no flicker, morphing, texture swimming, geometry drift or unstable details.
- Product integrity: labels, logos, openings, components and proportions remain faithful.
- Editability: does the shot provide usable handles and cut points?

Record PASS / FAIL / UNCERTAIN with frame/timecode evidence. If a property cannot be inspected from the supplied render, mark NOT OBSERVABLE rather than assuming it works.

## 5. Sound and edit audit
- Does the cut rhythm support the intended sensory/emotional arc?
- Are transitions motivated by movement, shape, sound, time, space or idea?
- Does sound design reinforce material, weight, contact, scale and action?
- Is music doing useful structural/emotional work rather than simply signalling luxury?
- Are silence and dynamic range used intentionally?
- Are dialogue/VO intelligible and claims correctly synchronized, if present?
- Does the ending create a clear brand/product memory and appropriate resolution?
- Is mix translation acceptable on headphones, phone speakers and a reference playback system?

## 6. Root-cause classification
Select one primary and optional secondary cause per defect:
- STRATEGY — unclear or wrong communication objective.
- CONCEPT — idea does not support the intended effect or brand truth.
- DIRECTION — shot choice, blocking, visual grammar or timing is inadequate.
- REFERENCE — insufficient, conflicting or misleading visual reference.
- PROMPT_TRANSLATION — intent was lost in prompt/shot specification.
- MODEL_LIMIT — current model cannot reliably perform the required operation.
- GENERATION_VARIANCE — stochastic output failed despite adequate specification.
- ASSET — source asset quality, angle, resolution or rights problem.
- EDIT — selection, timing, transition or assembly weakened the result.
- POST — compositing, grading, cleanup, sound or finishing defect.
- REVIEW_GAP — defect was not detected at an earlier quality gate.
- UNKNOWN — evidence insufficient; do not guess.

Root cause must be evidence-led. Do not automatically blame the model or the prompt.

## 7. Repair decision
For each defect, choose one:
- REGENERATE — source generation is unusable; define what changes and what must remain invariant.
- LOCAL_REPAIR — patch a bounded region/detail without altering approved elements.
- REFRAME/RETIME — use crop, speed, duration, stabilization or edit adjustment where it preserves intent.
- REPLACE_SHOT — use a different shot design or production method.
- RESHOOT/PRACTICAL — use real photography, CGI or hybrid production because the model is not reliable enough.
- ACCEPT — deviation is harmless or improves the work; document approval.
- DEFER — issue is known but outside current test scope.

Before repair, state:
1. Target defect and evidence.
2. Intended correction.
3. Elements that must remain unchanged.
4. Expected acceptance test.
5. Whether the correction could damage another approved quality.

## 8. Gate review
| Gate | Pass condition | Result | Evidence / unresolved issue |
|---|---|---|---|
| Intent traceability | Every important beat has an intended purpose and an observed result | | |
| Product/brand fidelity | No material misrepresentation | | |
| Visual craft | Hero shots meet agreed image criteria | | |
| Motion/continuity | High-risk movement and cross-shot invariants hold | | |
| Edit/sound | Rhythm, transitions and mix serve the concept | | |
| Production feasibility | Repeatable workflow and known limits documented | | |
| Final communication | Intended audience can understand and attribute the work | | |

## 9. Final diagnosis
- What survived from concept to final film?
- Where did the greatest creative loss occur?
- Which defects originated in concept/direction versus prompt/model/edit/post?
- Which emergent results should be retained?
- What is the smallest repair with the largest quality gain?
- What should be redesigned rather than repeatedly regenerated?
- Which model limitations are now evidenced, and under what conditions?
- What knowledge can be generalized, and what is case-specific?
- Is this output suitable for blind evaluation? Yes / No / Conditional
- Final disposition: Pass / Conditional / Revise / Fail / Insufficient evidence

## 10. Evidence and safety rules
- Keep the original intent, prompts, renders and edits immutable; create new versions for repairs.
- Preserve source references, permissions and model terms.
- Do not infer a camera/lens or physical setup solely from an AI-generated appearance; describe observable visual properties and label hypotheses.
- Do not claim actual camera movement quality from a still frame.
- Do not claim sound quality without the audio mix.
- Do not claim audience impact from internal review.
- Do not mark a model capability as general from one successful sample; record the exact conditions and repeatability.
