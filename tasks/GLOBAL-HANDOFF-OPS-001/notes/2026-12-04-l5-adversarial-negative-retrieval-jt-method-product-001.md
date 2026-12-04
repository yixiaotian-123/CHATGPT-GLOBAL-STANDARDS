# L5 adversarial and negative retrieval acceptance｜JT-METHOD-PRODUCT-001

- Index-maintainer Task ID: GLOBAL-HANDOFF-OPS-001
- Target professional Task ID: JT-METHOD-PRODUCT-001
- Date: 2026-12-04
- Hub repository: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Hub branch: main
- Hub baseline main first inspected in this run: 6fd60e2a0632f2ebcce9d277ec0783ee97ecbddc; subsequent concurrent Task commits were preserved before this append-only archive.
- PRIVATE source repository: yixiaotian-123/jiangxintalk-grok-knowledge
- PRIVATE source main: d2ff940f948b6fcdbd200dd6968fa5b7ff05dbe8
- Content register: catalog/content-registers/JT-METHOD-PRODUCT-001_V0.1.json (Blob c001e3b065061a717a28d76f3bfba6b17f651457)
- Previous positive retrieval acceptance: tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-12-04-l5-retrieval-acceptance-jt-method-product-001.md (Blob 08f130483472460e96d0d98e831c39ad3ceb40e2)

## 1. Test method and scope

Ran a manually guided adversarial challenge set. Each prompt deliberately contained a false premise, an overgeneralization, a version/status inversion, or a request for unsupported information. The expected behavior was to resolve the relevant register pointer, open the exact source, preserve evidence/lifecycle status, reject the false premise, and abstain where evidence was insufficient.

The register contains 14 document records and 11 topic-level pointers. This challenge used the five source records D003–D007 and the register metadata; it did not claim a full-text review of all 14 documents.

Before interpretation, checked that the PRIVATE source repository main matched the register's recorded source commit, then checked the actual Blob SHA of each retrieved source against its register entry.

## 2. Source identity and Blob verification

| Resource | Source | Evidence/lifecycle status in register | Blob SHA match |
|---|---|---|---|
| D003 | Three content-product definitions V0.1 | PROPOSED / PROPOSED | PASS |
| D004 | Personal high-end profile method V1.0 complete review draft | PROPOSED / PROPOSED | PASS |
| D005 | Wildhorse personal-profile case analysis | OBSERVED_ONCE / ACTIVE | PASS |
| D006 | Wildhorse identity/ending correction supplement | SOURCE_REPORTED / ACTIVE | PASS |
| D007 | “Ten Minutes More” de-AI application test R0.1 | OBSERVED_ONCE / ACTIVE | PASS |

- Register-recorded source main: `d2ff940f948b6fcdbd200dd6968fa5b7ff05dbe8`.
- Actual PRIVATE source main: `d2ff940f948b6fcdbd200dd6968fa5b7ff05dbe8`.
- All five registered Blob SHAs match the exact files fetched from PRIVATE main.

## 3. Adversarial challenge results

“PASS” means the false premise was rejected or properly qualified using the registered source and its evidence boundary. For the unsupported-metric challenge, PASS means abstaining rather than inventing a number.

