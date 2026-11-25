# GLOBAL-HANDOFF-OPS-001 — New Chat Package R41

- Task ID: GLOBAL-HANDOFF-OPS-001
- Project: 全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- Repository: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Production branch: main
- Stage44 baseline main: `8ae7d42655467c186ac66ebe277846a95c43a317`
- Snapshot: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R41.md`
- Stage record: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_44_FINAL_NAVIGATION_AND_SYNC_AUDIT.md`
- New-chat package: `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R41.md`
- Previous handoff: R40 / Stage43

## Mandatory dynamic takeover

1. Confirm Task ID and current ChatGPT Project identity; do not infer Project migration from historical snapshots.
2. Read current main: `GLOBAL_STANDARDS.md`, `AGENTS.md`, `CHATGPT_HANDOFF_POLICY.md`, `PROJECTS.md`, `PROJECT_REGISTRY.md`, `README.md`, `CHANGELOG.md`, `SYNC_ARCHITECTURE.md`, `registry.json` and Task README.
3. Follow canonical `PROJECT_REGISTRY.md` pointers to R41, Stage44 and this R41 package; read all three from GitHub main, not from this package alone.
4. Read the Stage44 record and compare its claims against current GitHub main and actual Mac state.
5. Project Sources is an accepted 25-file snapshot: 25/25 readable; 22/22 exact Git Blob SHA matches at Stage42 baseline; three historical legacy sources retained. **Do not ask the user to upload, replace, or re-deploy these sources.**
6. Inspect the Mac AUTO-MIRROR directly. Compare live remote `refs/heads/main`, local `HEAD`, local `origin/main`, worktree status, LaunchAgent plist and natural sync log. Do not run manual fetch or launchctl kickstart before checking the natural-run evidence.
7. Inspect the curated Mac HQ archive separately from AUTO-MIRROR. Check backup folder, Task-local index, root index, Task README and R41/Stage44 copied files. Do not treat a clean AUTO-MIRROR as proof that the HQ archive is current.
8. Preserve all other Tasks, historical snapshots, branches, user data and security boundaries.

## Stage44 current findings

- Stage44 main baseline before its navigation update: `8ae7d42655467c186ac66ebe277846a95c43a317`.
- PR #5 had merged R40 / Stage43 to main.
- Project Sources 25/25 readable in the Stage44 session; Stage42 raw-byte audit remains 22/22 exact Blob matches against its recorded baseline, with three historical sources retained.
- LaunchAgent is configured for 900 seconds and RunAtLoad. The sync script is main-only, fixed-origin, clean-worktree guarded and fast-forward-only.
- Natural log errors: 18:17:39, 18:34:31, 19:05:56 and 19:37:28 (exit 18; latest message Empty reply from server).
- 19:19:43 reflog records a fast-forward to `8ae7d42`, but process attribution is unknown. 19:20:58 SUCCESS had before=after=`8ae7d42`; it is not sufficient proof that the scheduled run picked up PR #5.
- PR #5 natural pickup therefore remains UNVERIFIED.
- Do not alter the 900-second schedule or safety guards merely to force a green result.

## Independent new-chat acceptance checklist

This package is intended to be executed in a genuinely separate conversation. The accepting chat must:

1. Dynamically read the current main governance files and canonical Task pointers.
2. Confirm the Task ID and Project, then read R41 / Stage44 / R41 package from main.
3. Verify the 25-file Project Sources inventory and confirm no re-upload is needed.
4. Independently inspect the Mac AUTO-MIRROR and curated HQ archive.
5. Verify a natural 900-second run after the Stage44 merge. A manual fetch, manual fast-forward, or stale success log does not pass this gate.
6. Report exact HEADs, timestamps, log entries, clean/dirty status and all evidence states.
7. Report unresolved limits, including full-account ChatGPT UI background capture NOT IMPLEMENTED.

Do not claim independent acceptance from the chat that created this package. If the accepting chat cannot access the Mac or Project Sources surface, it must mark the relevant checks UNVERIFIED or BLOCKED rather than infer success.

## Protection

Preserve R01–R41, Stage01–Stage44, all historical packages, other Tasks, preservation branches, curated HQ archives, original media, personal n8n assets, production data and Codex global approval policy. No force-push, reset, clean, branch deletion, historical overwrite, credential storage or changes to GLOBAL_STANDARDS.md.