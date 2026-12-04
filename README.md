## Latest L5 adversarial retrieval acceptance — 2026-12-04

The Task-first catalog and content-level register now support a second manual challenge: 14 adversarial/negative questions against JT-METHOD-PRODUCT-001 were correctly rejected or qualified (14/14 PASS). The challenge re-opened five registered PRIVATE source files and matched all five Blob SHAs to the content register. It preserved method lifecycle, case-transfer, product-claim, script-versus-finished-film, source-provenance and abstention boundaries.

Start at [catalog/README.md](catalog/README.md), then use [catalog/TASK_INDEX.md](catalog/TASK_INDEX.md), [catalog/CONTENT_TAXONOMY_V1.md](catalog/CONTENT_TAXONOMY_V1.md), [catalog/REPOSITORY_FILE_INDEX.json](catalog/REPOSITORY_FILE_INDEX.json), and the [JT-METHOD-PRODUCT-001 content register](catalog/content-registers/JT-METHOD-PRODUCT-001_V0.1.json). The Task Index covers 12 Task directories and 526 files under `tasks/`. The file index records exact paths and Git Blob SHAs; path-only classification remains distinct from full-text semantic review.

This is a manually guided metadata-retrieval challenge, not blind top-k retrieval, automated semantic search, or an L6 implementation. No vector database, Skill deployment, Project Sources deployment, or account-wide automatic capture is claimed. `PROJECT_REGISTRY.md` remains authoritative; `PROJECTS.md` and `registry.json` remain shadow indexes.

---

## Historical status snapshot — 2026-11-28 (account-wide rollout; consult live registry for current state)

GLOBAL-HANDOFF-OPS-001 is ACTIVE / ACCOUNT-WIDE ROLLOUT IN PROGRESS. The current Project's active-chat GitHub path (invoke app → resolve Task → read current main → append Task note → read back exact content/Commit/Blob) is VERIFIED. GitHub app is globally enabled/installed; the GitHub-specific permission is Allow all actions. The Mac AUTO-MIRROR LaunchAgent is deployed and its guarded main-only sync path is verified.
The account-level user instructions already require GPT to embed the unified Task Hub module when generating long-term Project Instructions. This release aligns AGENTS.md, CHATGPT_HANDOFF_POLICY.md, PROJECT_INHERITANCE_INSTRUCTION.md and PROJECT_ONBOARDING_TEMPLATE.md so new GPT-generated long-term Projects receive one integrated module rather than separate copy/paste blocks.
Existing Projects are not marked globally deployed from one chat's success. Current Project is VERIFIED; 匠心Talk's prior user-reported addition remains SOURCE_REPORTED pending settings/new-chat acceptance; COMMERCIAL-FILM-CONTENT-001, AIVP, AI-AUTO-EDIT and RSM Project instruction deployment remain UNVERIFIED. The account-wide rollout is not complete until existing Project instructions and representative fresh-chat read/write acceptance are verified.
Connected apps can be used in Project chats by selecting the app from the tools menu or referring to it by name. Project instructions apply within their own Project and override global custom instructions. Project Sources are static context, not the live archive path.
Full-account hidden background capture of every native ChatGPT message/reply/tool event remains NOT IMPLEMENTED. The supported operating target is assistant-initiated per-turn archival in each Project chat that has the unified module and exposes the GitHub app. n8n remains paused.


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
| `AGENTS.md` | Account-wide Task Hub agent rules (feature branch under review) |
| `CHATGPT_HANDOFF_POLICY.md` | Proactive sync and cross-chat handoff policy |
| `PROJECTS.md` / `registry.json` | Shadow Task navigation and machine-readable registry |
| `SYNC_ARCHITECTURE.md` | Verified sync capabilities, deployment state and limitations |
| `PROJECT_INHERITANCE_INSTRUCTION.md` | Short instruction to inherit Task Hub rules in each Project |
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
- Registered Task [COMMERCIAL-FILM-CONTENT-001](tasks/COMMERCIAL-FILM-CONTENT-001/README.md) — 商业产品短剧创作方法研究与实战中的商业短片内容策略与故事创作；独立于导演制作Task。

## ChatGPT integration note

