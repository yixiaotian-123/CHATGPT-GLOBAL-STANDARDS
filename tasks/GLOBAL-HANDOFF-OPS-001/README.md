# GLOBAL-HANDOFF-OPS-001

- Project: 全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- Task ID: GLOBAL-HANDOFF-OPS-001
- Status: ACTIVE
- Working branch: feat/ai-task-hub-bootstrap-2026-11-25 (not merged)
- Latest snapshot: tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R36.md
- Latest stage: tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_38_MAIN_BRANCH_RECONCILIATION_AND_LIVE_ACCEPTANCE.md
- Latest new-chat package: tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R36.md

## Current state (2026-11-25)
- ChatGPT GitHub Connector write/read-back: VERIFIED on an isolated test branch; do not conflate with Codex MCP.
- Mac GitHub CLI authenticated; dedicated main clone at `~/Library/Application Support/TaskHubMirror/CHATGPT-GLOBAL-STANDARDS`.
- launchd `com.jitaji.github-authoritative-mirror`: loaded, RunAtLoad, 900-second interval.
- Dirty-worktree guard: VERIFIED (exit 16; refuses to modify dirty mirror).
- Non-fast-forward divergence guard: VERIFIED in disposable bare-repository simulation (exit 19; local HEAD and local-only commit preserved; remote-only commit not applied).
- Scheduled pickup of a new commit on production main: UNVERIFIED; awaiting reviewed PR merge.
- Full-account ChatGPT UI background capture: NOT IMPLEMENTED.
- `PROJECT_REGISTRY.md` remains authoritative; `registry.json` remains shadow-only.
- Draft PR #1 is open for review: https://github.com/yixiaotian-123/CHATGPT-GLOBAL-STANDARDS/pull/1. It is not merged; explicit approval is required.
- Feature branch has not been merged to main.

## Protection
Do not initialize/reset the curated HQ archive. Preserve all other Tasks, historical snapshots, n8n assets, production data and Codex global security policy.

- Latest review: Stage36; branch remains unmerged. Check the live PR state and obtain approval before merge.

- Latest review: Stage39. PR #1 merged to main at 31aabd9f684ed21fecdf5fedf29017141d8dd2f5; AI-AUTO-EDIT-V2-001 R02/R03 and Stage02/03 preserved on its own branch. Mac LaunchAgent kickstart picked up main and matched origin/main; natural 900-second scheduled pickup and Project Sources/fresh-chat acceptance remain pending.

- Main baseline R33 / Stage34 is preserved as historical; Task Hub current working branch remains R36 / Stage37 pending Stage38 review and PR #1 approval.

- Stage38: PR #1 current head cca6247cd63d863c10487aa3e7b643d9e1962465; OPEN/DRAFT/CLEAN/MERGEABLE; 0 CI checks and 0 reviews. LaunchAgent now uses a separate clean AUTO-MIRROR clone; manual kickstart exit 0. Periodic production-main pickup remains unverified until merge approval.


## Current acceptance — Stage39

- PR #1 merged to main: 31aabd9f684ed21fecdf5fedf29017141d8dd2f5.
- Cross-Task AI-AUTO-EDIT-V2-001 records preserved separately; see Stage39.
- Mac LaunchAgent kickstart and GitHub main SHA match verified; scheduled natural-cycle pickup remains pending.
- Project Sources and independent fresh-chat acceptance remain pending; full-account ChatGPT UI background capture is NOT IMPLEMENTED.
- Latest stage record: tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_39_PR_MERGE_TASK_ISOLATION_AND_MAC_MIRROR_ACCEPTANCE.md
