# CHAR-001 — First-Level Category Map and Subfolder Counts

- Task ID: PERSONAL-AI-FOUNDATION-001
- ChatGPT Project: 全领域专家
- Date: 2026-12-05
- Branch: feat/personal-ai-foundation-001-2026-12-05
- Status: CATEGORY_MAP_CREATED / 60_DIRECTORY_ROWS / TOP_LEVEL_FILETYPE_COUNTS_VERIFIED / NO_ASSETS_INDEXED

## 1. Mapping artifact

A local CSV map was created and read back:
- CHAR-001_目录分类映射.csv
- 60 directory rows.
- Fields include hierarchy level, top-level category, relative directory, parent, direct file counts and recursive PNG/TXT/DOCX/other counts.
- The map records directory structure only; it does not claim that image and prompt files are individually matched.

## 2. Root structure

There are 12 top-level directories:
- 11 character-asset collections.
- 1 ancillary directory containing only a promotional DOCX, excluded from character assets.

The bounded root still contains 5,063 actual files: 4,277 PNG, 785 TXT and 1 DOCX; 5,135 macOS sidecar/metadata entries were excluded.

## 3. Verified top-level file-type distribution

| Collection | Total | PNG | TXT | DOCX |
|---|---:|---:|---:|---:|
| 200 xianxia/fantasy character cards + prompts | 420 | 200 | 220 | 0 |
| 200 ancient rural character cards + prompts | 220 | 200 | 20 | 0 |
| 200 ancient romance three-view characters + prompts | 220 | 200 | 20 | 0 |
| 200 modern rural character cards + prompts | 220 | 200 | 20 | 0 |
| 200 modern urban character cards + prompts | 220 | 200 | 20 | 0 |
| Seven Chinese 3D animation/game-CG sets | 1,920 | 1,600 | 320 | 0 |
| Ming Dynasty characters | 440 | 400 | 40 | 0 |
| Ancient romance characters | 440 | 400 | 40 | 0 |
| Wuxia character assets | 440 | 400 | 40 | 0 |
| Medieval European characters | 275 | 250 | 25 | 0 |
| Modern Western characters | 247 | 227 | 20 | 0 |
| Ancillary AI aggregation-site promotion | 1 | 0 | 0 | 1 |

## 4. Structural observations

- The seven Chinese 3D sets are internally split into distinct groups, including urban, modern rural/planting, youth campus, 1980s/1990s, ancient, xianxia and mecha.
- Some groups use 200 image sheets plus 20 grouped prompts; one modern-rural 3D group uses 200 images plus 200 individual prompt files.
- The xianxia collection contains 200 PNG asset cards, 200 individual prompt files and 20 grouped prompt files.
- Medieval Europe contains 250 PNG and 25 TXT across civilian and king/noble/knight subgroups.
- Preserve the different directory structures; do not force all groups into a single file-numbering assumption.

## 5. Next action and limits

Continue with a bounded image/prompt correspondence test, starting with one representative collection and stable numbering. The current map is verified at the directory and extension-count level only. No full prompt-image matching, full-collection hash deduplication, authorization review or formal asset indexing has been performed. Original files remain unchanged.
