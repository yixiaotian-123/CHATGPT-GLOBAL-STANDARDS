# Stage34 — Mac GitHub 权威镜像与 launchd 自动拉取部署

- Task ID: GLOBAL-HANDOFF-OPS-001
- Date: 2026-11-25
- Branch: feat/ai-task-hub-bootstrap-2026-11-25 (not merged to main)
- Status: MAC_LAUNCHD_PULL_DEPLOYED; INITIAL_RUN_VERIFIED; PERIODIC_UPDATE_TRIGGER_NOT_YET_OBSERVED

## VERIFIED
- User-approved GitHub CLI device login completed as yixiaotian-123; HTTPS configured; repo scope available.
- `git ls-remote` reached GitHub main and returned `6a25c2393b7ee864549689cb77b653c6a91061b8`.
- A new independent clone was created; the curated HQ archive directory was not initialized, reset, or modified.
- Mirror location: `~/Library/Application Support/TaskHubMirror/CHATGPT-GLOBAL-STANDARDS`.
- Mirror branch: main; HEAD at deployment: `6a25c2393b7ee864549689cb77b653c6a91061b8`; clean status `main...origin/main`.
- LaunchAgent label: `com.jitaji.github-authoritative-mirror`.
- LaunchAgent plist: `~/Library/LaunchAgents/com.jitaji.github-authoritative-mirror.plist`.
- Script: `~/bin/github-authoritative-mirror-sync.sh`.
- Schedule: StartInterval 900 seconds (15 minutes); RunAtLoad true.
- Immediate launchd-triggered run completed successfully; log records fetch and fast-forward check, with before/after HEAD equal because main was already current.
- Fail-closed behavior: only main branch and expected origin accepted; dirty worktree stops; merge uses `--ff-only`; fetch/merge errors are logged and local files are not reset or cleaned.
- A first deployment attempt from the Desktop/HQ path hit macOS Operation not permitted under launchd. Mirror was moved to Library/Application Support and launchd succeeded.
- LaunchAgent environment is sanitized using `/usr/bin/env -i`; the inherited GITHUB_PAT_TOKEN environment variable was removed from the GUI launchd environment and is not present in the service environment check.
- Script SHA256: `27442a00d7a6ffa1a1b44bca8fb1b7faf4a9378743a3a75c3a8bde0b57564525`.
- Plist SHA256: `9cdfbae48c40070ea1ebec42ecaedfdd016202d21fc52089c1246364ddb46436`.

## NOT YET VERIFIED
- A later remote commit has not yet been observed arriving automatically through the 15-minute interval. Initial RunAtLoad and manual kickstart path passed.
- This mirror syncs GitHub main to Mac only. It does not capture ChatGPT messages or automatically sync the unmerged feature branch.
- Full-account ChatGPT UI background capture remains NOT IMPLEMENTED.

## Next
1. Verify a new main-branch commit is pulled by launchd after merge approval.
2. Test dirty-worktree and non-fast-forward protection using a disposable test clone, not production files.
3. Review feature branch and only then decide whether to merge to main.
4. Separately verify Project Sources deployment and independent-chat inheritance.

## Protection
The original curated HQ archive remains untouched. No other Task, n8n assets, production data, or Codex global approval policy was changed. No secrets were written to GitHub or script/plist files.
