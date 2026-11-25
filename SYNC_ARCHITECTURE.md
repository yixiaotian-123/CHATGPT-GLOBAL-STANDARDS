# SYNC_ARCHITECTURE.md

- Task ID: GLOBAL-HANDOFF-OPS-001
- Audit date: 2026-11-25
- Status: active-chat archive VERIFIED; LaunchAgent StartInterval=900 / RunAtLoad=true; main/fixed-origin/clean-worktree/fast-forward-only guards VERIFIED; Stage44 natural pickup 20:08:45 VERIFIED; Stage45/R42 natural pickup 22:22:15 VERIFIED (5c0fd99 → 103974d); at 22:33:12 Mac HEAD = origin/main = 103974d0363907317fbf04d8744a8d1ccd05288e, clean, runs=44, last exit=0; Project Sources 25/25 readable and Stage42 22/22 Blob SHA audit retained; independent new-chat acceptance UNVERIFIED; full-account ChatGPT UI background capture NOT IMPLEMENTED.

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
- Dedicated clean LaunchAgent mirror: ~/Library/Application Support/TaskHubMirror/CHATGPT-GLOBAL-STANDARDS-AUTO-MIRROR.
- The curated HQ archive remains separate. The previous TaskHubMirror clone, which contains an untracked original media file for another Task, is preserved untouched and is no longer used by LaunchAgent.
- LaunchAgent: com.jitaji.github-authoritative-mirror.
- Plist: ~/Library/LaunchAgents/com.jitaji.github-authoritative-mirror.plist.
- Script: ~/bin/github-authoritative-mirror-sync.sh.
- Schedule: StartInterval=900 (15 minutes) and RunAtLoad=true.
- The LaunchAgent is loaded. A successful RunAtLoad/manual kickstart run and a later approximately 15-minute scheduled run were observed in the log.
- Stage40 direct check (2026-11-25): AUTO-MIRROR main HEAD and origin/main both equal d3a28bf6641e9ab0cbff5a414413e8785a4df74e; worktree clean.
- Dirty-worktree guard was tested with a temporary untracked file: script exited 16, logged refusal, made no changes, and the probe was removed.
- Non-fast-forward divergence guard was tested in a disposable bare-repository simulation: script exited 19; local HEAD and local-only commit were preserved; remote-only commit was not applied. This verifies the guard logic in the simulation, not an end-to-end scheduled LaunchAgent run against a divergent disposable clone.
- Script requires expected origin and main branch, a clean worktree, and uses git fetch plus git merge --ff-only. It never resets, cleans or force-pushes.
- LaunchAgent uses a sanitized environment; the inherited GITHUB_PAT_TOKEN environment variable was removed from the service context.
- Original script SHA256 before mirror-path repair: 27442a00d7a6ffa1a1b44bca8fb1b7faf4a9378743a3a75c3a8bde0b57564525. Updated script SHA256: 6309192decb3ee0e25b117f8615a37f92805f54ac27bc00982383061625c5fa4. Original script backup: ~/bin/github-authoritative-mirror-sync.sh.pre-clean-mirror-20261125.
- Plist SHA256: 9cdfbae48c40070ea1ebec42ecaedfdd016202d21fc52089c1246364ddb46436.

### Remaining Mac acceptance gates

- UNVERIFIED: the PR #2 merge commit 1a49c57615eea0e2d64c7584a7fb722b31fdf332 has not yet been observed arriving through a natural 15-minute LaunchAgent interval. Stage41's direct equality followed a manual fast-forward; that is not evidence of natural-cycle pickup.
- UNVERIFIED: end-to-end LaunchAgent behavior against a divergent disposable clone has not been exercised; the guard logic itself passed the bare-repository simulation above.
- The scheduled mirror is GitHub-to-Mac only; it does not capture ChatGPT conversations or pull an unmerged feature branch into main.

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
- Task Hub bootstrap PR #1 was merged to main with ordinary merge commit 31aabd9f684ed21fecdf5fedf29017141d8dd2f5. The pre-merge report had zero CI checks/workflow runs; do not describe CI as passing.
- Stage40 navigation reconciliation PR #2 merged to main at `1a49c57615eea0e2d64c7584a7fb722b31fdf332`. Stage41 R38 handoff and Plus-compatible 25-file Project Sources plan are proposed on branch `feat/global-handoff-ops-001-stage41-r38-plus-sources-2026-11-25`; inspect the live PR before treating R38 / Stage41 as main. PROJECT_REGISTRY.md remains canonical; registry.json and PROJECTS.md remain shadow navigation aids.

