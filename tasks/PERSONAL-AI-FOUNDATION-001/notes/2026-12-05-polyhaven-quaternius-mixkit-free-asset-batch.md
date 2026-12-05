# Poly Haven + Quaternius + Mixkit — Free 3D and VFX Asset Batch

- Task ID: PERSONAL-AI-FOUNDATION-001
- ChatGPT Project: 全领域专家
- Date: 2026-12-05
- Branch: feat/personal-ai-foundation-001-2026-12-05
- Status: POLYHAVEN_23_ASSETS_DOWNLOADED_AND_BLENDER_PREVIEWED / QUATERNIUS_2_FREE_PACKS_DOWNLOADED / UAL2_43_ACTIONS_IMPORTED / DIRECT_RIG_COMPATIBILITY_TEST_PASSED / MIXKIT_7_VFX_DOWNLOADED_AND_LICENSE_CHECKED / LOCAL_GALLERIES_CREATED / DOWNLOADS_STAGING_ONLY / NO_FORMAL_INDEX / NOT_DEPLOYED

## 1. Scope and storage

The user requested execution of the next free-asset collection stage, explicitly confirmed that the current Mac Downloads staging location is acceptable while the external drive remains unavailable, and asked for a broader library supporting mixed video production, including 2D, 3D, CGI, live-action, compositing and varied formats.

The batch remains in the existing Mac Downloads staging directory under:
`个人AI素材库_免费矢量与代码动画素材_首批/`

No migration to the unavailable external drive was attempted. The earlier vector/UI/HUD batch was not overwritten or mixed into the new categories. No formal per-asset index was updated. No Project Sources, Codex, Local Agent or other Agent deployment was performed.

## 2. Poly Haven — 3D models, PBR materials and HDRIs

### Source and collection size

- Official source: https://polyhaven.com/
- Official license: https://polyhaven.com/license
- At collection time, the public API listed 522 models, 874 texture/material assets and 1,001 HDRIs.
- All selected assets use CC0 1.0 Universal, allowing personal/commercial use and modification without attribution. Local provenance records are retained regardless.
- Selected and downloaded: 11 3D models, 6 PBR materials and 6 HDRIs = 23 assets.
- Original source files and dependencies: 94 files, 789.57 MiB (~827.92 MB).

### Technical verification

- All 94 downloaded files were checked against the MD5 values supplied by the Poly Haven API at download time.
- 17 Blender project files (11 models + 6 materials) were checked by decompression and inner BLENDER file signature.
- All 6 HDR files were checked for valid Radiance HDR signatures.
- All 11 model projects, 6 PBR material projects and 6 HDRIs were opened and rendered in Blender 4.3.2.
- 11 model previews, 6 material previews and 6 HDRI lighting previews were generated locally.
- No missing active material texture paths were observed in the 11 model and 6 material preview renders.
- A few original model scenes reference external author-local HDRI/world files or unused orphan images. Preview renders used a fresh local studio world; original source projects were not changed.
- This verifies local Blender opening and representative rendering, not final production approval or compatibility with every DCC/NLE.

### Selected content

Models include Chinese tea table, Chinese sofa (low-poly; background/mid-distance only), antique ceramic vase, brass vase, marble bust, horse statue, vintage camera, antique lantern, mossy rock set, wooden bowl and brass diya lantern. The diya is an Indian traditional oil lamp, not a Chinese historical object.

Materials include marble, dark wood, rusted metal, red-brown leather, concrete and fabric.

HDRIs include two 8K studio environments, city sunset, partly cloudy sky and two night environments.

### Local records

- `05_三维影视资产/README.md`
- `05_三维影视资产/资源总览.html`
- `05_三维影视资产/PolyHaven_首批下载清单.csv`
- `05_三维影视资产/PolyHaven_首批下载清单.json`
- `05_三维影视资产/PolyHaven_本地文件核验报告.json`
- Per-asset `asset_metadata.json` and `来源与授权.md` files.
- Preview renders under `05_三维影视资产/00_预览渲染/`.

## 3. Quaternius — free stylized characters and animation

### Sources and licenses

