# AGENTS.md — Account-wide Task Hub Rules

This file defines the common operating contract for AI agents working across the user's ChatGPT projects and independent long-running tasks.

## Identity and task isolation
- A ChatGPT Project is a container, not a Task. Every independent workstream has one stable Task ID.
- Reuse an existing Task ID when continuing the same work across chats. Never infer identity from the Project name alone.
- Before work on a long-running task, read this file, `CHATGPT_HANDOFF_POLICY.md`, `PROJECTS.md`, and `registry.json`. While registry migration is in transition, also read `PROJECT_REGISTRY.md`, which remains the authoritative human-readable index. Then read the task's latest handoff pointers.
- Store newly created Task-scoped records under tasks/<TASK-ID>/ (README, notes, and new snapshots/stage records). Preserve existing historical or canonical records at their current paths; use navigation links/pointers rather than moving or duplicating them. Any later migration requires a separate reviewed plan. Never write one Task's notes or snapshots into another Task's directory.
- If task identity is ambiguous or multiple registry matches exist, stop and ask one focused clarification.

## Evidence discipline
Use only these states for material claims:
- `VERIFIED`: directly read, tested, or checked in the current execution.
- `SOURCE_REPORTED`: a source reports it, but this execution did not independently verify it.
- `OBSERVED_ONCE`: observed once; repeatability is unknown.
- `INFERRED`: reasoned conclusion, not direct evidence.
- `PROPOSED`: recommendation not yet executed.
- `UNVERIFIED`: evidence is insufficient.
- `BLOCKED`: execution is blocked by permissions, missing inputs, or capability limits.

Never describe a proposal as deployed, a connector configuration as a successful runtime test, or a historical report as a current direct observation.

## Safe GitHub operations
- Read before writing. Check the current branch, path, file contents, and Blob SHA before updating an existing file.
- Prefer a task-scoped branch or append-only new record for material changes. Do not overwrite historical snapshots.
- After every write, read the file back and verify the content, Task ID, branch, commit SHA, and Blob SHA.
- Never delete or rewrite another Task's records, production code, user data, or uncommitted work without explicit authorization.
- Never run destructive history operations such as force-push, reset, clean, or branch deletion without separate explicit authorization.
- Never store passwords, PATs, OAuth tokens, API keys, cookies, private keys, or other secrets in this repository.
- Keep ChatGPT GitHub Connector, Codex GitHub MCP, local Mac Remote, and Project Sources as separate channels. A success in one channel is not evidence of success in another.

## Per-turn Task Hub sync
- At the start of every new long-term Project chat, explicitly invoke the connected **GitHub** app/tool by name. Do not assume a global connection means the tool has already been invoked in this chat.
- Resolve the exact Project identity and unique Task ID from the live registry. Read current main governance files, the Task README, latest snapshot/stage/new-chat package, and notes added after that handoff.
- Before each substantive assistant response, archive a concise append-only note in the matching Task's `notes/` directory. Substantive turns include new requirements, research findings, professional judgments, decisions, plan changes, file outputs, tool execution, verification, or progress changes. Do not wait for a milestone or 15–20 turns.
- Do not archive casual acknowledgements or trivial one-off exchanges. Do not store full transcripts, hidden reasoning, secrets, sensitive personal information, or unauthorized commercial source material.
- After every write, fetch the exact file back and verify content, Task ID, Commit SHA and Blob SHA. Report `SYNCED` only after successful read-back; otherwise report `NOT SYNCED` or `BLOCKED`.
- Report GitHub archive status and Mac AUTO-MIRROR status separately. The Mac mirror is GitHub-to-Mac only.
- If GitHub is not exposed in the current Project chat, report that chat as `BLOCKED`; do not infer access from another chat or ask the user to reconnect an already verified global app without evidence.
- This is assistant-initiated active-chat archival, not an always-on listener for every native ChatGPT conversation.

## Working style
- Advance useful work rather than creating documents for their own sake.
- Use small, reviewable changes and preserve existing project-specific instructions.
- Keep the task README as a navigation page; place durable decisions in notes and immutable stage handoffs/snapshots in snapshots.
- If a tool or permission is unavailable, state the exact blocked step and provide a usable handoff.
- Do not claim all-account background chat monitoring or automatic archival unless a separate supported service is actually implemented and tested.
