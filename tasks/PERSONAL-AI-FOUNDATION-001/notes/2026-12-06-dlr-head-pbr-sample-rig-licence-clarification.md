# DLR Head PBR Scan Sample — Rig and Licence Clarification

- Task ID: PERSONAL-AI-FOUNDATION-001
- Date: 2026-12-06
- Evidence type: OFFICIAL_SOURCE_RESEARCH
- Status: SOURCE_REPORTED / RIG_NOT_CONFIRMED / AI_UPLOAD_PERMISSION_NOT_SPECIFIED

## Official source findings

Source: https://www.digitalrealitylab.com/sample-model/

The official sample catalogue describes “Head PBR Scan Sample” as:
- 870 MB, one downloadable file.
- Realistic PBR 3D head model.
- “Animation ready topology”.
- Separate eyes and facial hair.
- Maximum optimized UV.
- Fine skin detail in ZTL.
- Base topology listed as 10k.
- 16K PBR textures.
- Formats listed: 3ds Max, ZTL and OBJ.

Download detail page: https://www.digitalrealitylab.com/download/head-pbr-scan-sample/
- Version 2.
- File size 870 MB.
- One file.
- Page create/update date: 2022-12-21.

The official FAQ on the sample catalogue distinguishes “animation-ready topology” from an “animation-ready asset”: the latter is described as having a rig in place. The Head PBR sample's listing only explicitly promises animation-ready topology; it does NOT establish that this sample includes a facial rig, blendshapes, skinning or animation actions. Do not describe it as rigged or performance-ready without inspecting the downloaded files.

## Licence and usage

The official sample catalogue says its sample models may be used for personal and commercial work with credit on social media, but resale or free distribution of the original model or derivatives is prohibited.

The official page does not explicitly grant permission for uploading the raw model to generative-AI services or using it for AI training. Treat that scope as NOT SPECIFIED / NOT VERIFIED; keep the source asset local to DCC tools unless clarified.

## Professional assessment

- This sample may be useful for a static face/skin/eye/hair appearance test because it is a photogrammetry-derived PBR head with 16K textures and separate eyes/facial hair.
- It is not yet a viable complete digital-human performer: rigging, facial deformation controls, lip-sync and body integration are not established.
- It may serve as a head-detail source for a later hybrid pipeline, but that would require retopology/rigging/attachment work and must be evaluated rather than assumed.
- Since MakeHuman and DLR Isabella have both failed the current film-close-up visual bar, a head-detail test is relevant. However, the 870 MB download should remain gated until the acceptance rubric and need for a static head-only test are agreed.

## Decision

Do not download this sample automatically in this reconciliation. First define the minimum face close-up and performance acceptance criteria, then decide whether a static head-only test is worth the 870 MB download and subsequent rigging effort.

No download, extraction, file modification or Project Source deployment was performed for this sample.
