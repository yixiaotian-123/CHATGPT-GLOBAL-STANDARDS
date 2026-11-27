# CHATGPT_HANDOFF_POLICY.md — Global Sync and Handoff Policy

## 1. Scope
Applies to all ChatGPT Projects, independent conversations, and long-running Tasks registered in this repository. Simple one-off questions and casual conversation are not archived by default.

## 2. Start-of-task protocol
1. Identify the current ChatGPT Project and stable Task ID.
2. Read `AGENTS.md`, this policy, `PROJECTS.md`, and `registry.json`. While registry migration is in transition, also read `PROJECT_REGISTRY.md`, which remains the authoritative human-readable index.
3. Locate the Task entry and read its README plus latest snapshot, stage record, and new-chat package.
4. Check the live GitHub branch and file state before relying on historical summaries.
5. If no matching Task exists, check for duplicates and assign a stable ID only after confirming the work is genuinely independent.

## 3. Per-turn incremental archive
For every substantive user turn, prepare one concise Task-scoped note before the assistant's final response. A substantive turn includes a new requirement, research finding, professional judgment, recommendation, confirmed decision, constraint, plan change, deliverable, tool execution, test, deployment, verification, or progress change.

Do not wait for a milestone or a 15–20-turn threshold. Do not create low-value records for casual greetings, acknowledgements or trivial one-off exchanges. Archive task state and evidence, not the full transcript or hidden reasoning.

At the start of every new long-term Project chat, explicitly invoke the connected **GitHub** app/tool by name, resolve the exact Task ID, read current main governance and latest Task handoff state, then search subsequent Task notes. Project chats can use connected apps by selecting the app from the tools menu or referring to it by name; actual tool availability must still be checked in that chat.

## 4. Required record fields
Every full handoff must contain:
- Task ID, ChatGPT Project, task name, and originating chat title when known;
- background, final goal, and current workstream;
- completed work and evidence state;
- actual current progress and last verification time;
- outstanding work and blockers;
- key decisions, constraints, and safety boundaries;
- relevant paths, branch, commit, version, and Blob SHAs;
- uncommitted outputs and explicit preservation requirements;
- next actions in priority order;
- instructions for a fresh chat to take over dynamically.

Never invent unknown values. Mark them `UNVERIFIED` or `NOT PROVIDED`.

## 5. Write protocol
1. Read the current file and its Blob SHA.
2. Use a Task-specific branch for reviewable changes when appropriate.
3. Add a new timestamped stage record/snapshot rather than overwriting history.
4. Update navigation indexes only from their latest read version; preserve all other Task entries.
5. Commit only the intended paths.
6. Fetch the committed files from the target branch and compare exact content and Blob SHA.
7. Report repository, branch, paths, commit SHA, Blob SHA, timestamp, Task ID, and verification result.

A failed or unverified write must be reported as NOT SYNCED. Never fabricate a link, commit, or successful result.

## 6. Task layout
Newly created Task-scoped records should use:
- tasks/<TASK-ID>/README.md: identity, goal, status, and authoritative pointers.
- tasks/<TASK-ID>/notes/: durable decisions and incremental notes.
- tasks/<TASK-ID>/snapshots/: immutable handoff snapshots, stage records, and new-chat packages.

Preserve existing historical or canonical files outside this structure at their current paths. Use navigation links or pointers first; do not move, rename, or duplicate legacy records without a separate reviewed migration plan.

## 7. Security and approval
Never archive secrets or sensitive personal data. Do not upload confidential commercial material unless the user has authorized that specific material and destination. Ask for explicit approval before destructive changes, permission changes, production-data changes, payments, publishing, or irreversible external actions.

## 8. Channel separation
- ChatGPT GitHub Connector: its own authorization and runtime evidence.
- Codex Desktop GitHub MCP: separate runtime and approval boundary.
- Mac Remote: separate local filesystem and terminal boundary.
- ChatGPT Project Sources: separate upload/deployment and read-back boundary.

Do not infer one channel's success from another.

## 9. Per-turn active-chat operation
The assistant proactively writes one concise incremental note for every substantive turn in an active long-term Project chat, then fetches it back and verifies exact content, Task ID, Commit SHA and Blob SHA. Report `SYNCED` only after read-back. Report `NOT SYNCED` or `BLOCKED` when the write or verification cannot be completed. Do not require a manual sync phrase.

## 10. Automation boundary
This policy enables proactive archive actions during an active ChatGPT conversation when tools are available. It does not create an always-on listener for every ChatGPT chat. Background monitoring, scheduled jobs, and automatic archival require a separately configured and tested automation service with appropriate event access and permissions.
