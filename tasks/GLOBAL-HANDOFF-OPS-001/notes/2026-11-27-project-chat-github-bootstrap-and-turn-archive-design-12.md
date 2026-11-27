# Project 新聊天 GitHub 工具接入与逐轮归档机制设计｜2026-11-27

- Task ID: GLOBAL-HANDOFF-OPS-001
- Project: 全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- Date: 2026-11-27 (+08:00)
- Type: proposed operating design; no Project settings or plugin configuration changed.
- GitHub main baseline before this note: 9b6f5d7f601033a4adba58a0621a01b13091e85b.

## 1. Current account and current-chat evidence

- Plugin Management search returned a GitHub plugin with `scope=GLOBAL`, `status=ENABLED`, `installed=true`; its description includes repository inspection, PR/issue triage, CI debugging and publishing changes through a hybrid GitHub connector/CLI workflow.
- Current ChatGPT execution exposes GitHub actions including `fetch_file`, `create_file`, and `update_file`. The prior diagnosis note 11 was created in this chat and fetched back with exact content equality.
- These observations verify the current account/plugin discovery and this conversation's GitHub write/read-back path. They do NOT independently verify that every new Project chat exposes the same tools.
- Keep this ChatGPT-side GitHub plugin/tool path separate from Codex Desktop GitHub MCP and Mac Remote.

## 2. Current OpenAI product documentation findings

Official OpenAI Help Center:
- Projects instructions apply only within their Project and override global custom instructions.
- Connected apps can be used in Project chats through the tools (+) menu or by referencing the app by name.
- GitHub app availability varies by plan and product surface.
- The standard GitHub App documented by OpenAI is read-only. Do not confuse it with a separately available write-enabled GitHub plugin/toolset.
Sources:
- https://help.openai.com/en/articles/10169521-projects-in-chatgpt
- https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt

## 3. Recommended three-layer operating mechanism

### Layer A — account-level app readiness

1. Keep the existing GitHub plugin installed/enabled; do not reinstall without evidence of a connection problem.
2. In ChatGPT Settings > Apps, verify GitHub account connection and that the private repository `yixiaotian-123/CHATGPT-GLOBAL-STANDARDS` is authorized.
3. In a Project chat, check the tools (+) menu for GitHub. If it is absent, the Project instruction cannot grant the missing capability; report BLOCKED and have the user select/connect the app in a supported chat experience.
4. Verify actual available actions. Read-only GitHub access is sufficient for startup takeover but not for write-back. Incremental archive requires the current write-enabled ChatGPT GitHub plugin/toolset or another separately authorized write channel.

### Layer B — Project-level bootstrap instruction

Every long-running Project must include a short Task Hub bootstrap section in its Project settings. Since Project instructions override global custom instructions, the account-level rule alone is not a sufficient deployment guarantee when a Project has its own instructions.

The Project instruction must state:
- Project identity and known Task ID(s), or require registry lookup if the Project contains multiple independent Tasks.
- On the first substantive request of every new chat, invoke the actual GitHub app/tool; read the four governance entry files and dynamically follow the Task README pointers to the latest snapshot, stage record and new-chat package.
- Do not use stale Project Sources or prior chat memory as a substitute for live GitHub reads.
- If GitHub is unavailable, report BLOCKED before claiming takeover; do not silently proceed as synchronized.
- Do not infer Task identity from Project name alone.

### Layer C — active-chat incremental archive

For each substantive user/assistant exchange:
1. Identify the exact Task ID.
2. Create a concise, append-only note under `tasks/<TASK-ID>/notes/`; do not create a PR for an ordinary note when direct authorized write is available and policy permits it.
3. Include the user's substantive request, decisions/constraints, assistant recommendation, deliverables or tool results, evidence status, relevant file/commit references, and next action. Include Chat ID only if the runtime exposes it; otherwise use known chat title and timestamp.
4. Exclude credentials, secrets, sensitive personal data, and unauthorized confidential source material.
5. Fetch the newly written file back and verify exact content, Task ID, Commit SHA and Blob SHA.
6. Report `SYNCED` only after successful read-back; otherwise report `NOT SYNCED` and preserve a copyable note in the conversation.

This is assistant-initiated per-turn archival, not an external background listener. It is a concise task record, not automatically a verbatim transcript of every hidden tool event.

## 4. Project instruction deployment and acceptance

Deployment must be performed separately for each existing Project through Project settings. A GitHub repository update does not change Project settings. New Projects should receive the same bootstrap section during setup.

Acceptance in a genuinely separate new chat:
- The GitHub app/tool is visible and invoked.
- The chat reads current `main`, the four governance files, Task README and latest pointers.
- It reports exact file paths and Blob SHAs, and restores the correct Task identity.
- It performs one controlled test note write only if explicitly approved for the test; then fetches it back and confirms Commit/Blob SHA.
- A missing tool or write action is reported as BLOCKED, not a successful handoff.

## 5. Non-negotiable capability boundary

- Project instructions can direct tool use; they cannot grant a tool that the current chat surface does not expose.
- Native ChatGPT Project instructions and the standard GitHub App do not create a guaranteed event stream for every message, assistant response or tool event across all chats.
- Full-account background capture remains NOT IMPLEMENTED. Exact verbatim capture of all native ChatGPT UI events is not claimed.
- A dedicated API-managed agent/client with supported event delivery would be a separate future architecture; it would not retroactively capture existing native ChatGPT chats.
- Project Sources are supplemental static context, not the live GitHub source of truth.

## 6. Current status

- Existing GitHub plugin is globally installed/enabled: OBSERVED in Plugin Management.
- Current conversation GitHub read/write tool path: VERIFIED by actual note creation and read-back in the preceding turn.
- Availability of the same toolset in every new Project chat: UNVERIFIED.
- Per-Project instruction deployment: UNVERIFIED / not performed by this note.
- Per-turn archive rule: present in the repository's Project inheritance instruction, but not proven deployed to each Project settings page.
- Full-account background event capture: NOT IMPLEMENTED.

## 7. Protection

No Project settings were changed. No plugin was installed, removed or modified. No Codex MCP, Mac Remote, n8n, other Task, historical snapshot, production data, or GitHub branch configuration was changed. This note is a proposed design, not a deployment acceptance.
