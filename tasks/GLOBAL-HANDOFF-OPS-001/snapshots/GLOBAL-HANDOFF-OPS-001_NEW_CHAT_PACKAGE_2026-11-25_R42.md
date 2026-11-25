# GLOBAL-HANDOFF-OPS-001 — New Chat Package R42

- Task ID: GLOBAL-HANDOFF-OPS-001
- Project: 全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- Repository: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Production branch: main
- Stage45 base main: `5c0fd997bd8edc2f35d10e20e4ea9af1f7f4ce33`
- Previous PR #6 merge commit: `33374c621e440c616749e6d07ffb88d909bc71f2`
- Snapshot: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R42.md`
- Stage record: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_45_NATURAL_SYNC_AND_FINAL_CHAT_GATE.md`
- New-chat package: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R42.md`
- Stage45 branch: `feat/global-handoff-ops-001-stage45-natural-sync-acceptance-2026-11-25`

## Purpose

This package is for a genuinely independent new conversation inside the existing ChatGPT Project **全局任务交接中枢｜GLOBAL-HANDOFF-OPS**. Do not continue in the chat that created R42. The independent chat must verify the latest live state and close the final acceptance gate.

## Mandatory dynamic takeover

1. Confirm the current Project identity and Task ID GLOBAL-HANDOFF-OPS-001. Historical R28 / Stage29 Project ownership was 全领域专家; the current Project is GLOBAL-HANDOFF-OPS. Do not conflate the two.
2. Dynamically read current GitHub main governance files: `GLOBAL_STANDARDS.md`, `AGENTS.md`, `CHATGPT_HANDOFF_POLICY.md`, `PROJECTS.md`, `PROJECT_REGISTRY.md`, `README.md`, `CHANGELOG.md`, `SYNC_ARCHITECTURE.md`, `registry.json` and Task README.
3. Follow canonical `PROJECT_REGISTRY.md` to discover and read R42, Stage45 and this R42 package from current main. Do not trust only this package or stale SHA strings.
4. Verify the Stage45 PR merge status and current main SHA dynamically.
5. Read the current Project Sources inventory. Expected accepted static snapshot: 25 files, all readable; Stage42 raw-byte audit: 22/22 exact Git Blob SHA matches at the recorded Stage42 baseline; three historical sources retained. **Do not ask the user to upload, replace or re-deploy any Project Sources.**
6. Independently inspect Mac AUTO-MIRROR. Read live remote `refs/heads/main`, local `HEAD`, `origin/main`, `git status`, reflog, LaunchAgent plist, sync script and log. Do not manually fetch, pull, fast-forward or launchctl kickstart before collecting natural-run evidence.
7. Stage44 natural sync already passed: 19:53:43 fetch failure / exit 18; 20:08:45 natural SUCCESS / fast-forward from `8ae7d42` to `5c0fd99`; 15m02s interval; LaunchAgent runs=42, last exit code=0; at 20:12:38 local HEAD, origin/main and live remote main all equaled `5c0fd997bd8edc2f35d10e20e4ea9af1f7f4ce33`, worktree clean. Independently verify this historical record against the actual log and reflog; do not simply trust it.
8. Verify the later natural LaunchAgent cycle picked up the Stage45/R42 main merge. A prior Stage44 success does not prove Stage45 pickup.
9. Inspect the curated Mac HQ archive separately from AUTO-MIRROR. Verify backup-first history, root indexes, Task indexes, Task README, R42 snapshot, Stage45 record and this package. Do not assume a clean mirror proves HQ archive state.
10. Preserve all other Tasks, historical snapshots, branches, user data, n8n personal assets and Codex global approval policy.

## Evidence rules

- VERIFIED only for direct reads/tests with exact values and timestamps.
- SOURCE_REPORTED only for historical evidence not independently reproduced.
- OBSERVED_ONCE for a single direct observation.
- INFERRED for reasoned conclusions without direct proof.
- UNVERIFIED for missing evidence.
- BLOCKED when permissions or runtime access prevent verification.
- Codex GitHub MCP P2/P3 Stage29 is historical VERIFIED; do not repeat those tests.
- ChatGPT GitHub Connector and Codex GitHub MCP are separate channels; do not use one to claim the other passed.
- Full-account ChatGPT UI background capture remains NOT IMPLEMENTED.
- Project Sources are static; GitHub main changes do not automatically update Project Sources.

## Final acceptance criteria

A. Task ID and Project identity correct.
B. Current GitHub main and canonical registry pointers dynamically discovered.
C. R42 / Stage45 / package read successfully from main.
D. Project Sources 25/25 readable; no re-upload required.
E. Stage44 natural 900-second pickup independently verified from log/reflog/LaunchAgent state.
F. Stage45/R42 commit naturally picked up by Mac mirror, with local HEAD = origin/main = live remote main and clean worktree.
G. Mac HQ archive and backup-first write/read-back independently verified.
H. Other Tasks and historical files protected.
I. Channel permissions and background-capture limitations stated accurately.

If all criteria pass, create a final Stage46 acceptance record and R43 snapshot/package on a Task-scoped branch, merge through a PR, read back from main, and then verify the subsequent natural Mac pickup. If any criterion is inaccessible or fails, do not declare FULL PASS; record the exact remaining gate.

## Protection

No force-push, reset, clean, branch deletion, historical overwrite, credential storage, modification to GLOBAL_STANDARDS.md, other Tasks, n8n personal assets, production data or Codex global approval policy.