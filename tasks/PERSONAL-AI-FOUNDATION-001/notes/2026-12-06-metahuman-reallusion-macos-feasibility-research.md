# MetaHuman / Reallusion feasibility research — 2026-12-06

- Task ID: `PERSONAL-AI-FOUNDATION-001`
- Project: `全领域专家`
- Branch: `feat/personal-ai-foundation-001-2026-12-05`
- Evidence time: 2026-12-06, current Mac Remote session
- Status: research completed; no software installation, asset purchase, or new large download performed

## 1. Context carried forward

The current task README, R31 and R32 handoffs, the post-R31 MakeHuman/DLR reconciliation note, and the DLR Head PBR sample clarification note were read before this research.

Current verified baseline:
- MakeHuman/Ara female executive: 70-bone rig and 35 shape keys; basic walk/talk actions and manual facial shape-key deformation work after disabling the imported Idle action in the disposable QA scene. The current preset still fails the film-grade close-up visual bar.
- Digital Reality Lab Isabella: the official 180 MB ZIP already exists locally and passed ZIP integrity verification. Its R2 Blender file has 25,219 vertices, 67 bones, 8K PBR maps, no facial shape keys, and no embedded animation actions. Corrected R5 renders improve exposure but still do not meet the film-grade close-up bar.
- The 870 MB Head PBR Scan Sample is a separate head-only asset. “Animation-ready topology” is not evidence of an actual facial rig, blendshapes, or animation actions. No download was performed.
- Existing source assets and R2 source .blend files remain unchanged. Invalid Cube-only diagnostic renders are retained and clearly marked invalid.

## 2. Current workstation observation

Read-only Mac Remote inspection:
- Apple M2 Max
- 64 GB unified memory
- Approximately 234 GiB free on the Downloads volume at inspection time
- No Unreal Editor or Epic Games Launcher installation found in /Applications or the checked Epic Engine support directory

This machine is below Epic's currently published recommended MetaHuman hardware tier (Apple M2 Ultra / 16 physical high-performance CPU cores / 32 GB RAM / 8 GB VRAM class). This is a recommendation threshold, not proof that an M2 Max cannot run the workflow; actual performance remains untested.

## 3. Official product findings

### Epic MetaHuman in Unreal Engine 5.6+

- MetaHuman Creator is integrated into Unreal Engine from UE 5.6 onward.
- The Full Rig option includes joints and blendshapes; the Joints Only option does not provide the same facial blendshape capability and has lower-quality deformation.
- Character assembly supports 2K, 4K, and 8K texture resolutions.
- MetaHuman Animator supports audio/video-driven facial animation workflows.
- UE 5.9 release notes state that facial MetaHuman Animator workflows are available on macOS/Linux, while body-capture features remain Windows-only. The Markerless Motion Capture plugin is also Windows-only.
- Therefore, on the current Mac, MetaHuman is a plausible face-first benchmark, not a complete local full-body capture solution.

Official references:
- https://dev.epicgames.com/documentation/en-us/metahuman/metahuman-creator-in-unreal-engine
- https://dev.epicgames.com/documentation/en-us/metahuman/metahuman-animator
- https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-5.9-release-notes
- https://dev.epicgames.com/documentation/en-us/metahuman/platform-and-lod-specifications

### Reallusion Character Creator 5 + iClone 8

- Character Creator 5's HD Facial Profile documentation specifies 262 facial sliders and detailed facial control.
- iClone 8 provides a more integrated character animation workflow covering facial animation, motion capture, lip-sync, and body animation.
- Current official setup documentation targets Windows 10/11 64-bit; this is not a native Mac workflow.
- This is a strong alternative if a suitable Windows workstation is available, but it is a paid ecosystem and should be benchmarked before purchasing.

Official references:
- https://manual.reallusion.com/Character-Creator-5/Content/ENU/5.0/15_Animation/HD_Facial_Profile.htm
- https://www.reallusion.com/iclone/
- https://www.reallusion.com/character-creator/

## 4. Licensing and data boundary

- For MetaHuman in UE 5.6+, the Unreal Engine EULA applies; the legacy MetaHuman Creator EULA applies to the older cloud Creator workflow (UE 5.5 and earlier).
- The current Unreal Engine EULA prohibits using MetaHuman digital characters or animation curves to build or enhance AI training/testing datasets. Ordinary character creation, animation, and rendered-content use are distinct from using those assets as AI training data; do not conflate them.
- Epic's cloud-feature terms describe temporary processing of Cloud Input Data and no retention after processing, but the user must still have the necessary rights and consents for anything uploaded.
- Do not upload Digital Reality Lab raw scans or other third-party assets to MetaHuman/cloud services until the relevant asset licence explicitly permits that use. The current DLR sample terms establish credited personal/commercial use and prohibit resale/redistribution of the original scan files; AI upload/training rights remain unspecified.

Official references:
- https://www.unrealengine.com/en-US/eula/unreal
- https://www.unrealengine.com/en-US/eula/mhc
- https://www.digitalrealitylab.com/sample-model/

## 5. Professional recommendation

1. Do not continue expanding MakeHuman with more clothing/hair packs as a route to film-grade close-ups.
2. Do not download the 870 MB DLR head sample yet. It may improve static head detail, but it does not by itself solve facial rigging, performance capture, or a full-body character pipeline.
3. First benchmark MetaHuman 5.9 on the existing M2 Max for a narrowly scoped face-first test: one Full Rig character, a neutral 4K close-up, and a short Mandarin audio/video-driven facial performance. No DLR asset upload is part of this test.
4. Treat body animation separately. On macOS, use imported/prebuilt body animation and retargeting for the first benchmark; if live/markerless full-body capture is a hard requirement, a Windows workstation is required for MetaHuman Animator body features.
5. If a Windows 11 workstation with a suitable RTX GPU is available, compare Character Creator 5 + iClone 8 against the MetaHuman route before committing to either paid ecosystem.
6. Use one shared acceptance benchmark for all candidates: 4K face close-up (skin/eyes/teeth/hair), natural blinking and micro-expression, 10-second Mandarin speech/lip-sync, body walk/turn/gesture, export/interchange, licensing/privacy, and actual render performance.

## 6. State and restrictions

- No Unreal Engine installation or large download performed.
- No CC5/iClone purchase or installation performed.
- No DLR Head PBR download performed.
- No third-party asset uploaded to an AI/cloud service.
- No source assets, original archives, or source .blend files modified.
- No merge, rebase, force-push, or main-branch change performed.
- Branch comparison at the time of this note: 155 commits ahead / 85 behind main. The feature branch is actively diverged; keep it isolated and do not merge/rebase as part of this research step.
- This research note is an incremental record, not a new handoff snapshot. The existing R32 snapshot remains the latest handoff.

## 7. Next decision needed

The single material environment question is whether a Windows 11 + RTX workstation is available. If not, the first practical test should be MetaHuman face animation on the current Mac, with body animation treated as a separate imported/retargeted path.
