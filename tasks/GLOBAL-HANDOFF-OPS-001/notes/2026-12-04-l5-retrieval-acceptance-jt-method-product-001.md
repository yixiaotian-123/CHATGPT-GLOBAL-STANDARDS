# L5 metadata-guided retrieval acceptance pilot｜JT-METHOD-PRODUCT-001

- Index-maintainer Task ID: GLOBAL-HANDOFF-OPS-001
- Target professional Task ID: JT-METHOD-PRODUCT-001
- Date: 2026-12-04
- Hub repository: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Hub branch: main
- Hub parent main: 8d812777672a2939553ad22877b0dcb277cb0cbd
- Target repository: yixiaotian-123/jiangxintalk-grok-knowledge (PRIVATE)
- Target main: d2ff940f948b6fcdbd200dd6968fa5b7ff05dbe8
- Prior classification pilot: tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-12-04-l4-l5-content-classification-pilot-jt-method-product-001.md (Blob f5daff84a2fdacf5485e4a96785db35d76917c34)
- Content register: catalog/content-registers/JT-METHOD-PRODUCT-001_V0.1.json (Blob c001e3b065061a717a28d76f3bfba6b17f651457)

## 1. Acceptance method

Tested the six retrieval domains proposed by the prior pilot. For each natural-language question, used the L5 content register to resolve topic pointers to resource IDs, opened the exact file in the PRIVATE source repository, checked its returned Git Blob SHA against the register, and then reported both the answer and its evidence/transfer boundary.

This is a manual GPT-mediated, metadata-guided retrieval test. It is not an automated semantic/vector search test and does not demonstrate an L6 service.

## 2. Six query results

| Query domain | Correct source resolution | Evidence and boundary returned | Result |
|---|---|---|---|
| Three content-product definitions | D003 — `02_专业方法/JT-METHOD-PRODUCT-001/匠心Talk三类内容产品定义与GPT专业制作方法_整合审查_V0.1.md`; Blob `6de8bccc7b081794551c0998ab8eee3069b889e3` | Overall method V0.1 is PROPOSED. A/B are working names; the personal high-end profile is a separate product. The three products must not be created by mechanically splitting one interview. | PASS |
| Whether all five profile modules are mandatory; M4/M5 distinction | D004 — `02_专业方法/JT-METHOD-PRODUCT-001/个人高端名片片创作方法_V1.0_完整审阅稿.md`; Blob `af787c009d3959651540f1e854ff07b9907c44d9` | V1.0 is READY_FOR_REVIEW / NOT_FROZEN; method status PROPOSED. The user-confirmed principle is that five modules are reference dimensions, not a mandatory five-part script. M4 expresses value to clients/audiences; M5 is a conditional resource-partner connection. | PASS |
| Wildhorse case relation, ending and CTA transfer boundary | D005 — `02_专业方法/JT-METHOD-PRODUCT-001/案例拆解/野马个人高端名片样片方法拆解_2026-12-01.md`; Blob `9efafa2e54f20fb45d83abdc74fe693bc29c76d8`. D006 — `02_专业方法/JT-METHOD-PRODUCT-001/案例拆解/野马个人高端名片样片方法拆解_纠偏补充_2026-12-01.md`; Blob `69497adc0887832b854acc403f4a575b7fdd0d97`. Cross-check: D004 §6. | D005 is OBSERVED_ONCE (user-supplied script analysis, not a verified final film). D006 records the user-reported organization relationship as SOURCE_REPORTED; its ending interpretation is INFERRED / PROPOSED. The company/column mission ending is case-specific and must not be copied as a universal external-guest CTA or confused with M5. | PASS |
| Personal profile duration | D004 §9.2; same Blob as above. | The document records the user-confirmed current standard: normally 2–3 minutes; richer material 2:30–3:00; concise material 2:00–2:30; minimum 2:00; normally no more than 3:00 without separate approval. The older source-duration discrepancy (1–2 minutes versus 3 minutes) remains SOURCE_REPORTED; it does not override the current user-confirmed execution rule. | PASS |
| De-AI execution method | D004 §§7.2–7.8; D007 — `02_专业方法/JT-METHOD-PRODUCT-001/案例验证/十分钟后再走_去AI感实操应用测试_R0.1.md`; Blob `e45da44a42c9bfac6a472e037a8a9fd2e2d8c5c6`. | D004's method remains PROPOSED. It separates real shooting, real-footage enhancement, generated explanatory shots and reenactment; prioritizes real people/actions/space/sound, single-shot physical logic, continuity and targeted repair. D007 is OBSERVED_ONCE at script/production-design level only. | PASS |
| Whether finished-film validation is complete | D007 §§5–7 and D004 §10; same D007 Blob above. | Script-level planning passed for shot-source assignment, risk controls and production design. No finished video, audio, generated keyframes, model outputs or edit project were available; mute viewing, audio-only review, keyframe review and actual generated-video quality checks are NOT RUN / UNVERIFIED. Product-process claims also require brand technical evidence. | PASS |

## 3. Result

- Correct source resolution: 6/6.
- Correct evidence-status and lifecycle distinction: 6/6.
- Correct case-transfer / product-boundary interpretation: 6/6.
- Cross-Task isolation: PASS. Only the GLOBAL-HANDOFF-OPS-001 catalog-maintenance record is changed; no JT-METHOD-PRODUCT-001 source file is modified.
- Privacy: PASS. The public Task Hub records only resource IDs, exact paths, Blob SHAs, statuses and retrieval outcomes; no PRIVATE source text is copied.

**Acceptance:** L5 metadata-guided retrieval pilot = PASS WITH LIMITATIONS. This is not an L6 semantic/vector-search pass.

## 4. Limitations and next gate

1. The retrieval was manually guided by the current metadata register; this is not a blind top-k ranking or automated recall/precision benchmark.
2. The test covers one professional Task with 14 document records and 11 topic-level pointers; cross-Task generalization is not established.
3. The upstream ChatGPT Library originals and cited user-uploaded DOCX originals were not reopened in this turn. Their provenance remains SOURCE_REPORTED where recorded.
4. V1.0 remains READY_FOR_REVIEW / NOT_FROZEN. No GPT Skill installation, Project Sources deployment, generated-video validation or finished-film QC is claimed.
5. Next, run adversarial/negative retrieval questions for version confusion, case-to-guest transfer, unsupported claims and false completion. If that passes, run a second metadata-guided pilot on a different professional Task. Do not build a vector database unless measured retrieval failures show that the current metadata/pointer approach is insufficient.

## 5. Execution boundary

- GitHub Connector is the active ChatGPT repository channel in this turn; this does not verify Codex GitHub MCP or Mac file access.
- Mac HQ local-index verification is BLOCKED: the connected Remote device's current allowed directories do not include the HQ archive path. No Remote configuration or permission was changed.
- No Project Sources, private source repository, production data, n8n asset, Codex approval policy, or other Task was modified.