The GitHub connector reads authorized repositories on demand; it does not sync a repository into Project Sources. The standard GitHub app is read-only. The currently authorized ChatGPT GitHub connector has separately passed create/update/commit/read-back testing on an isolated branch; this does not imply that every ChatGPT Project or Codex MCP has write access. For stable project context, upload the required source files to that Project's Sources and verify the list. See [connection and acceptance](CHATGPT_GITHUB_CONNECTION_AND_ACCEPTANCE.md).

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



## GLOBAL-HANDOFF-OPS-001 historical pointer — R28 / Stage29 (2026-11-23)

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

## GLOBAL-HANDOFF-OPS-001 historical pointer — R29 / Stage30 (2026-11-23)

- Current ChatGPT Project: `全局任务交接中枢｜GLOBAL-HANDOFF-OPS`.
- Historical Project ownership in R28/Stage29 remains `全领域专家`; the original records are preserved.
- Latest snapshot: `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-23_R29.md`.
- Latest stage: `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-23_30_NEW_PROJECT_MIGRATION_AND_SOURCES_AUDIT.md`.
- Latest complete new-chat package: `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-23_R29.md`.
- Stage30 records the Project migration and the actual Project Sources audit: 13 Project-backed files are readable; among 12 files with GitHub main counterparts, 3 Blob SHAs match and 9 do not.
- Project Sources refresh remains blocked pending the Project Sources management UI; isolated fresh-chat acceptance remains UNVERIFIED until run in a separate chat in the new Project.
- Codex GitHub MCP P2/P3 remain VERIFIED as recorded in Stage29; not repeated. Full-chat background monitoring remains NOT IMPLEMENTED.
- Migration status: CONDITIONAL, not final FULL PASS.

## GLOBAL-HANDOFF-OPS-001 historical pointer — R30 / Stage31 (2026-11-24)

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


## GLOBAL-HANDOFF-OPS-001 historical pointer — R31 / Stage32 (2026-11-24)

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


## GLOBAL-HANDOFF-OPS-001 historical pointer — R34 / Stage35 (2026-11-25)

- Snapshot: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R34.md`
- Stage: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_35_LAUNCHD_DIRTY_GUARD_VERIFICATION.md`
- New-chat package: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R34.md`
- Mac launchd 900-second schedule and dirty-worktree guard are VERIFIED. Non-fast-forward divergence refusal is now VERIFIED in a disposable repository simulation (exit 19; local HEAD preserved). A new production main commit's scheduled pickup remains UNVERIFIED pending reviewed merge.
- The feature branch remains unmerged. `PROJECT_REGISTRY.md` is canonical during registry transition; `registry.json` remains shadow-only. Full ChatGPT UI background capture is NOT IMPLEMENTED.


## GLOBAL-HANDOFF-OPS-001 historical pointer — R35 / Stage36 (2026-11-25)

- Snapshot: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R35.md`
- Stage: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_36_BRANCH_REVIEW_AND_PR.md`
- New-chat package: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R35.md`
- Stage36 records governance hardening, JSON/schema and Task pointer checks, secret-pattern scan, Mac dirty-worktree protection (exit 16), and disposable divergence protection (exit 19).
- Feature branch remains unmerged. Main-only Mac mirror is clean and equals origin/main. PR status must be checked live; production scheduled pickup of a new main commit is pending merge approval.
- `PROJECT_REGISTRY.md` remains authoritative; `registry.json` remains shadow-only. Full-account ChatGPT UI background capture is NOT IMPLEMENTED.


## GLOBAL-HANDOFF-OPS-001 historical main archive — R33 / Stage34 (2026-11-25)

- Snapshot: `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R33.md`
- Stage: `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_34_FINAL_CONSISTENCY_AND_SOURCES_REFRESH.md`
- New-chat package: `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R33.md`
- R33 / Stage34 is the historical main-branch baseline. PR #1 was subsequently merged on 2026-11-25; see the R36 / Stage39 post-merge handoff.

## GLOBAL-HANDOFF-OPS-001 post-merge main baseline — R36 / Stage39 (2026-11-25)

