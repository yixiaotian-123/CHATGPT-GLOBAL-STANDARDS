# SYNC_ARCHITECTURE.md

- Task ID: GLOBAL-HANDOFF-OPS-001
- Audit date: 2026-11-25
- Status: active-chat proactive archive VERIFIED; Mac GitHub-to-local LaunchAgent DEPLOYED; dirty-worktree guard VERIFIED (exit 16); non-fast-forward guard VERIFIED in a disposable bare-repository simulation (exit 19); production-main scheduled pickup of a new commit UNVERIFIED; full-account ChatGPT UI background capture NOT IMPLEMENTED.

## 1. Current operating architecture

1. **Active ChatGPT conversation → GitHub:** During an active conversation, the assistant identifies material milestones, decisions and verifications, then writes a concise Task-scoped record using the currently authorized GitHub write tool. Every write is fetched back and checked. This is proactive work during an active chat, not an always-on listener.
2. **GitHub main → Mac:** A macOS LaunchAgent checks the authoritative main branch every 900 seconds and on user-session load. It fetches and applies fast-forward-only updates to a dedicated clone.
3. **Other ChatGPT chats → archive:** Background capture of ordinary ChatGPT Project conversations is not implemented. Do not claim that one chat can observe or archive all other chats.

## 2. ChatGPT GitHub connection — VERIFIED (separate channel)

- The current ChatGPT GitHub connection has Push/Admin permissions.
- Isolated test-branch create/update/commit/read-back passed:
  - Create Commit: 7b1b895f380f6c0de7ed8072696f003c4eda1033
  - Initial Blob: dc520d701822010fa111e2f60a27e0212e1c16ad
  - Update Commit: 4fde32669b26087f8fcf2f7e55c5df026f156307
  - Final Blob: 74a876473b80b86c69507153475736cb2251bf1e
- This proves only the current ChatGPT GitHub connection. It is not evidence for Codex GitHub MCP, another ChatGPT chat, or Project Sources.

## 3. Mac mirror — DEPLOYED / PARTIALLY VERIFIED

- GitHub CLI authenticated as yixiaotian-123; HTTPS Git protocol configured.
- Dedicated clone: ~/Library/Application Support/TaskHubMirror/CHATGPT-GLOBAL-STANDARDS.
- The original curated HQ archive at ~/Desktop/HQ/00_全局交接中枢 was not initialized, reset or modified.
- LaunchAgent: com.jitaji.github-authoritative-mirror.
- Plist: ~/Library/LaunchAgents/com.jitaji.github-authoritative-mirror.plist.
- Script: ~/bin/github-authoritative-mirror-sync.sh.
- Schedule: StartInterval=900 (15 minutes) and RunAtLoad=true.
- The LaunchAgent is loaded. A successful RunAtLoad/manual kickstart run and a later approximately 15-minute scheduled run were observed in the log.
- Last directly checked pre-merge state: local main HEAD and origin/main both equalled 6a25c2393b7ee864549689cb77b653c6a91061b8; worktree clean.
- Dirty-worktree guard was tested with a temporary untracked file: script exited 16, logged refusal, made no changes, and the probe was removed.
- Non-fast-forward divergence guard was tested in a disposable bare-repository simulation: script exited 19; local HEAD and local-only commit were preserved; remote-only commit was not applied. This verifies the guard logic in the simulation, not an end-to-end scheduled LaunchAgent run against a divergent disposable clone.
- Script requires expected origin and main branch, a clean worktree, and uses git fetch plus git merge --ff-only. It never resets, cleans or force-pushes.
- LaunchAgent uses a sanitized environment; the inherited GITHUB_PAT_TOKEN environment variable was removed from the service context.
- Script SHA256: 27442a00d7a6ffa1a1b44bca8fb1b7faf4a9378743a3a75c3a8bde0b57564525.
- Plist SHA256: 9cdfbae48c40070ea1ebec42ecaedfdd016202d21fc52089c1246364ddb46436.

### Remaining Mac acceptance gates

- UNVERIFIED: a new remote commit on production main has not yet been observed arriving through the 15-minute LaunchAgent interval. The feature branch is intentionally not pulled into the main-only mirror.
- UNVERIFIED: end-to-end LaunchAgent behavior against a divergent disposable clone has not been exercised; the guard logic itself passed the bare-repository simulation above.
- The scheduled mirror is GitHub-to-Mac only; it does not capture ChatGPT conversations or pull an unmerged feature branch.

## 4. Automation and background-capture boundary

- The current runtime's Automation event-source discovery previously returned 404 / Action not found; this is a runtime observation, not proof that no future supported event source can exist.
- An unrelated existing automation AI影视模型重大更新监测 was found and left unchanged.
- ChatGPT export is user-requested batch export, not a real-time event stream.
- Agents API Session webhooks apply to API-managed Agent sessions, not ordinary ChatGPT UI conversations.
- Do not use undocumented ChatGPT endpoints, browser scraping or local app database scraping.

## 5. Task registry transition and PR review

- PROJECT_REGISTRY.md remains the authoritative human-readable registry during transition.
- registry.json and PROJECTS.md are shadow navigation aids and are not canonical.
- Unresolved identity conflicts, provisional Task IDs, local-only Tasks and unassigned project rows must be reconciled before registry cutover.
- Task Hub bootstrap is on feat/ai-task-hub-bootstrap-2026-11-25; draft PR #1 targets main and is not merged. Always read its live state and head SHA before acting.
- Stage37 records the latest review baseline; the PR head will move when subsequent branch commits are added.

## 6. Future full-capture architecture

If the user wants true event-driven capture, use a documented ChatGPT conversation event source if OpenAI exposes one, or move future work into API-managed Agents API sessions and consume their session webhooks. This would be a separate work surface and would not retroactively ingest existing ChatGPT Project chats.

## 7. Safety

- No secrets in GitHub, notes, scripts or plist.
- No modifications to other Tasks, production data, n8n personal assets or Codex global approval policy.
- Keep ChatGPT GitHub Connector, Codex GitHub MCP, Mac Remote and Project Sources as independent evidence channels.