## 6. Future full-capture architecture

If the user wants true event-driven capture, use a documented ChatGPT conversation event source if OpenAI exposes one, or move future work into API-managed Agents API sessions and consume their session webhooks. This would be a separate work surface and would not retroactively ingest existing ChatGPT Project chats.

## 7. Safety

- No secrets in GitHub, notes, scripts or plist.
- No modifications to other Tasks, production data, n8n personal assets or Codex global approval policy.
- Keep ChatGPT GitHub Connector, Codex GitHub MCP, Mac Remote and Project Sources as independent evidence channels.

## 8. Historical runtime note — Stage38 (2026-11-25)

- The LaunchAgent script now targets the separate clean AUTO-MIRROR clone and sets its repository transport to HTTP/1.1; the original clone and its other-Task untracked media remain untouched.
- A manual LaunchAgent kickstart completed with exit code 0 and logged SUCCESS against the clean clone.
- At Stage38, periodic 900-second production-main pickup remained UNVERIFIED because PR #1 had not yet been approved and merged.
- PR #1 Stage38 reconciled head: cca6247cd63d863c10487aa3e7b643d9e1962465; OPEN/DRAFT/CLEAN/MERGEABLE; zero CI checks and zero reviews.

## 9. Stage39 / Stage40 post-merge evidence (2026-11-25)

- Stage39 records PR #1 merged to main at 31aabd9f684ed21fecdf5fedf29017141d8dd2f5; the PR was CLOSED / MERGED on live read-back.
- The LaunchAgent manual kickstart fetched the merged main commit; local AUTO-MIRROR HEAD equaled origin/main, worktree clean, and the run exited 0. This is an on-demand trigger, not proof of a natural 900-second pickup.
- Stage40 directly checked the AUTO-MIRROR at main HEAD d3a28bf6641e9ab0cbff5a414413e8785a4df74e; local HEAD and origin/main matched and the worktree was clean.
- Stage40's independent new-chat dynamic takeover read the four main governance entry files, dynamically discovered and read R36 / Stage39 / R36 package, and restored the correct Task identity.
- Project Sources contained 23 files. The Sources Registry was 1.4.0 versus main 1.4.5; Sources README and CHANGELOG also differed. The latest R36 / Stage39 / R36 package were absent. A full 23-file Blob-SHA audit was not performed in Stage40.
- Project Sources UI refresh and complete source read-back remain pending. Full-account ChatGPT UI background capture remains NOT IMPLEMENTED.


## 10. Stage41 post-PR #2 and Project Sources plan (2026-11-25)

- PR #2 merged to main at `1a49c57615eea0e2d64c7584a7fb722b31fdf332`; this is the Stage41 preparation baseline.
- Mac AUTO-MIRROR was directly checked after the merge: local HEAD and origin/main both equal `1a49c57615eea0e2d64c7584a7fb722b31fdf332`; worktree clean. This was a manual fast-forward; the natural 900-second pickup remains UNVERIFIED.
- Project Sources inventory was directly listed in the current Project and contains 23 files. The user's Plus plan requires a maximum of 25 files for this refresh.
- The approved composition is 20 retained non-navigation sources + 3 replaced navigation files + 2 added handoff files = 25.
- The new handoff additions are the Stage41 record and a combined R38 source containing the complete R38 snapshot and complete R38 new-chat package. GitHub continues to store R38 snapshot and R38 package as separate immutable files.
- Project Sources UI upload has not been performed; deployment remains BLOCKED until the user applies the five-file delta. Full 25-file read-back / Blob-SHA verification remains UNVERIFIED.
- Full-account ChatGPT UI background capture remains NOT IMPLEMENTED.


## 11. Stage44 / R41 final navigation and sync audit (2026-11-25)

