# Existing Project rollout acceptance gap｜2026-11-27

- Task ID: GLOBAL-HANDOFF-OPS-001
- Project: 全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- Date: 2026-11-27 (+08:00)
- Type: append-only acceptance clarification; no new R/Stage/PR.
- Audited main before write: 672c8e4e6ac614321441b3947a6f67bf5306729d.

## User question
The user asked whether the Task Hub task is complete and whether all other Project chats now automatically sync.

## Correct answer
NO — the overall Task Hub rollout is not complete, and other Projects must not be told they are already automatically syncing.

## Verified scope
- Current Project / current chat: GitHub connection, Task resolution, dynamic read, append-only GitHub archive, read-back and Mac mirror have been demonstrated.
- GitHub connector is globally installed/enabled and app-specific permission is Allow all actions (from the previous live permission audit).
- GitHub main registry currently contains multiple distinct Projects and Tasks; this confirms that one current Project test cannot be generalized to all Projects.
- Mac AUTO-MIRROR was verified clean and at main HEAD after the previous sync closure.

## Remaining rollout gates
1. Existing Project Instructions have not been bulk-retrofitted with the unified Task Hub module.
2. Each independent Project chat still requires a real acceptance test: GitHub app visible/invokable, correct Project and Task ID resolved, latest handoff dynamically read, one Task-scoped note written/read back, and status reported.
3. Future long-term Project setup must generate the complete Project Instructions with the unified module integrated by default.
4. Static Project Sources are not the live sync mechanism; no repeated Source replacement is required for normal turn archival.
5. Full-account hidden background capture of every native ChatGPT message/reply/tool event remains NOT IMPLEMENTED.

## Operating conclusion
- Current Project: ACTIVE-CHAT ARCHIVE VERIFIED.
- Other Projects: CONDITIONAL / NOT YET ACCEPTED individually.
- Entire account-wide rollout: NOT COMPLETE.
- Do not describe the account as globally auto-synced until the existing Project retrofit and representative independent-chat acceptance have passed.
- Do not ask the user to repeatedly paste the protocol. The expert workflow must own Project-specific instruction integration and perform available tests; where native Project settings cannot be changed by an authorized tool, report that exact boundary without falsely claiming deployment.

## Protection
No other Task, Project Source, historical snapshot, Mac file, n8n asset, production data, Codex policy or Git history was modified or deleted.
