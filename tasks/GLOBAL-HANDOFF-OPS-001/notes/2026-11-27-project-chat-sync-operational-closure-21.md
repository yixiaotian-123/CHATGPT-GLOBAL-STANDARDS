# Project 对话 GitHub 接入与同步现场核验｜2026-11-27

- Task ID: GLOBAL-HANDOFF-OPS-001
- Project: 全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- Date: 2026-11-27 (+08:00)
- Type: append-only operational audit and current-turn archive.
- GitHub main pinned at audit start: 9ac206ffaa5d2fc2209d8804b09d1466b9daed4c.
- This note does not create a new R/Stage or PR and does not alter Project Sources.

## 1. User direction

The user explicitly requires the synchronization problem to be solved as an operational system, not through repeated manual source replacements, repeated confirmation, or recurring "next step" requests. The user defines goals and authorization boundaries; the expert team owns architecture, diagnosis, implementation and verification.

Immediate scope: ensure Project chats can use the GitHub app, resolve the correct Task, dynamically read the authoritative Task state, and perform assistant-initiated append-only incremental archival with post-write read-back.

## 2. GitHub app / current ChatGPT channel

VERIFIED in this execution:
- Plugin Management search returned GitHub plugin ID `plugin_connector_1p_1a69035c238881919c4190932b2df699`, scope GLOBAL, status ENABLED, installed=true.
- App-specific permission read returned "Allow all actions"; this is not merely the account default permission.
- GitHub repository metadata for `yixiaotian-123/CHATGPT-GLOBAL-STANDARDS` reports default branch main and connector permissions admin=true, push=true, pull=true.
- Current conversation successfully read current main governance files and Task records using the GitHub toolset.
- The current ChatGPT Project instruction context contains the GLOBAL-HANDOFF-OPS-001 role and mandatory Task Hub startup / archive protocol.

Official product behavior checked on 2026-11-27:
- Connected apps can be used inside Project chats by selecting them in the tools (+) menu or referencing the app by name.
- Project instructions apply only within their Project and override global custom instructions.
- GitHub availability varies by plan and product surface; a global connection does not prove a specific chat runtime has exposed the app.
Sources:
- https://help.openai.com/en/articles/10169521-projects-in-chatgpt
- https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt

Interpretation:
- The account-level GitHub app is already connected/enabled and has write-capable app permission. Do not ask the user to reconnect it or repeat repository authorization for every chat.
- A new Project chat should invoke the connected GitHub app by name at task startup. Tool availability and actual invocation must be verified in that chat; plugin installation alone is not proof that the model used it.
- A repository instruction file does not automatically rewrite Project settings. Existing Projects have independent Project Instructions; future long-term Project instructions must be generated with the unified Task Hub module already integrated.

## 3. Mac GitHub-to-Mac mirror

VERIFIED by live read-only Remote inspection at 2026-11-27 23:20 (+08:00):
- Device ID: f77cc52e-76bf-4cff-8ffa-b9a7bb31d975; online.
- AUTO-MIRROR path: `/Users/jitaji/Library/Application Support/TaskHubMirror/CHATGPT-GLOBAL-STANDARDS-AUTO-MIRROR`.
- Local HEAD = origin/main = `9ac206ffaa5d2fc2209d8804b09d1466b9daed4c`.
- Branch: main.
- Worktree: clean.
- LaunchAgent `com.jitaji.github-authoritative-mirror` is loaded.
- Natural log entries show successful main pickup at 23:17:39 (+08:00) to `dbf1008`, then 23:20:12 (+08:00) to `9ac206f`.
- No manual fetch, pull, kickstart or forced sync was performed in this audit.

Conclusion: GitHub main → Mac AUTO-MIRROR is currently synchronized and the scheduled service is active. This is not evidence of ChatGPT conversation capture.

## 4. Project Sources and native ChatGPT chat boundary

- No Project Sources were replaced, uploaded, removed or edited in this audit.
- Project Sources remain a static project context, not a live GitHub mirror.
- No supported ChatGPT Project settings write action is exposed in the current toolset. The ChatGPT browser tab read was denied by browser security policy; no alternate browser/CDP/UI bypass was attempted.
- Therefore, no claim is made that all existing Projects' Project Instructions were bulk-updated.
- Full-account background capture of every native ChatGPT user message, assistant response and tool event remains NOT IMPLEMENTED. The operational protocol here is assistant-initiated incremental archival during active chats, not a hidden background listener or verbatim transcript capture.

## 5. Operating rule from this point

For this Task and any long-term Project whose instructions contain the unified Task Hub module:
1. At the first substantive task request in a new chat, invoke the actual GitHub app/tool; read current main governance entry files and resolve Task ID via PROJECT_REGISTRY.md and the Task README.
2. Dynamically read the latest canonical snapshot, stage record, new-chat package, and subsequent Task notes.
3. Before responding to every substantive user turn, create one concise append-only note in the correct Task notes directory.
4. Fetch the note back and verify exact content, Task ID, Commit SHA and Blob SHA.
5. Report SYNCED only after read-back; otherwise report NOT SYNCED or BLOCKED.
6. Do not create unnecessary PRs, R/Stage snapshots, Project Sources replacement packs, or repeat already verified tests for ordinary notes.
7. If the GitHub app is absent in a specific chat, report that exact chat as BLOCKED; do not ask the user to reauthorize globally unless evidence shows the global app connection has failed.

## 6. Current acceptance state

- Global GitHub plugin installed/enabled: VERIFIED.
- GitHub app-specific full-access permission: VERIFIED.
- Current-chat GitHub read/write tool path: VERIFIED for read; this note's write/read-back is the active acceptance check.
- Mac AUTO-MIRROR main parity and clean worktree: VERIFIED.
- GitHub app visibility in a genuinely separate new Project chat during this execution: UNVERIFIED.
- Bulk retrofit of all existing Project Instructions: NOT PERFORMED; no supported settings-write action was available in this execution.
- Full-account native ChatGPT event capture: NOT IMPLEMENTED.

## Protection

No historical snapshot, existing Task note, Project Source, other Task, n8n asset, production data, Codex approval setting, Mac mirror file or Git history was deleted or overwritten.
