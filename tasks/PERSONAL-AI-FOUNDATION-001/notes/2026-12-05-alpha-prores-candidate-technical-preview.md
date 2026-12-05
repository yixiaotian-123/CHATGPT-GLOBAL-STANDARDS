# Alpha and ProRes VFX Candidate — Technical Verification and Preview

- Task ID: PERSONAL-AI-FOUNDATION-001
- ChatGPT Project: 全领域专家
- Date: 2026-12-05
- Status: VERIFIED / SOURCE_REPORTED / RIGHTS_PENDING / NO_FORMAL_ASSETS_INDEXED

## Scope
A bounded first batch of 51 existing video candidates:
- VFX-001: 4 alpha cloud-swoop MOV files.
- VFX-002: 2 alpha cloud-float MOV files.
- VFX-004: 45 FootageCrate "Negative Gravity Dirt" ProRes MOV files.
No other candidate folders or paused/incomplete downloads were touched.

## Technical results
- 51/51 files were read successfully by ffprobe.
- VFX-001: 4/4 CFHD, 1920x1080, 30000/1001 fps, gbrap12le.
- VFX-002: 2/2 ProRes 4444, 1920x1080, 30000/1001 fps, yuva444p12le.
- VFX-004: 45/45 ProRes 4444, 3840x2160, 30 fps, 10 seconds, yuva444p12le.
- 51/51 sampled alpha planes were non-constant at the tested frame. This verifies actual alpha variation in the sampled frames, not every frame or edge quality.
- Total original file size: 13,909,537,880 bytes (about 13.91 GB).

## Preview outputs
- 51 frame thumbnails composited against neutral gray.
- A local HTML browser page for all 51 candidate files.
- A file-level technical CSV with original relative paths, codec, profile, resolution, pixel format, frame rate, duration, file size, alpha sample values, preview filenames and permission status.
- Contact sheets for 45 dust clips, 4 cloud-swoop clips and 2 cloud-float clips.
- A five-time-point sample for one dust clip shows the dust plume rising from the lower frame area.
- All preview outputs are derivatives; original source videos were not changed.

## Permission status
The user stated that the materials can be used. This is recorded as SOURCE_REPORTED / USER_REPORTED_PERMISSION for candidate processing. It is not upgraded to independently verified commercial or cross-project permission:
- The cloud folders include a Baotu copyright notice, but no individual purchase receipt or license-scope evidence was verified in this execution.
- FootageCrate account level, download record and company/client project scope remain unverified.
- Keep the candidate records at SOURCE_REPORTED / RIGHTS_PENDING until the relevant license scope is confirmed.

## Indexing decision
- The formal local per-asset index remains header-only.
- The 51 files are in a separate candidate technical-preview index, not yet in the approved reusable-asset collection.
- The three directory-level candidate rows VFX-001, VFX-002 and VFX-004 were updated to PREVIEWED / RIGHTS_PENDING.
- No original files were moved, copied, renamed, modified or deleted.
- The incomplete brush/brushstroke download batch remains paused and untouched.

## Next step
Continue one bounded category at a time, next considering ink transitions (VFX-005/VFX-006), followed by fire/glow and AE/MOGRT templates. Keep known LookAE learning-only materials blocked for commercial use unless independent original authorization is produced.