- Universal Base Characters: https://quaternius.com/packs/universalbasecharacters.html
- Universal Animation Library 2: https://quaternius.com/packs/universalanimationlibrary2.html
- The two downloaded Standard free packages contain license files explicitly stating CC0 1.0 Universal.
- Only the free Standard portions were downloaded; no paid Source pack was purchased or accessed.

### Universal Base Characters — actual free package contents

- 112 extracted files: 26 FBX, 18 glTF, 18 BIN, 48 PNG and 2 TXT.
- The free Standard package contains two base character FBX models: male and female; this is not the full six-model Source package.
- Each imported character has one 65-bone armature and three mesh objects.
- These are stylized/game-ready base characters, not photorealistic cinematic humans and not fully dressed production characters.
- Original FBX files contain texture paths pointing to the author's original Windows directories. Seven texture references were relinked for each character in separate derived Blender files and packed. Original FBX and ZIP files remain unchanged.
- Derived files:
  - `派生工作文件/人物模型/Superhero_Male_FullBody_本地贴图修复.blend`
  - `派生工作文件/人物模型/Superhero_Female_FullBody_本地贴图修复.blend`

### Universal Animation Library 2 — actual free package contents

- 13 extracted files: 3 FBX, 3 GLB, 1 BLEND, 3 PNG and 3 TXT.
- Full paid pack advertises 130+ animations; the free Standard download imported into Blender contains 43 actions. Do not report the full-pack count as the free-pack count.
- `UAL2_Standard.fbx` is the root-motion-disabled variant; `UAL2_Standard_RM.fbx` has root motion baked into the animations.
- Blender 4.3.2 imported the free Standard FBX and identified 43 actions on a 65-bone humanoid rig.
- A derived Blender action library was saved at `派生工作文件/动作库/UAL2_Standard_43动作库.blend`.
- Action inventory CSV/JSON was generated under `动作清单/`.

### Rig and animation compatibility test

- Male character rig and UAL2 animation rig both contain 65 bones.
- Their bone-name sets match exactly.
- `Walk_Carry_Loop` (frames 1–61) was directly assigned to the male character rig.
- Pose matrices differ between frame 1 and frame 20 (maximum element-sum delta observed: 3.3319363527698442).
- Frame 20 was rendered successfully in Blender.
- This is an observed successful test for one character/action pair only; it does not prove every one of the 43 actions is production-ready or compatible with all characters.
- Derived test file: `派生工作文件/动作兼容测试/Superhero_Male_Walk_Carry_兼容测试.blend`.

### Local records

- `04_角色与动作/Quaternius/README.md`
- `04_角色与动作/Quaternius/Quaternius_角色动作下载清单.csv`
- `04_角色与动作/Quaternius/Quaternius_本地验证报告.json`
- Original free ZIP archives and extracted files are preserved.

## 4. Mixkit — free commercial-use VFX video clips

### Source and license

- Official category source: https://mixkit.co/free-stock-video/effect/
- Official Free Video License: https://mixkit.co/license/modal/videoFree/
- Seven selected individual asset pages each explicitly showed “Mixkit Stock Video Free License”; restricted-license alternatives were excluded.
- The license permits use in personal/commercial finished projects, but prohibits redistribution of raw items as stock, in a tool/template or with source files. No attribution is required.
- These files remain in the user's private local workflow; do not expose raw MP4s to third parties, publish them as downloadable stock, or distribute them as part of a reusable tool/template.

### Downloaded items and technical validation

- Seven 1080p 1920×1080 H.264 MP4 clips, total 429.13 MiB (~449.98 MB):
  - smoke effect over black background;
  - white particles on black;
  - black and white ink underwater;
  - mirror flames on black;
  - sparks from a sparkler;
  - black ink over green screen;
  - colored fuzzy bokeh.
- All 7 files passed SHA-256 comparison with the local download record, MP4 container signature and ffprobe validation.
- All are H.264/yuv420p and have no Alpha channel or audio stream.
- Blend/keying recommendations are inferred from their visible backgrounds: black background uses Screen/Add; green screen uses chroma key; white background ink uses Multiply/luminance key. These blend-mode suggestions have not been tested in Premiere, After Effects or Resolve.
- Each clip has a locally generated thumbnail, metadata JSON and source/license record.

