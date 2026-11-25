## AI-Task-Hub current status — 2026-11-25

Task Hub bootstrap PR #1 was merged to main on 2026-11-25 (ordinary merge commit `31aabd9f684ed21fecdf5fedf29017141d8dd2f5`). The post-merge main baseline at the Stage40 audit was `d3a28bf6641e9ab0cbff5a414413e8785a4df74e`.
`PROJECT_REGISTRY.md` remains the canonical human-readable registry; `registry.json` and `PROJECTS.md` are shadow navigation aids. The latest Task Hub correction set is prepared on `fix/global-handoff-ops-001-stage40-navigation-2026-11-25`; inspect the live PR state before treating it as merged.
The dedicated Mac LaunchAgent AUTO-MIRROR was directly checked at the Stage40 baseline: local HEAD equals origin/main (`d3a28bf6641e9ab0cbff5a414413e8785a4df74e`) and the worktree is clean. Stage39's manual kickstart pickup is VERIFIED; a natural 900-second pickup of the post-merge commit remains UNVERIFIED.
The current Project Sources list contains 23 files. Its Registry is version 1.4.0 while main is 1.4.5; the Sources README and CHANGELOG also differ from main, and the latest R36 / Stage39 / R36 package are absent. Sources replacement/addition and full Blob-SHA re-audit remain pending. Full-account ChatGPT UI background capture is NOT IMPLEMENTED.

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
| `AGENTS.md` | Account-wide Task Hub agent rules |
| `CHATGPT_HANDOFF_POLICY.md` | Proactive sync and cross-chat handoff policy |
| `PROJECTS.md` / `registry.json` | Shadow Task navigation and machine-readable registry |
| `SYNC_ARCHITECTURE.md` | Verified sync capabilities, deployment state and limitations |
| `PROJECT_INHERITANCE_INSTRUCTION.md` | Short instruction to inherit Task Hub rules in each Project |

## Connected project repositories

- [AIVP](https://github.com/yixiaotian-123/AIFILM-SKILL-001) — project-specific AI film production knowledge.
- [匠心Talk](https://github.com/yixiaotian-123/jiangxintalk-grok-knowledge) — independent knowledge base; do not mix with AIVP.
- Current project `吉他吉AI提示词智能体`: repository not yet confirmed; do not assume a repository name.

## ChatGPT integration note

The GitHub connector reads authorized repositories on demand; it does not sync a repository into Project Sources. The standard GitHub app is read-only. The currently authorized ChatGPT GitHub connector has separately passed create/update/commit/read-back testing on an isolated branch; this does not imply that every ChatGPT Project or Codex MCP has write access. For stable project context, upload the required source files to that Project's Sources and verify the list. See [connection and acceptance](CHATGPT_GITHUB_CONNECTION_AND_ACCEPTANCE.md).

## Important capability boundary

A GitHub repository is persistent, versioned external knowledge. It does not automatically become the memory or instruction set of every ChatGPT conversation or custom GPT. Each GPT/chat must have a supported GitHub connection, project source, or other explicit retrieval mechanism, and actual access must be tested. Repository updates do not train model weights.

## GLOBAL-HANDOFF-OPS-001 historical pointer — R34 / Stage35 (2026-11-25)

- Snapshot: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R34.md`
- Stage: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_35_LAUNCHD_DIRTY_GUARD_VERIFICATION.md`
- New-chat package: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R34.md`
- Mac launchd 900-second schedule and dirty-worktree guard are VERIFIED. Non-fast-forward divergence refusal is VERIFIED in a disposable repository simulation (exit 19; local HEAD preserved). A new production main commit's scheduled pickup remained UNVERIFIED pending reviewed merge.
- This is a historical pre-merge record. PR #1 was subsequently merged; see R36 / Stage39.

## GLOBAL-HANDOFF-OPS-001 historical pointer — R35 / Stage36 (2026-11-25)

- Snapshot: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R35.md`
- Stage: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_36_BRANCH_REVIEW_AND_PR.md`
- New-chat package: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R35.md`
- Stage36 records governance hardening, JSON/schema and Task pointer checks, secret-pattern scan, Mac dirty-worktree protection (exit 16), and disposable divergence protection (exit 19).
- Feature branch review was pre-merge. PR #1 was subsequently merged; see R36 / Stage39.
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

## GLOBAL-HANDOFF-OPS-001 latest Task handoff candidate — R37 / Stage40 (2026-11-25)

- Snapshot: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R37.md`
- Stage: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_40_NAVIGATION_RECONCILIATION_AND_FRESH_CHAT_ACCEPTANCE.md`
- New-chat package: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R37.md`
- These R37 / Stage40 pointers are introduced by branch `fix/global-handoff-ops-001-stage40-navigation-2026-11-25`; inspect the live PR state to confirm whether the change set has reached main.
- Stage40 records this independent chat's direct GitHub dynamic takeover, the Stage39 post-merge Mac AUTO-MIRROR check, the stale 23-file Project Sources audit, and the remaining Sources/UI and natural-cycle gates.
- `PROJECT_REGISTRY.md` remains canonical; `registry.json` remains shadow-only. Full-account ChatGPT UI background capture remains NOT IMPLEMENTED.
