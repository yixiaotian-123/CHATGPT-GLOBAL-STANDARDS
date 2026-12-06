# MetaHuman 5.9 / EULA update and digital-human route decision — 2026-12-06

- Task ID: `PERSONAL-AI-FOUNDATION-001`
- ChatGPT Project: `全领域专家`
- Task Hub: `yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`
- Branch: `feat/personal-ai-foundation-001-2026-12-05`
- Status: VERIFIED official-source correction and route decision; no install, purchase, download or local asset change
- Supersedes only the affected conclusions in the earlier note `2026-12-06-metahuman-reallusion-macos-feasibility-research.md`; that historical note is preserved unchanged.

## 1. Important correction: current Unreal Engine EULA

The earlier feasibility note stated that the current Unreal Engine EULA prohibits using MetaHuman digital characters and animation curves to build or enhance AI training/testing datasets. That statement is now outdated.

Epic's EULA change log records EULA update 22 on 2026-10-30, which removes Section 6(e) restrictions on using Licensed Technology as generative-AI training or prompt input and removes the restriction on using MetaHuman digital characters/animation curves to build databases or train/test AI/ML technologies.

Correct status: the former blanket restriction was removed in the 2026-10-30 EULA update. This does not grant rights to third-party scan assets, performers' likenesses, personal data, or other source materials; their own licences, consent and applicable law still govern. Recheck the live EULA at the time of any production use.

Official sources:
- https://www.unrealengine.com/eula-change-log/unreal
- https://www.unrealengine.com/en-US/eula/unreal

## 2. MetaHuman 5.9 is a credible Mac-first face-performance candidate

Official UE 5.9 release notes state:
- MetaHuman Animator supports offline and real-time facial animation on macOS and Linux.
- Body animation features remain Windows-only.
- UE 5.9 also improves facial solve/curve quality and adds a single-camera body-capture capability, but the body-capture feature remains Windows-only.
- MetaHuman Creator is integrated in Unreal Engine from UE 5.6 onward. The legacy web Creator retired on 2026-11-05; new work should use the in-editor Creator.

Official sources:
- https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes
- https://dev.epicgames.com/documentation/en-us/metahuman/metahuman-creator
- https://dev.epicgames.com/documentation/en-us/metahuman/metahuman-creator-overview?application_version=5.0-5.5

The current Mac was observed in this session as Apple M2 Max, 12 CPU cores (8 performance + 4 efficiency), 38 GPU cores, and 64 GB unified memory. Epic's published MetaHuman hardware recommendation currently identifies Apple M2 Ultra / 16 high-performance physical cores / 32 GB RAM / 8 GB VRAM class. The M2 Max is below that recommended tier; this is not proof of incompatibility, but performance and stability are unverified. No Unreal Engine installation was performed in this step.

Official hardware source:
- https://dev.epicgames.com/documentation/metahuman/metahuman-hardware-requirements-in-unreal-engine?application_version=5.8

## 3. Reallusion remains the strongest Blender-first integrated alternative, conditional on Windows

Character Creator 5 + iClone 8 offers HD character authoring, facial controls, body motion, lip-sync and facial performance. Reallusion's Blender Auto Setup/Data Link workflow is designed to bring CC/iClone characters, materials, rigs, hair/clothing and animation into Blender. However, CC5/iClone official system requirements target Windows 10/11; this is not a native macOS solution and is a paid ecosystem.

Official sources:
- https://www.reallusion.com/character-creator/blender.html
- https://www.reallusion.com/auto-setup/blender/download.html
- https://faq.reallusion.com/en/Product/Character-Creator/Character_Creator_5

Do not purchase before a representative benchmark.

## 4. Modular scan + Blender facial tracking/animation route

