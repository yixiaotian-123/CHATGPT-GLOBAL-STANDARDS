# GLOBAL-HANDOFF-OPS-001 — New Chat Package R35

Task ID: GLOBAL-HANDOFF-OPS-001
Project: 全局任务交接中枢｜GLOBAL-HANDOFF-OPS
Repository: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
Authority: main is production; feature branch is under review and not merged.
Working branch: feat/ai-task-hub-bootstrap-2026-11-25
Latest snapshot: tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R35.md
Latest stage: tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_36_BRANCH_REVIEW_AND_PR.md
Latest package: tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R35.md

PR #1: https://github.com/yixiaotian-123/CHATGPT-GLOBAL-STANDARDS/pull/1 (open draft; not merged).

## First actions
1. Read main GLOBAL_STANDARDS.md, PROJECT_REGISTRY.md, README.md and CHANGELOG.md.
2. Read feature branch AGENTS.md, CHATGPT_HANDOFF_POLICY.md, PROJECTS.md, registry.json, SYNC_ARCHITECTURE.md and PROJECT_INHERITANCE_INSTRUCTION.md.
3. Read this R35 package, R35 snapshot and Stage36.
4. Inspect the live PR state, head SHA, diff and checks. Do not infer approval from PR existence.

## Verified current baseline
- Feature branch was 43 commits ahead / 0 behind main at Stage36 review.
- Mac dedicated mirror remains clean on main and equals origin/main at 6a25c2393b7ee864549689cb77b653c6a91061b8.
- launchd mirror sync runs every 900 seconds with RunAtLoad; dirty guard exit 16 and disposable divergence guard exit 19 are VERIFIED.
- ChatGPT GitHub Connector isolated write/read-back test VERIFIED; do not conflate with Codex MCP.
- Governance repair files were read back; schema/registry parse and pointer checks passed.
- PROJECT_REGISTRY.md is authoritative; registry.json remains shadow-only.

## Pending
- PR live review, CI/checks and mergeability.
- Explicit approval before merge.
- Post-merge launchd pickup of a new main commit.
- Project Sources refresh/read-back and independent fresh-chat acceptance.
- Full-account background capture is NOT IMPLEMENTED.

## Protection
No other Task modifications, historical overwrite, n8n asset changes, production data changes, Codex global approval changes, curated HQ archive reset/clean, branch deletion or unapproved merge.
