# GLOBAL-HANDOFF-OPS-001 — New Chat Package R33

Task ID: GLOBAL-HANDOFF-OPS-001
Project: 全局任务交接中枢｜GLOBAL-HANDOFF-OPS
Repo: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
Main: authoritative production branch
Working branch: feat/ai-task-hub-bootstrap-2026-11-25 (not merged)

## Read first
Read main GLOBAL_STANDARDS.md, PROJECT_REGISTRY.md, README.md, CHANGELOG.md. Then read branch AGENTS.md, CHATGPT_HANDOFF_POLICY.md, PROJECTS.md, registry.json, SYNC_ARCHITECTURE.md, Stage33, Stage34 and R33 snapshot.

## Verified
- ChatGPT GitHub write/read-back test passed.
- Mac GitHub CLI authenticated as yixiaotian-123.
- Separate main clone at ~/Library/Application Support/TaskHubMirror/CHATGPT-GLOBAL-STANDARDS.
- launchd job installed, every 900 seconds, RunAtLoad; immediate run succeeded and mirror HEAD equals origin/main.
- Script is fail-closed; clean tree + expected origin + main + ff-only required.
- Original HQ archive untouched.
- Credential environment sanitized from LaunchAgent context.

## Not implemented / pending
- Actual scheduled pickup of a later new main commit not yet observed.
- Full account-wide ChatGPT UI conversation background capture NOT IMPLEMENTED.
- Feature branch not merged to main; its R32/Stage33 and Task Hub files are not yet in main.
- registry.json is still shadow; PROJECT_REGISTRY remains authority.

## Next
Observe scheduled pull after a new main commit is approved. Run fail-closed tests in disposable clone. Review branch merge. Then independently validate Project Sources deployment and cross-chat inheritance.

## Protect
No other Task modifications, no historical overwrite, no n8n or production changes, no Codex global policy changes.
