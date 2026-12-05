# VFX-011 — AE / MOGRT Camera Viewfinder Template Read-only Inventory

- Task ID: PERSONAL-AI-FOUNDATION-001
- ChatGPT Project: 全领域专家
- Date: 2026-12-05
- Status: TECHNICAL_METADATA_INVENTORY_VERIFIED / SOURCE_MATCH_VERIFIED / RIGHTS_PENDING / PREVIEW_BLOCKED_PENDING_LICENSE / RUNTIME_COMPATIBILITY_UNVERIFIED / NO_ASSETS_INDEXED
- Scope: read-only archive structure, CRC, MOGRT metadata, AEP readable strings, embedded source and disclaimer documents. No project execution, plugin installation, Adobe import test, or persistent image preview.

## 1. Official source match

- Product: Premium Overlays Camera Viewfinder — HUD Camera Frame Motion Effects Pack
- Author: Premiumilk
- VideoHive item: https://videohive.net/item/premium-overlays-camera-viewfinder/46093184
- Official license overview: https://videohive.net/licenses/standard
- The ZIP includes a VideoHive author-profile shortcut, not a purchase receipt or item-specific license certificate. The official item page independently matches the product name, author, 1.4 GB package size, AE/Premiere support, aspect-ratio variants, MOGRT count, and tutorial.

## 2. Archive integrity and structure

Two local copies were found. Both are 1,401,375,626 bytes and have the same SHA-256:
`5a5c23fd99f7b1f6182dce64b437d2dcb9ca3e2d1f0f0d0f45359c54a7c63229`

- 90 ZIP entries including 15 directory entries; 75 files.
- ZIP CRC verification passed (ZipFile.testzip() returned None).
- File counts: 36 MOGRT, 9 MOV, 18 PNG, 1 AEP, 1 MP4 tutorial, 1 MP3, 7 URL shortcuts, 1 RTF, 1 TXT.
- Both source copies remain unchanged; no cleanup or deletion was performed.

## 3. MOGRT metadata

All 36 MOGRT definition.json files were read.

- 4K: 9 × 3840×2160.
- HD: 9 × 1920×1080.
- SQUARE: 9 × 1080×1080.
- MOBILE: 8 × 1080×1920; Viewfinder_MOBILE_9.mogrt is 3413×1920 (16:9) despite being in the MOBILE folder and is flagged for manual review.
- All 36 report aelibCompliantVersion=201710, apiVersion=1.7, authorApp=aefx, platformSupport=ppro, and ArialMT.
- All 36 have an empty licenseID field. This is not proof of either authorization or infringement; it simply supplies no purchase evidence.
- Effect identifiers found are Adobe ADBE-prefixed controls/effects; no third-party plugin identifiers were found in the inspected metadata. The official product page also states “No Plugins Required”.
- MOGRT platformSupport points to Premiere Pro; the AEP is a separate After Effects project. Metadata values are not a substitute for a runtime compatibility test.

A file-level metadata CSV was created locally: `2026-12-05_VFX-011_MOGRT文件级元数据清单.csv`.

## 4. Software and runtime compatibility

The official item page specifies After Effects 2019+ and Premiere Pro 2021+. The official page states MOV with Alpha Channel, but the 9 MOV files were not individually ffprobed in this stage. The AEP was inspected only through its binary header and readable strings; it was not opened in After Effects. The MP4 tutorial was not played.

The installed local AE/Premiere versions remain UNVERIFIED because the current Remote allowed-directory scope does not include /Applications. No plugin was installed and no project file was executed.

## 5. Rights and use restrictions

The embedded LookAE disclaimer was decoded from GB18030. It says the download is for study/research only, must not be used commercially, and should be deleted within 24 hours; it attributes copyright to the original author/company and directs users to buy the original.

No VideoHive purchase order or license certificate was found inside the archive. A targeted Downloads filename search for videohive / envato / premiumilk / item ID 46093184 / invoice / receipt returned zero matches. This was a filename-only search of Downloads; email and other folders were not searched.

The official VideoHive license overview distinguishes:
- Regular: one end product for which end users are not charged; a freelancer/agency may charge for production services, but one license cannot cover multiple clients or jobs.
- Extended: one end product where end users are charged to use it.

## 6. Decision

- Official product identity: VERIFIED.
- ZIP structure, CRC and MOGRT metadata: VERIFIED.
- Official minimum software requirements: SOURCE_VERIFIED.
- User purchase, license type and allowed client/project scope: PENDING_VERIFICATION.
- LookAE non-commercial / 24-hour deletion disclaimer: VERIFIED.

Do not add this item to the formal asset index or use it in commercial output until independent VideoHive/Envato purchase evidence and the license scope are confirmed. Persistent thumbnails/previews were not generated from the LookAE copy because its embedded terms expressly limit it to study/research and require deletion within 24 hours. Original files were not deleted because no deletion authorization was given.

## 7. Next actions

1. Obtain the VideoHive/Envato order receipt, license certificate or account download/license record.
2. Match the license type to the intended end product, end-user payment status, client and project scope.
3. After rights clearance, generate the MOGRT thumbnail browser and controlled preview.
4. Verify installed AE/Premiere versions, then perform a controlled import test without installing unverified plugins.
5. Review the MOBILE_9 3413×1920 dimension anomaly.
6. Keep the formal asset index empty until all source, ownership, sensitivity and permitted-use checks pass.

## 8. Local evidence

Local records created and read back:
- `2026-12-05_VFX-011_AE-MOGRT模板只读核验记录.md`
- `2026-12-05_VFX-011_MOGRT文件级元数据清单.csv`

No private absolute local paths, raw source assets, or personal-context body were added to this Task Hub note.
