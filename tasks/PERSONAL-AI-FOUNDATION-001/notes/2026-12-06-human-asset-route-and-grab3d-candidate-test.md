# Human Asset Route Research and Grab3D Candidate Test

- Task ID: PERSONAL-AI-FOUNDATION-001
- ChatGPT Project: 全领域专家
- Date: 2026-12-06
- Branch: feat/personal-ai-foundation-001-2026-12-05
- Status: LOCAL_CANDIDATE_DOWNLOADED / BLENDER_GLB_IMPORT_RENDER_VERIFIED / CANDIDATE_NOT_PHOTOREALISTIC / MAKEHUMAN_BOOTSTRAP_PAUSED / LOCAL_READBACK_VERIFIED

## Dynamic takeover and local inventory review
- Read current main governance: GLOBAL_STANDARDS.md, PROJECT_REGISTRY.md, README.md, CHANGELOG.md.
- Read Task README, R27 handoff and prior final readback from the Task branch.
- Branch comparison before this work: 143 ahead / 34 behind main, diverged. Do not merge/rebase/force-push.
- Remote device confirmed macOS, Blender 4.3.2, Downloads write access.
- Existing natural environment batches were found and read before new downloads: 9 environment assets (58 files, 350,101,954 bytes; all MD5 verified; 9/9 Blender previews and 0 missing active textures) plus 10 vegetation assets. Two IDs overlap (fern_02 and moss_01), yielding 17 distinct asset IDs. The second batch preview report shows flower_gazania with 9 missing active textures; it is not a full pass.
- Existing character samples were inspected: Digital Reality Lab Isabella is a 67-bone rigged sample with 25,219 vertices, but no actions; Quaternius retarget report shows only 51 mapped bone names and 14 unmapped, partial only. Digital Reality Lab Full Body A-Pose Sample 02 has 16K texture but Blender report confirms 0 armatures / not rigged. Quaternius remains stylized/game-ready.

## Grab3D Jungle Explorer candidate
Source page: https://grab3d.com/models/characters/jungle-explorer/
- Official source page states CC0 1.0, commercial use, no attribution; official LICENSE.txt and manifest.json downloaded locally.
- Official AI disclosure: base mesh and textures were generated with Meshy AI image-to-3D, then cleaned, scaled, textured and checked in Blender. Preserve the AI-assisted flag.
- Downloaded rigged GLB (14,314,540 bytes; SHA-256 b3c869c2f9c1f7c9b043e015455262b6dffa834ffbc29ed30e44ffe7bc0fa332) and rigged Blend (14,866,842 bytes; SHA-256 53a4280345f53049f26923c5c99633682f3a10b4b44b1f760a5fb1842e8fed99).
- Blender 4.3.2 could not open the Blend file because the saved version is newer. Do not mark it as a pass.
- GLB successfully imported and rendered in Blender 4.3.2. Actual import: 1 character mesh, 182,658 vertices, 300,000 polygons, 1 armature, 24 bones, two actions (walk 0-24, run 0-15). Embedded texture images imported at 2048x2048; 0 missing active material textures.
- Static preview and walk action frame 12 preview rendered. The initial generic preview included helper geometry; it was corrected by excluding only the two non-character helper meshes in the temporary import/render script. The source GLB was not modified.
- Final quality judgment: high-detail stylized/game character, not photorealistic digital human; no facial BlendShapes. Useful for stylized character/animation tests, not the target cinematic close-up realism.
- Local folder: 05_三维影视资产/07_写实人物生成器/. Includes source, license, manifest, metadata, import report, README, render scripts and previews. 3D HTML gallery card added; parser passed and all referenced images exist.

## Ara 3D Gen / MakeHuman route
- Downloaded Ara 3D Gen source archive (MIT code), npm ci succeeded.
- Read scripts/ASSETS_LICENSE.txt: MakeHuman base mesh, morph targets, skeleton, skins, eyes, eyebrows, eyelashes, hair and clothes are declared CC0 1.0; CMU mocap clips have separate no-resale terms.
- MakeHuman main source data downloaded via codeload and unpacked; setup-assets then attempted to download ~280 MB system assets. Current network speed was too slow (only a few MB after about 47 seconds). The setup was paused; partial download and source remain. No Ara character has been generated or validated.
- The project docs describe 900+ morph targets, 219 detail sliders, 20 photo-based skins, clothing/hair options, 5k-120k triangle detail levels, automatic rigs and animations. These are SOURCE_REPORTED, not locally validated.
- Next technical step: resume the MakeHuman system-asset download only when practical, generate one high-detail adult character, export GLB/FBX and evaluate real Blender renders, face, skin, hair, clothing, rig and animation. Do not claim film-level photorealism without visual test.

## Local documentation updated and read back
- 05_三维影视资产/07_写实人物生成器/README.md, 来源与授权.md, asset_metadata.json.
- 05_三维影视资产/README.md appended natural-asset and human-route findings.
- 05_三维影视资产/资源总览.html updated with Jungle Explorer card; HTML parser passed and all referenced preview files exist.
- Root staging README updated with current 3D/nature/character status.
- JSON metadata/import report parse successfully; both preview PNGs exist.
- Files remain in the user-approved Mac Downloads staging area. No formal asset index, Project Sources, or Agent deployment.

## Next priorities
1. Continue a genuinely photorealistic human route. Resume Ara/MakeHuman if asset bootstrap can complete; otherwise compare other permissively licensed human scans and generator routes.
2. For every candidate, separate body realism, face close-up realism, hair, clothing, rig, facial expressions, mocap/animation and commercial license. A high polygon count alone is not a realism pass.
3. Fix or re-download flower_gazania's 9 missing active textures only after checking its official API dependencies.
4. Avoid additional nature downloads for now; existing 17 unique assets provide a usable initial base. Build one Blender scene using the existing vegetation/environment kit to test actual composition, scatter, scale, and render cost before expanding.
5. Preserve original downloads and license files; no formal indexing until quality and rights gates pass.