### Local records

- `06_VFX合成素材/01_Mixkit_免费商业授权/README.md`
- `06_VFX合成素材/01_Mixkit_免费商业授权/LICENSE_Mixkit_StockVideo_Free.md`
- `06_VFX合成素材/01_Mixkit_免费商业授权/Mixkit_VFX_首批下载清单.csv`
- `06_VFX合成素材/01_Mixkit_免费商业授权/Mixkit_VFX_本地核验报告.json`
- `06_VFX合成素材/01_Mixkit_免费商业授权/资源总览.html`

## 5. Local navigation and staging verification

- Root staging README and root HTML resource overview created and read back.
- 3D README and searchable HTML gallery created and read back; gallery references 26 local preview images and all referenced preview paths exist.
- VFX README, license summary, CSV/JSON report and HTML gallery created and read back; 7 cards and all thumbnails exist.
- External drive remains unavailable per user confirmation; all new files stay in the approved Downloads staging location.
- No formal asset index, Project Sources, Codex/Agent integration or public distribution was performed.

## 6. Quality boundaries and unresolved gaps

- The 3D batch is a credible starter collection, not a comprehensive 3D library. It does not yet include a broad photorealistic human/creature collection, high-quality architectural/vehicle/environment kits, complete film-ready scenes, cloth/hair simulations or a broad mocap library.
- Quaternius characters are stylized/game-ready. They are useful for blocking, animation tests and stylized work, not a replacement for photorealistic film characters.
- Poly Haven model quality varies by asset; the low-poly Chinese sofa is only for background/mid-distance use. Use shot-specific QA for close-ups.
- Mixkit clips are Full HD H.264 with no Alpha, not 4K ProRes 4444/EXR overlays. They are utility compositing clips, not a full high-end VFX library.
- No cross-software import tests in Cinema 4D, Unreal, Unity, Maya, Premiere, After Effects or Resolve have been completed.
- The first 2D vector/HUD batch still lacks its final Chinese manifest, local Line MD LICENSE copy and visual QA/browser gallery.
- Full video-production asset coverage remains INCOMPLETE.

## 7. Next priorities

1. Finish the first 2D batch manifest, Line MD license copy/count and HTML preview browser.
2. Expand 3D with ambientCG PBR materials, representative Blender demo scenes, high-quality architecture/environment/vehicles and better photorealistic character/wardrobe assets.
3. Evaluate Mixamo character/animation access and current item terms; no account login or subscription bypass.
4. Add high-quality 4K/ProRes/EXR Alpha VFX from sources whose item-level license and access conditions are clear. FX Elements may require account/newsletter access; do not fabricate access or use subscription-only files.
5. Add stock footage, sound effects/ambience/music, typography, LUTs, grading and editing/compositing templates as separate categories.
6. Keep raw Mixkit assets private and use them only in finished projects; do not expose them as a downloadable third-party asset tool.
7. Do not add assets to the formal index until per-item rights, provenance and representative QA are reviewed.
8. Preserve all original assets, ZIPs, tarballs, FBX, BLEND and project files; no automatic deduplication or migration.

## 8. Evidence classification

- VERIFIED: Poly Haven API metadata/file downloads, 94 local source files, MD5 checks at download, 17 Blender file signatures, 6 HDRI signatures, Blender 4.3.2 open/render previews.
- VERIFIED: Quaternius two free Standard package ZIPs, package license files, extracted counts, 43 imported actions, 65-bone exact name-set match, one direct action assignment and frame-20 render.
- VERIFIED: Mixkit seven item-level Free License pages, 1080p MP4 signatures, SHA-256 checks, ffprobe resolution/codec/fps/duration and local thumbnails.
- OBSERVED_ONCE: direct Walk_Carry_Loop assignment to the male base character at one sample action.
- INFERRED: suggested Screen/Add/Chroma/Multiply compositing modes based on visible backgrounds; not target-NLE tested.
- NOT DONE: full per-asset visual grading, cross-software tests, full production approval, formal asset indexing, external-drive migration, Project Sources deployment and Agent integration.
