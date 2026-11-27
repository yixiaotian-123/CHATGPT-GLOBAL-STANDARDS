# 同步能力范围确认｜2026-11-27

- Task ID: GLOBAL-HANDOFF-OPS-001
- Project: 全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- Date: 2026-11-27 (+08:00)
- Type: append-only clarification of operational acceptance; no new R/Stage/PR.

## User question
The user asked whether synchronization can now be implemented.

## Confirmed answer
YES — the active-chat incremental archive path has been demonstrated end-to-end in this Project:
1. ChatGPT invokes the connected GitHub app/tool.
2. Resolve the stable Task ID and read current authoritative Task records.
3. Write a Task-scoped append-only incremental note to GitHub main.
4. Read the exact file back and verify content, Task ID, Commit SHA and Blob SHA.
5. Run the existing guarded Mac AUTO-MIRROR script and verify local HEAD = origin/main, branch main, clean worktree, and note Blob parity.

The preceding note21 and Task README update were already mirrored to Mac with verified SHA parity at Commit 30f0ce883ff2f67efff70fd9ab181b50ec60bad1.

## Exact scope and limits
- VERIFIED: current Project / current active chat GitHub access, dynamic task read, GitHub append-only write/read-back, and GitHub main → Mac mirror.
- Operational expectation: for each substantive turn in a Project whose Project Instructions include the Task Hub module, the assistant should attempt incremental archival before responding and report SYNCED only after read-back.
- CONDITIONAL: a different Project chat must expose the connected GitHub app in its tool runtime and have the Task Hub instructions; each such chat's tool access must be invoked, not inferred from the global app connection.
- NOT IMPLEMENTED: a hidden background service that automatically captures every native ChatGPT user message, assistant response, and tool event across all chats without the assistant invoking the GitHub tool.
- NOT GUARANTEED: archival on a turn where the GitHub tool is unavailable, permission is denied, or the assistant fails to invoke it. In such cases report NOT SYNCED / BLOCKED; do not claim success.
- Static Project Sources are not the real-time sync mechanism and do not need to be replaced for each turn.

## User impact
The user does not need to manually copy notes, repeat GitHub authorization, replace Project Sources, or trigger Mac sync for ordinary active-chat archival. The assistant owns the workflow and must report exceptions clearly.

## Protection
No other Task, historical snapshot, Project Source, Mac file, n8n asset, production data, Codex policy, or Git history was modified or deleted by this clarification.