- DLR Head PBR Scan Sample remains a possible high-detail static head source, not a ready-to-animate character. The listing does not prove that this sample includes a facial rig, blendshapes or animation actions.
- KeenTools FaceBuilder/FaceTracker can build a face mesh from photos/video and track facial performance, with animation transfer to ARKit blendshapes or Rigify. This is a Blender-integrated tool, but it does not remove the need for compatible topology, a production-quality rig, body, hair, eyes/teeth setup and shot-level polish.
- NVIDIA Audio2Face-3D can generate audio-driven facial performance and output blendshape weights/ARKit-compatible animation. It is an animation component, not a digital-human generator. Topology/rig compatibility and the Blender interchange path must be tested; do not assume any arbitrary scan is immediately compatible.

Official sources:
- https://www.digitalrealitylab.com/sample-model/
- https://keentools.io/products/facetracker-for-blender
- https://github.com/NVIDIA/Audio2Face-3D
- https://docs.nvidia.com/nim/digital-human/a2f-3d/latest/

## 5. Updated route ranking

1. **MetaHuman 5.9 on the existing Mac — first low-cost face-first benchmark.** Best immediate test because facial MetaHuman Animator is officially supported on macOS in UE 5.9. Keep body motion separate and use imported/retargeted motion for the first pass.
2. **CC5 + iClone on Windows — benchmark if a suitable Windows 11 + RTX workstation is available.** Stronger direct Blender workflow; paid and Windows-dependent.
3. **DLR/other high-detail scan + KeenTools and/or Audio2Face-3D — specialist modular route.** Potentially higher identity/scan detail, but more technical assembly and rigging risk; not the first route to invest in.
4. **MakeHuman/Ara and current DLR Isabella — retain as technical test assets only.** Do not expand them as the main route to film-grade close-up quality.

## 6. Shared acceptance benchmark

Do not decide from marketing renders. Any candidate must pass the same test:
- Neutral 4K face close-up under controlled cinematic lighting.
- Skin microdetail, eye wetness/corneal highlights, eyelids, teeth, gums, hairline and groom.
- Natural blink, gaze shifts, smile, asymmetric micro-expression and head movement.
- 10-second Mandarin speech: phoneme timing, jaw/tongue/teeth behavior, lip closure and emotional nuance.
- Body walk, turn, hand gesture and head/body continuity.
- Export/interchange to the chosen final renderer, with materials/groom/rig/animation retained or an explicit measured loss report.
- Actual workstation render/solve time, stability and storage footprint.
- Rights, performer consent, cloud processing and third-party asset permissions.

## 7. Current decision gate

The current connected workstation is Mac-only and below Epic's published recommended MetaHuman tier. The single material environment question is whether a Windows 11 + RTX workstation is available. If yes, run a controlled CC5/iClone vs MetaHuman benchmark before buying anything. If no, run the MetaHuman 5.9 face-first benchmark on the M2 Max only after confirming available disk space and approving the Unreal Engine installation/download.

No software was installed, no asset was purchased or downloaded, no DLR scan was uploaded to any cloud/AI service, no original asset was changed, and no Git branch integration was performed.


## 8. Blender interoperability qualification

Epic's current MetaHuman Export Tool documentation describes its supported DCC export path for applications such as Maya and Houdini. It exports geometry, DNA, materials and textures, but the official documentation does not establish a supported native Blender/RigLogic round-trip workflow. A generic geometry export/import may be possible, but retaining the complete facial rig, groom, materials and animation in Blender must be demonstrated, not assumed.

Therefore:
- If final rendering stays in Blender, MetaHuman must pass an explicit export/interchange test before it can be selected as the production route.
- If MetaHuman is retained in Unreal Engine for final rendering, the interchange risk is lower.
- CC5/iClone remains the more direct documented Blender bridge, subject to Windows availability and purchase/benchmark.

Official source:
- https://dev.epicgames.com/documentation/metahuman/metahuman-creator-export-tool-in-unreal-engine
- https://dev.epicgames.com/documentation/metahuman/metahuman-for-maya