- Stage44 base main: `8ae7d42655467c186ac66ebe277846a95c43a317`; PR #5 had merged R40 / Stage43.
- R41 / Stage44 / R41 new-chat package are append-only Task records; do not overwrite R40 / Stage43 history.
- Current Project Sources remains a 25-file accepted snapshot: 25/25 readable; Stage42 raw-byte audit 22/22 GitHub-backed exact Blob matches; three historical sources retained. No re-upload.
- At 19:42, AUTO-MIRROR local HEAD, origin/main and live remote refs/heads/main all matched 8ae7d42655467c186ac66ebe277846a95c43a317; worktree clean.
- LaunchAgent StartInterval=900 and RunAtLoad=true. The script enforces main, expected origin, clean worktree and fast-forward-only; it does not reset or clean.
- Natural fetch failures: 18:17:39, 18:34:31, 19:05:56 and 19:37:28 (exit 18). Latest error: Empty reply from server.
- Reflog fast-forward at 19:19:43 has no proven process attribution. The 19:20:58 SUCCESS already started at 8ae7d42 and is not evidence that the run picked up PR #5. Natural PR #5 pickup remains UNVERIFIED.
- Do not change the 900-second interval or safety guards merely to force a pass. After Stage44 merge, verify a later unassisted natural run; if it fails, preserve the error and leave the gate UNVERIFIED.
- Independent new-chat acceptance remains UNVERIFIED until a genuinely separate conversation executes the R41 package and returns evidence.
- Full-account ChatGPT UI background capture remains NOT IMPLEMENTED; Project Sources do not auto-sync from GitHub; Codex GitHub MCP and ChatGPT GitHub Connector remain separate evidence channels.


## 12. Stage45 natural-sync verification and R42 handoff (2026-11-25)

- GitHub main at Stage45 start: `5c0fd997bd8edc2f35d10e20e4ea9af1f7f4ce33`; PR #6 merge: `33374c621e440c616749e6d07ffb88d909bc71f2`.
- LaunchAgent plist read directly: StartInterval=900, RunAtLoad=true.
- 19:53:43 natural run failed to fetch (exit 18); next run at 20:08:45 was 15m02s later and logged SUCCESS.
- The 20:08:45 log records fetch of `8ae7d42..5c0fd99`, fast-forward update, and before/after SHA values. Git reflog independently records the same 20:08:45 fast-forward.
- At 20:12:38, live remote main, local HEAD and origin/main all equal `5c0fd997bd8edc2f35d10e20e4ea9af1f7f4ce33`; worktree clean; LaunchAgent loaded and idle, runs=42, last exit code=0.
- No manual fetch, pull, kickstart or fast-forward was used for this verification. Stage44 / PR #6 natural 900-second pickup is VERIFIED.
- A failed fetch still occurred at 19:53:43; the later natural cycle recovered. This proves recovery on the observed cycle, not permanent network reliability.
- Stage45 / R42 files are on a Task-scoped branch; their main merge and subsequent natural pickup remain pending.
- Project Sources remains a static accepted 25-file snapshot (25/25 readable; Stage42 audit 22/22 GitHub-backed Blob SHA matches; three legacy sources retained); no re-upload.
- Independent new-chat takeover remains UNVERIFIED. Full-account ChatGPT UI background capture remains NOT IMPLEMENTED.


## 13. Stage46 / R43 natural-sync and navigation closure (2026-11-25)

- Stage45 merge commit: `103974d0363907317fbf04d8744a8d1ccd05288e`.
- Natural LaunchAgent run at 22:22:15 SUCCESS; before=`5c0fd997bd8edc2f35d10e20e4ea9af1f7f4ce33`, after=`103974d0363907317fbf04d8744a8d1ccd05288e`.
- At 22:33:12 Mac HEAD = origin/main = 103974d, worktree clean; LaunchAgent runs=44, last exit=0.
- Stage44 natural pickup at 20:08:45 also remains VERIFIED.
- No manual fetch, pull, fast-forward or kickstart was used for either natural pickup.
- Project Sources remains accepted 25-file static snapshot; no re-upload.
- Independent new-chat acceptance remains UNVERIFIED; full-account ChatGPT UI background capture NOT IMPLEMENTED.
