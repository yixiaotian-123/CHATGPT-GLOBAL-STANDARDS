# CHATGPT-GLOBAL-STANDARDS

**Purpose:** Account-wide governance standards for long-running ChatGPT projects, independent tasks, source libraries, handoffs, and traceable knowledge growth.

## Start here

1. Read [GLOBAL_STANDARDS.md](GLOBAL_STANDARDS.md).
2. Read [PROJECT_REGISTRY.md](PROJECT_REGISTRY.md) to identify the correct independent project.
3. For a continuing task, locate its Task ID and read the latest handoff snapshot and subsequent stage records.
4. Read [CHATGPT_GITHUB_CONNECTION_AND_ACCEPTANCE.md](CHATGPT_GITHUB_CONNECTION_AND_ACCEPTANCE.md) to configure and test ChatGPT access.
5. Use [PROJECT_ONBOARDING_TEMPLATE.md](PROJECT_ONBOARDING_TEMPLATE.md) for new projects and [KNOWLEDGE_UPDATE_TEMPLATE.md](KNOWLEDGE_UPDATE_TEMPLATE.md) for controlled learning updates.

## Key documents

| File | Purpose |
|---|---|
| `GLOBAL_STANDARDS.md` | Account-wide governance and project delivery standard |
| `PROJECT_REGISTRY.md` | Independent project and Task ID registry |
| `HANDOFF_TEMPLATE.md` | Cross-conversation task handoff |
| `ACCOUNT_CUSTOM_INSTRUCTIONS_ADDENDUM.md` | Compact addition to existing account custom instructions |
| `CHATGPT_GITHUB_CONNECTION_AND_ACCEPTANCE.md` | GitHub connection, Project Sources and new-chat acceptance |
| `PROJECT_ONBOARDING_TEMPLATE.md` | Standard project setup checklist |
| `KNOWLEDGE_UPDATE_TEMPLATE.md` | Evidence-based knowledge update proposal |
| `GLOBAL_HANDOFF_CHATGPT-GLOBAL-001_2026-11-07.md` | Original CHATGPT-GLOBAL-001 deployment handoff |
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-11_R02.md` | Previous GLOBAL-HANDOFF-OPS-001 handoff snapshot (preserved) |
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-11_R03.md` | Previous GLOBAL-HANDOFF-OPS-001 handoff snapshot (preserved) |
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-11_R04.md` | Previous handoff snapshot (preserved) |
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-11_R05.md` | Previous handoff snapshot (preserved) |
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-12_R06.md` | Previous snapshot; V1.5 CAS lock and authentication review |
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-12_R07.md` | Previous snapshot; preserved |
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-12_R08.md` | Previous snapshot; dual-index reconciliation |
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-14_R09.md` | Previous snapshot; Codex Desktop OAuth MCP probe |
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-19_R19.md` | Previous handoff snapshot; preserved |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-11_02_FRESH_CHAT_ACCEPTANCE.md` | Fresh-chat handoff acceptance results and evidence boundaries |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-11_03_V1_FINAL_ACCEPTANCE.md` | V1.0 final acceptance and freeze scope |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-11_04_V15_EVENT_INTAKE.md` | V1.5 event intake prototype, tests and limitations |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-12_05_V15_AUTH_CAS_LOCK.md` | CAS concurrency-lock verification |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-12_06_V15_BEARER_AUTH_MODE.md` | OAuth2 Bearer-only configuration and external-auth limitations |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-12_06_FRESH_CHAT_ACCEPTANCE_R06.md` | Previous fresh-chat acceptance record |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-12_07_R07_R08_INDEX_RECONCILIATION.md` | Previous R07/R08 and dual-index reconciliation record |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-14_08_CODEX_DESKTOP_MCP_PROBE.md` | Codex Desktop OAuth MCP probe |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-19_18_CODEX_GITHUB_MCP_READONLY_ACCEPTANCE.md` | Stage 18; Codex Desktop GitHub MCP read-only acceptance and evidence boundaries |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-20_19_GITHUB_CONNECTOR_WRITE_AND_CODEX_MCP_BLOCKER.md` | Stage 19; ChatGPT GitHub connector write/read-back verified; Codex Desktop MCP remains unverified |
| `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_ACCEPTANCE.md` | Dynamic fresh-chat acceptance instructions for the 全领域专家 Project |
| `GLOBAL_HANDOFF_JT-GUEST-ZCY-001_2026-11-19_R01.md` | First guest task handoff: 张超元（张校）; separate from Bot-team work |
| `STAGE_RECORD_JT-GUEST-ZCY-001_2026-11-19_01_HANDOFF_R01.md` | Stage record for the first guest task cross-chat handoff |

## Connected project repositories

- [AIVP](https://github.com/yixiaotian-123/AIFILM-SKILL-001) — project-specific AI film production knowledge.
- [匠心Talk](https://github.com/yixiaotian-123/jiangxintalk-grok-knowledge) — independent knowledge base; do not mix with AIVP.
- Current project `吉他吉AI提示词智能体`: repository not yet confirmed; do not assume a repository name.

## ChatGPT integration note

The GitHub connector reads authorized repositories on demand; it does not sync a repository into Project Sources. The standard GitHub app is read-only. For stable project context, upload the required source files to that Project's Sources and verify the list. See [connection and acceptance](CHATGPT_GITHUB_CONNECTION_AND_ACCEPTANCE.md).

## Important capability boundary

A GitHub repository is persistent, versioned external knowledge. It does not automatically become the memory or instruction set of every ChatGPT conversation or custom GPT. Each GPT/chat must have a supported GitHub connection, project source, or other explicit retrieval mechanism, and actual access must be tested. Repository updates do not train model weights.

## GLOBAL-HANDOFF-OPS-001 history

| Snapshot / stage | Purpose |
|---|---|
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-14_R10.md` | OAuth metadata test and security boundary finding |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-14_09_MCP_OAUTH_METADATA_TEST.md` | Workflow-level resource metadata returned 404 |
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-15_R12.md` | Production resource metadata verified, probe unpublished |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-15_11_PRODUCTION_RESOURCE_METADATA_VERIFICATION.md` | Production endpoint challenge and resource metadata verification |
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-15_R13.md` | OAuth DCR/PKCE/resource audience compatibility review |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-15_12_OAUTH_CLIENT_COMPATIBILITY_REVIEW.md` | Official OAuth requirements and n8n metadata comparison |
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-15_R14.md` | n8n user, role, project and plan capability audit |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-15_13_N8N_ROLE_AND_PLAN_CAPABILITY_AUDIT.md` | Read-only least-privilege capability review |
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-18_R15.md` | Billing/plan check and architecture decision gate |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-18_14_BILLING_AND_PLAN_READONLY_CHECK.md` | Billing/plan read-only verification |
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-18_R16.md` | Dedicated n8n instance selected |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-18_15_ARCHITECTURE_DECISION.md` | Current n8n vs dedicated instance vs OAuth proxy |
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-18_R17.md` | Dedicated n8n Cloud account/instance precheck |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-18_16_N8N_CLOUD_INSTANCE_PRECHECK.md` | Cloud instance creation and pricing precheck |
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-18_R18.md` | Second-email validation; proposed email already belongs to current instance |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-18_17_SECOND_EMAIL_VALIDATION.md` | Live dashboard validation of email/account boundary |
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-19_R19.md` | Latest handoff snapshot |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-19_18_CODEX_GITHUB_MCP_READONLY_ACCEPTANCE.md` | Codex Desktop GitHub MCP read-only acceptance |

| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-20_R20.md` | Latest handoff snapshot; final gap audit and go-live gates |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-20_21_FINAL_GAP_AUDIT_AND_GO_LIVE_GATE.md` | Stage 21; final capability gap audit and go-live blockers |

| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-21_R21.md` | Previous snapshot; direct architecture decision |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-21_22_DIRECT_ARCHITECTURE_AND_USABLE_WORKFLOW.md` | Stage 22; direct GitHub + Mac explicit archive architecture |
| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-21_R22.md` | Current snapshot; explicit archive MVP and remaining acceptance gaps |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-21_23_MVP_RUNBOOK_AND_LOCAL_MIRROR_ACCEPTANCE.md` | Stage 23; MVP runbook and local mirror acceptance |
| `GLOBAL-HANDOFF-OPS-001_RUNBOOK_EXPLICIT_ARCHIVE.md` | Operational instructions for explicit GitHub and Mac dual archive |
| `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_QUICKSTART.md` | Quick-start instruction for dynamic task takeover in a new chat |

| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-21_R23.md` | Current snapshot; Codex MCP runtime probe and go-live status |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-21_24_CODEX_MCP_RUNTIME_PROBE_AND_GO_LIVE_STATUS.md` | Stage 24; Codex MCP runtime probe and explicit archive MVP status |

| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-21_R24.md` | Current handoff snapshot; full dialogue review and restored Remote access |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-21_25_FULL_DIALOG_REVIEW_AND_NEW_CHAT_HANDOFF.md` | Stage 25; full task review and new-chat handoff |
| `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-21_R24.md` | Complete new-chat handoff package R24; task history, current evidence, constraints and next actions |

| `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-21_R25.md` | Current snapshot; P0 local index reconciliation completed |
| `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-21_26_P0_LOCAL_INDEX_RECONCILIATION_AND_HANDOFF.md` | Stage 26; P0 local index reconciliation and handoff |
| `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-21_R25.md` | Current complete new-chat handoff package R25 |


## GLOBAL-HANDOFF-OPS-001 historical pointer — R26 / Stage27 (superseded by R28)

The current task status is defined by `PROJECT_REGISTRY.md` and the following latest records (do not rely on older duplicated `current/latest` labels above):

- Snapshot: `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-23_R26.md`
- Stage record: `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-23_27_SECOND_STAGE_ACCEPTANCE_AND_ARCHIVE.md`
- Complete new-chat package: `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-23_R26.md`
- Historical Stage27 conclusion: CONDITIONAL / NOT FULL PASS. This was superseded after Stage29 audited a later 16:18 Codex session and verified P2/P3. See Stage29 for the corrected evidence.


## GLOBAL-HANDOFF-OPS-001 authoritative pointer — R27 / Stage28 (2026-11-23)

- Latest snapshot: `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-23_R27.md`
- Latest stage: `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-23_28_HISTORICAL_ARCHIVE_RECOVERY_AND_RUNTIME_GATE.md`
- Latest new-chat package: `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-23_R27.md`
- Stage28: nine missing historical Mac archive files restored from GitHub main and verified 9/9 by Git Blob SHA; Stage19/20 local originals preserved and canonical GitHub copies saved separately.
- Runtime gate: Codex GitHub MCP config exists; actual read remains UNVERIFIED and write remains BLOCKED/UNVERIFIED. Explicit ChatGPT GitHub + Mac Remote archive MVP remains usable. Project Sources and isolated new-chat acceptance remain outstanding.



## GLOBAL-HANDOFF-OPS-001 current authoritative pointer — R28 / Stage29 (2026-11-23)

- Latest snapshot: `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-23_R28.md`
- Latest stage: `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-23_29_CODEX_MCP_FULL_WRITE_ACCEPTANCE_AND_INDEX_RECONCILIATION.md`
- Latest new-chat package: `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-23_R28.md`
- Codex MCP P2 read and P3 write/read-back: VERIFIED from actual local Codex session events. The isolated test branch/file/commit and exact 296-character read-back are recorded in Stage29.
- Stage28 recovered nine historical files (9/9 SHA) and preserved Stage19/20 originals plus GitHub canonical copies.
- Project Sources deployment and isolated fresh-chat acceptance remain UNVERIFIED; full-chat background listener is NOT IMPLEMENTED.


## JT-GUEST-LX-001 — Third guest task (2026-11-23)

- Guest: 雷旭, third 《匠心Talk》 guest.
- Snapshot: `GLOBAL_HANDOFF_JT-GUEST-LX-001_2026-11-23_R01.md`
- Stage record: `STAGE_RECORD_JT-GUEST-LX-001_2026-11-23_01_TASK_INITIALIZATION.md`
- Current stage: 01 Guest identified; personal source materials and earlier wardrobe/scene discussion remain to be recovered.

## GLOBAL-HANDOFF-OPS-001 current authoritative pointer — R29 / Stage30 (2026-11-23)

- Current ChatGPT Project: `全局任务交接中枢｜GLOBAL-HANDOFF-OPS`.
- Historical Project ownership in R28/Stage29 remains `全领域专家`; the original records are preserved.
- Latest snapshot: `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-23_R29.md`.
- Latest stage: `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-23_30_NEW_PROJECT_MIGRATION_AND_SOURCES_AUDIT.md`.
- Latest complete new-chat package: `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-23_R29.md`.
- Stage30 records the Project migration and the actual Project Sources audit: 13 Project-backed files are readable; among 12 files with GitHub main counterparts, 3 Blob SHAs match and 9 do not.
- Project Sources refresh remains blocked pending the Project Sources management UI; isolated fresh-chat acceptance remains UNVERIFIED until run in a separate chat in the new Project.
- Codex GitHub MCP P2/P3 remain VERIFIED as recorded in Stage29; not repeated. Full-chat background monitoring remains NOT IMPLEMENTED.
- Migration status: CONDITIONAL, not final FULL PASS.

## GLOBAL-HANDOFF-OPS-001 current authoritative pointer — R30 / Stage31 (2026-11-24)

- Current ChatGPT Project: `全局任务交接中枢｜GLOBAL-HANDOFF-OPS`.
- Historical Project ownership in R28/Stage29 remains `全领域专家`; original records are preserved.
- Latest snapshot: `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-24_R30.md`.
- Latest stage: `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-24_31_FINAL_NEW_PROJECT_HANDOFF_ACCEPTANCE.md`.
- Latest complete new-chat package: `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-24_R30.md`.
- Stage31 records the user-reported independent new-chat acceptance as SOURCE_REPORTED PASS; this chat independently verified GitHub main, the latest Registry 1.3.0 baseline, R29/Stage30/R29 package, and Mac pre-sync Registry/index state.
- User-reported Project Sources audit: 15 files, 14/15 SHA matches; PROJECT_REGISTRY was stale. Stage30's 13-file / 3-of-12 result is historical only.
- Mac root and Task directory Registry/README/CHANGELOG, R30, Stage31, R30 package and local indexes have now been written and SHA-verified against GitHub main (VERIFIED). Current migration remains CONDITIONAL only pending Project Sources management-UI refresh, addition of R30/Stage31/R30 package, and final Sources read-back.
- Codex GitHub MCP P2/P3 remain historical VERIFIED from Stage29 and were not retested. Full-chat background monitoring remains NOT IMPLEMENTED.

## Registry correction — 1.3.4 (2026-11-24)

- The GLOBAL-HANDOFF-OPS-001 row in PROJECT_REGISTRY was corrected to remove an obsolete main HEAD reference and distinguish the user-reported 15-source / 14-of-15 audit from the current, still-pending Project Sources refresh.
- No other Task records were modified. The current handoff remains R30 / Stage31 / R30 package; GitHub and Mac mirror synchronization is VERIFIED, while Project Sources deployment remains CONDITIONAL.


## GLOBAL-HANDOFF-OPS-001 current authoritative pointer — R31 / Stage32 (2026-11-24)

- Current ChatGPT Project: `全局任务交接中枢｜GLOBAL-HANDOFF-OPS`; Task ID remains `GLOBAL-HANDOFF-OPS-001`.
- Historical Project ownership in R28/Stage29 remains `全领域专家`; original records are preserved.
- Latest snapshot: `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-24_R31.md`.
- Latest stage: `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-24_32_PROJECT_SOURCES_AND_MAC_FINAL_AUDIT.md`.
- Latest complete new-chat package: `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-24_R31.md`.
- Stage32 verified the post-cleanup Project Sources list at 18/18 Git Blob SHA matches against the GitHub main tree at that audit point; the obsolete Registry 1.2.8 source is no longer listed.
- Mac root and Task mirrors now contain the latest Registry, README and CHANGELOG; the Task mirror also contains R31, Stage32 and the R31 new-chat package. All six latest GitHub files were copied and their local git hash-object values matched the corresponding GitHub main Blob SHAs (VERIFIED); both local indexes were updated and read back. Project Sources still require replacement of the three navigation files and addition of the three R31/Stage32 artifacts.
- Independent new-chat acceptance remains SOURCE_REPORTED PASS, not directly re-executed in this chat. Overall migration remains CONDITIONAL until that independent test is repeated and latest Project Sources are refreshed/read back.
- Codex GitHub MCP P2/P3 remain historical VERIFIED from Stage29; not retested. Full-chat background monitoring remains NOT IMPLEMENTED.


## AI-AUTO-EDIT-V2-001 — AI自动剪辑专业 Skill 与真实商业影片实战（PROVISIONAL）

- Task ID：`AI-AUTO-EDIT-V2-001`（沿用本地历史候选编号，待用户正式确认）
- Snapshot R01：`GLOBAL_HANDOFF_AI-AUTO-EDIT-V2-001_2026-11-24_R01.md`
- Stage 01：`STAGE_RECORD_AI-AUTO-EDIT-V2-001_2026-11-24_01_BASELINE_RESET_AND_COMMERCIAL_BENCHMARK_DISCOVERY.md`
- 当前主线：复用成熟专业剪辑 Skill 与工具，以完整真实商业影片验证导演、叙事、镜头、音乐、声音、调色、NLE 工程及成片质量。
- 当前阻塞：匠仓十周年盛典本地素材仅完成只读目录清点；全量分析与独立工作副本尚未获用户授权。详见 R01。

## GLOBAL-HANDOFF-OPS-001 current authoritative pointer — R32 / Stage33 (2026-11-25)

- Current ChatGPT Project: `全局任务交接中枢｜GLOBAL-HANDOFF-OPS`; Task ID remains `GLOBAL-HANDOFF-OPS-001`.
- Historical Project ownership in R28/Stage29 remains `全领域专家`; original records are preserved.
- Latest snapshot: `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R32.md`.
- Latest stage: `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_33_NEW_CHAT_ACCEPTANCE_AND_R32_ARCHIVE.md`.
- Latest complete new-chat package: `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R32.md`.
- Stage33 directly re-executed dynamic new-chat takeover in this Project: GitHub governance entry reads, Registry-driven R31/Stage32/R31-package discovery and full reads, plus Mac index/site checks all passed (VERIFIED).
- Immediately before this archive, the current Project Sources list contained 20 project-backed files; all 20 original-byte Git Blob SHAs matched the GitHub main recursive tree (VERIFIED). This is a pre-archive baseline only.
- After the new archive commits, Project Sources must replace PROJECT_REGISTRY.md, README.md and CHANGELOG.md, and add Stage33, R32 and the R32 new-chat package. Until the Project Sources management UI update and final read-back, overall status remains CONDITIONAL.
- Mac root/Task mirrors for Registry/README/CHANGELOG, R32, Stage33 and R32 package passed 9/9 Blob SHA write-after-read-back checks (VERIFIED). The 23-file Project Sources update package is prepared and ZIP integrity checked; actual Sources UI deployment and final read-back remain pending. TaskHubMirror is a separate Git clone and does not automatically update HQ archives or Project Sources.
- Codex GitHub MCP P2/P3 remain historical VERIFIED from Stage29 and were not retested. n8n remains paused as a go-live dependency. Full-account background chat monitoring/automatic saving remains NOT IMPLEMENTED.


## GLOBAL-HANDOFF-OPS-001 authoritative pointer — R33 / Stage34 (2026-11-25)

- Current ChatGPT Project: `全局任务交接中枢｜GLOBAL-HANDOFF-OPS`; historical R28 / Stage29 ownership remains `全领域专家` and is preserved.
- Task ID: `GLOBAL-HANDOFF-OPS-001`.
- Latest snapshot: `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R33.md`.
- Latest stage record: `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_34_FINAL_CONSISTENCY_AND_SOURCES_REFRESH.md`.
- Latest new-chat package: `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R33.md`.
- Main workflow: ChatGPT GitHub tools plus Mac Remote explicit dual archive; Codex handles engineering; GitHub MCP is optional; n8n is paused as a go-live dependency.
- Project Sources: previous 23 sources were verified against the pre-update main tree. This archive changes three navigation files and adds three handoff files; replace/add those six files in Project Sources, then verify all 26 source Blob SHAs before declaring FULL PASS.
- Full-account background chat listening and automatic saving remain NOT IMPLEMENTED.
