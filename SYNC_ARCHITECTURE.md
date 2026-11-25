# SYNC_ARCHITECTURE.md

Task ID: GLOBAL-HANDOFF-OPS-001
Date: 2026-11-25
Status: active-chat proactive archive VERIFIED; full-account ChatGPT UI background capture NOT IMPLEMENTED.

## Decision
1. During an active ChatGPT conversation, the assistant proactively identifies material milestones and writes concise task-state updates to GitHub without waiting for the user to say "sync GitHub".
2. GitHub remains the versioned source of truth. Every write must be fetched back and checked for exact content, Task ID, Commit SHA and Blob SHA.
3. Mac mirroring can be automated separately using a dedicated clone and launchd fast-forward pulls after GitHub CLI authentication.
4. Capturing every ordinary ChatGPT Project conversation in the background is not supported by a documented ChatGPT UI conversation-message event/API in the currently verified tool surface.

## Verified findings
- Current ChatGPT GitHub connection has Push/Admin permissions; isolated create/update/commit/read-back test passed.
- MacBook-Pro.local is online. gh CLI is installed but not authenticated.
- Existing HQ archive root is not a Git repository; it is a curated archive and must not be initialized/reset.
- Local Registry is 1.3.8 while GitHub main is 1.3.9; local index points to stale main HEAD.
- Automation event-source discovery returned 404 in this runtime.
- One unrelated automation, AI影视模型重大更新监测, was found and left unchanged.
- ChatGPT data export is user-requested batch export, not a real-time feed.
- Agents API Session webhooks apply to API-managed Agent sessions, not ordinary ChatGPT UI conversations.

## Next implementable step
After user-approved GitHub CLI device login, create a new dedicated clone at a separate path. Install launchd to run git pull --ff-only, log results, and fail closed on divergence. This syncs GitHub to Mac, not ChatGPT conversations to GitHub.

## Future full capture
Only pursue a documented ChatGPT conversation event source if OpenAI exposes one, or move future work into API-managed Agents API sessions with session webhooks. This does not retroactively ingest existing ChatGPT Project chats.

## Safety
No undocumented endpoints, browser scraping, or local app database scraping. No credentials in GitHub. n8n remains paused; existing workflows preserved.