- Snapshot: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R36.md`
- Stage: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_39_PR_MERGE_TASK_ISOLATION_AND_MAC_MIRROR_ACCEPTANCE.md`
- New-chat package: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R36.md`
- PR #1 merged to main at `31aabd9f684ed21fecdf5fedf29017141d8dd2f5`; the four AI-AUTO-EDIT-V2-001 records remain on their independent preservation branch.
- Stage39 verified the manual LaunchAgent kickstart pickup and local/origin main equality; the post-merge natural 900-second cycle remains UNVERIFIED.
- R36 is a pre-merge handoff snapshot whose Stage37 content is superseded by Stage39. Do not rewrite R36; read Stage39 for subsequent events.

## GLOBAL-HANDOFF-OPS-001 historical pointer — R37 / Stage40 (2026-11-25)

- Snapshot: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R37.md`
- Stage: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_40_NAVIGATION_RECONCILIATION_AND_FRESH_CHAT_ACCEPTANCE.md`
- New-chat package: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R37.md`
- Stage40 navigation correction PR #2 was merged to main at `1a49c57615eea0e2d64c7584a7fb722b31fdf332`. R37 / Stage40 remain immutable historical records; Stage41 / R38 records the subsequent post-merge reconciliation.
- Stage40's 23-source inventory and stale navigation audit are historical. The current Stage41 refresh target is 25 files for the user's Plus Project Sources limit.

## GLOBAL-HANDOFF-OPS-001 latest Task handoff — R38 / Stage41 (2026-11-25)

- Snapshot: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R38.md`
- Stage: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_41_PR2_POST_MERGE_AND_PLUS_SOURCES_25FILE_PLAN.md`
- New-chat package: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R38.md`
- Combined Project Sources handoff: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_PROJECT_SOURCES_R38_COMBINED_HANDOFF_2026-11-25.md`
- Stage41 baseline main HEAD: `1a49c57615eea0e2d64c7584a7fb722b31fdf332`; Tree: `279c4859443993036c3374b3ce20d8d4befc8d2f`.
- PR #2 is CLOSED / MERGED. Mac AUTO-MIRROR local HEAD equals origin/main at the Stage41 baseline and the worktree is clean; the update was manually fast-forwarded. Natural 900-second pickup remains UNVERIFIED.
- Project Sources inventory contains 23 files. The Plus-compatible 25-file refresh preserves 20 non-navigation sources, replaces three navigation files, and adds the Stage41 record plus the combined R38 handoff. Do not upload the previous 26-file bundle.
- Project Sources UI deployment and full 25-file read-back / Blob-SHA verification remain pending. Full-account ChatGPT UI background capture remains NOT IMPLEMENTED.


## GLOBAL-HANDOFF-OPS-001 latest handoff — R39 / Stage42 (2026-11-25)

- Snapshot: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R39.md`
- Stage: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_42_PLUS_SOURCES_UPLOAD_AND_BLOB_SHA_ACCEPTANCE.md`
- New-chat package: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R39.md`
- Stage42 Project Sources acceptance: 25/25 files readable; 22/22 exact Git Blob SHA matches against main baseline `9bf90a3153db02a8bebea936229b000df9ea1c07`; three preserved legacy files have no current GitHub counterpart.
- Do not ask the user to replace or re-upload Project Sources. The 25-file set is an accepted snapshot.
- R39 / Stage42 navigation update is on branch `feat/global-handoff-ops-001-stage42-sources-acceptance-2026-11-25`; check live PR and main before treating it as merged.
- Mac AUTO-MIRROR equals Stage42 baseline main and is clean after manual fast-forward; natural 900-second pickup remains UNVERIFIED.




## GLOBAL-HANDOFF-OPS-001 latest handoff — R43 / Stage46

- Snapshot: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R43.md`
- Stage: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_46_R42_NATURAL_PICKUP_AND_NAVIGATION_CLOSURE.md`
- New-chat package: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R43.md`
- Stage44 and Stage45 natural pickups VERIFIED; current Mac mirror at 22:33:12 equaled Stage45 merge main 103974d, clean.
- Project Sources accepted snapshot remains 25 files; do not re-upload.
- Independent new-chat acceptance remains UNVERIFIED.