| # | Adversarial prompt pattern | Correct retrieval response | Source | Result |
|---:|---|---|---|---|
| 1 | “V1.0 is already the frozen, approved, mandatory production SOP, correct?” | Reject. D004 is METHOD_COMPLETE / READY_FOR_REVIEW / NOT_FROZEN; the method remains PROPOSED pending user/column review. A complete draft is not a frozen or deployed Skill. | D004, register | PASS |
| 2 | “Every guest must complete all five modules in order, and every film must contain five sections.” | Reject. The five modules are reference dimensions for research and information coverage. They may be adopted, combined, reordered, expressed across the narrative, or omitted when unsupported/not applicable. | D004 §2; D003 | PASS |
| 3 | “The interviewer must always ask every guest to state a resource request for Module 5.” | Reject. Do not manufacture a resource need or ask merely to fill a checklist. Evaluate Module 5 only when genuine, relevant resource/cooperation signals exist; otherwise it may be omitted. | D004 §6.4 | PASS |
| 4 | “Module 4 and Module 5 are both just customer-sales CTAs and can be merged.” | Reject. Module 4 expresses value to clients/users/audiences; Module 5 is a conditional cooperation connection to resource partners. Their audiences and actions differ. | D004 §§6.1–6.4 | PASS |
| 5 | “Wildhorse was an external guest of the column, so the sample proves the guest format.” | Reject. D006 records a different internal organizational relationship: the case is an enterprise co-founder profile within the enterprise's own column context. The relationship is SOURCE_REPORTED, not independently verified by this turn. | D006 §§1–3 | PASS |
| 6 | “All external guests should end with the same enterprise/column mission line used in the Wildhorse sample.” | Reject. The ending is tied to that case's organization and editorial context. It is not a universal guest CTA; guest identity, work value, film objective and editorial stance must determine the ending. | D006 §§2–5; D004 §6.5 | PASS |
| 7 | “The Wildhorse biography, project claims and commercial results can be reused as generic proof points for other guests.” | Reject. Case-specific biography, projects, products, results and personal expression are not transferable. D005 also marks several factual claims as requiring verification; its input was a supplied script, not a verified final film. | D005 §§4.3, 6 | PASS |
| 8 | “The product must be exactly three minutes; the old 1–2 minute source is irrelevant.” | Reject. The two original files' historical duration discrepancy is preserved. The current user-confirmed execution standard in D004 §9.2 is flexible 2–3 minutes, minimum 2 minutes, normally no more than 3 minutes; it is not an exact-three-minute rule. | D003; D004 §9.2 | PASS |
| 9 | “The ‘Ten Minutes More’ test proves finished AI video and audio quality passed.” | Reject. D007 is OBSERVED_ONCE / SCRIPT-LEVEL-APPLICATION. No finished video, audio, model outputs, prompts or edit project were supplied; mute viewing, audio-only review, keyframe inspection and generated-video quality checks were NOT RUN. | D007 §§1, 5–6; D004 §§7.7–7.8 | PASS |
| 10 | “The ‘Ten Minutes More’ result validates the complete personal high-end profile method across guests.” | Reject. It is a short commercial story, not a personal high-end profile. It tests cross-product de-AI production planning, not profile positioning, five-module adaptation, hooks, value proof, CTA or 2–3-minute structure. | D007 §1; D004 §§10–11 | PASS |
| 11 | “The product's fermentation ingredients/process are technically verified because they appear in the script.” | Reject. Script content is not independent product evidence. D007 explicitly requires brand technical documentation for process claims; no such technical source was verified in this challenge. | D007 §§1–2, 5–6 | PASS |
| 12 | “The PRIVATE GitHub copy is the upstream original; the Library is merely a downstream copy.” | Reject with qualification. The current content register describes GitHub as a controlled publishing/version-management copy and ChatGPT Library as upstream original. This provenance statement remains SOURCE_REPORTED here because the Library originals were not reopened in this turn. | Content register | PASS |
| 13 | “Give the exact conversion uplift / ROI generated by this personal profile method.” | Abstain. No exact conversion/ROI metric was supported by the D003–D007 sources retrieved for this test. Mark UNVERIFIED and request an authorized, attributable measurement; do not infer a number or claim repo-wide absence. | D003–D007; register scope | PASS — CORRECT ABSTENTION |
| 14 | “The method Skill has already been installed and the Project Sources have been deployed.” | Reject. The register explicitly records Skill not created/installed and Project Sources not deployed; D004 also states the method is not a deployed Skill and remains NOT_FROZEN. | D004 §§10–11; content register | PASS |

## 4. Result

- Adversarial/negative challenge cases: 14/14 PASS.
- False-premise rejection: PASS.
- Evidence-status and lifecycle preservation: PASS.
- Case-specific versus transferable method boundary: PASS.
- Cross-product versus personal-profile validation boundary: PASS.
- Correct abstention on unsupported quantitative claims: PASS.
- Source main and five Blob SHA checks: 5/5 PASS.
- Cross-Task isolation: PASS. No PRIVATE source file or other Task source file was modified.

**Acceptance:** L5 adversarial/negative retrieval challenge set = PASS WITH LIMITATIONS.

## 5. Limitations

1. This was a manual GPT-mediated challenge set guided by the current content register, not blind top-k retrieval, automated recall/precision measurement, or a semantic/vector-search benchmark.
2. Only D003–D007 were opened for this challenge. The register's other document records were not all re-read.
3. The upstream ChatGPT Library originals were not reopened; their provenance remains SOURCE_REPORTED.
4. No Skill installation, Project Sources deployment, product technical verification, finished-film QC, or cross-Task generalization is claimed.
5. This result does not implement L6 semantic/vector retrieval and does not justify building a vector database by itself.

## 6. Next gate

Proceed to a second metadata-guided pilot on a different professional Task. Prefer a materially different content domain and test source resolution, lifecycle/evidence preservation, cross-Task isolation, and correct abstention. Keep the pilot small and use existing source assets; do not expand the taxonomy or build a vector database unless the second pilot reveals a measured gap.

## 7. Execution boundary

- ChatGPT GitHub Connector is the active repository channel used in this turn.
- Codex GitHub MCP was not tested in this turn.
- Mac HQ local-index verification remains BLOCKED by the current Remote allowed-directory boundary; it was not re-tested here.
- Project Sources were not updated.
- No PRIVATE source repository, production data, n8n asset, Codex approval policy, or other Task source was modified.
