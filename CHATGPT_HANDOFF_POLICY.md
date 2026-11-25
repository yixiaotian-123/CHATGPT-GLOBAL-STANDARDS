# CHATGPT_HANDOFF_POLICY.md — Global Sync and Handoff Policy

## 1. Scope
Applies to all ChatGPT Projects, independent conversations, and long-running Tasks registered in this repository. Simple one-off questions and casual conversation are not archived by default.

## 2. Start-of-task protocol
1. Identify the current ChatGPT Project and stable Task ID.
2. Read `AGENTS.md`, this policy, `PROJECTS.md`, and `registry.json`. While registry migration is in transition, also read `PROJECT_REGISTRY.md`, which remains the authoritative human-readable index. While registry migration is in transition, also read `PROJECT_REGISTRY.md`, which remains the authoritative human-readable index.
3. Locate the Task entry and read its README plus latest snapshot, stage record, and new-chat package.
4. Check the live GitHub branch and file state before relying on historical summaries.
5. If no matching Task exists, check for duplicates and assign a stable ID only after confirming the work is genuinely independent.

## 3. Incremental archive triggers
Prepare and archive a concise update when any of these occurs:
- a material milestone is completed;
- a key decision or constraint is confirmed;
- a real tool, code, file, or deployment test is completed;
- approximately 15–20 conversation turns have accumulated, when practical;
- the conversation becomes long or dense enough that continuity is at risk.

These are best-effort conversational triggers, not a guaranteed turn counter or background process. Do not interrupt urgent work merely to produce a low-value archive.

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
Each registered Task uses:
- `tasks/<TASK-ID>/README.md`: identity, goal, status, and authoritative pointers.
- `tasks/<TASK-ID>/notes/`: durable decisions and incremental notes.
- `tasks/<TASK-ID>/snapshots/`: immutable handoff snapshots, stage records, and new-chat packages.

Existing authoritative files outside this structure must be preserved. Migration may use links or navigation pointers first; do not bulk-move or duplicate historical records without a separate migration plan.

## 7. Security and approval
Never archive secrets or sensitive personal data. Do not upload confidential commercial material unless the user has authorized that specific material and destination. Ask for explicit approval before destructive changes, permission changes, production-data changes, payments, publishing, or irreversible external actions.

## 8. Channel separation
- ChatGPT GitHub Connector: its own authorization and runtime evidence.
- Codex Desktop GitHub MCP: separate runtime and approval boundary.
- Mac Remote: separate local filesystem and terminal boundary.
- ChatGPT Project Sources: separate upload/deployment and read-back boundary.

Do not infer one channel's success from another.

## 9. Proactive archive triggers
During active chats, proactively archive material milestones, confirmed decisions, real verifications and handoff points without waiting for a user sync command. This is not a guaranteed turn counter or background listener. Archive concise task state, not full transcripts by default.

## 10. Automation boundary
This policy enables proactive archive actions during an active ChatGPT conversation when tools are available. It does not create an always-on listener for every ChatGPT chat. Background monitoring, scheduled jobs, and automatic archival require a separately configured and tested automation service with appropriate event access and permissions.
