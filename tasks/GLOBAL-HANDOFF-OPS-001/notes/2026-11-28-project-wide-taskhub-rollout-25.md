# Project-wide Task Hub rollout｜2026-11-28

- Task ID: GLOBAL-HANDOFF-OPS-001
- Project: 全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- Type: account-wide instruction and acceptance rollout record.
- Main baseline: f27dbe4dd42a5fd802da1de379d2aabbef7e644d

## User direction
The user authorized the expert team to continue implementation through final acceptance. The user defines the overall goal; the expert team owns architecture, technical diagnosis, implementation and verification. Avoid repeated manual copy/paste, repeated Project Sources replacement, unnecessary confirmation loops, and claims of completion based on one chat.

## Final operational target
Every long-term ChatGPT Project chat should identify its exact Project and Task ID; explicitly invoke the connected GitHub app/tool; read current main governance and latest Task handoff plus subsequent notes; append one concise Task-scoped note before each substantive assistant response; read the note back and verify exact content, Task ID, Commit SHA and Blob SHA; report GitHub SYNCED / NOT SYNCED / BLOCKED and Mac mirror status separately; restore the correct Task in a new chat without asking the user to repeat known context.

## Current execution evidence
- GitHub plugin search reports GitHub scope GLOBAL, status ENABLED, installed=true.
- GitHub app-specific permission read reports Allow all actions. Global default remains Allow low-risk actions; no need to broaden all app permissions because GitHub has its own full-access override.
- Current Project instructions contain the Task Hub role and archive protocol; current chat can call GitHub read/write tools.
- Official Projects help says connected apps can be used in Project chats by selecting the app from the tools menu or referring to it by name. Project instructions apply within their own Project and override global custom instructions.
- The account-level custom instructions visible in this conversation already require GPT to integrate the Task Hub module when generating long-term Project Instructions.
- The available ChatGPT Space tools manage Drive-backed Spaces and Pages, not native ChatGPT Project settings. No supported native Project-instruction bulk-edit action is exposed in this runtime.
- Browser content access to chatgpt.com was denied by the browser security policy. No alternate browser surface, raw CDP, browser commands, UI scripting or policy circumvention was attempted.
- Mac AUTO-MIRROR is deployed as a LaunchAgent using the guarded fast-forward-only script; this release requires natural pickup and local SHA parity verification after the GitHub commit.

## Existing Project rollout inventory
- 全局任务交接中枢｜GLOBAL-HANDOFF-OPS: current Project; module present in this Project context; active-chat GitHub read/write/read-back VERIFIED.
- 匠心Talk｜Grok Bot团队建设与能力升级: user previously reported adding the protocol; Project settings read-back and independent fresh-chat write acceptance remain UNVERIFIED (SOURCE_REPORTED).
- 商业产品短剧创作方法研究与实战: COMMERCIAL-FILM-CONTENT-001 registered; Project instruction deployment and independent new-chat acceptance UNVERIFIED.
- AIVP｜AI电影导演与跨平台视觉制作总监: AIVP-AGENT-001; Project instruction deployment and independent new-chat acceptance UNVERIFIED.
- AI自动剪辑项目: AI-AUTO-EDIT-V2-001 remains PROVISIONAL; Project instruction deployment and independent new-chat acceptance UNVERIFIED.
- 汝山明｜李可明创始人IP与商业增长: RSM-FOUNDER-IP-001; Project instruction deployment and independent new-chat acceptance UNVERIFIED.
- Other long-term Projects require exact identity and Task resolution before adding them to the rollout matrix; do not guess, merge or reassign Tasks.

## Changes in this release
- AGENTS.md: per-substantive-turn archive is now the active Project-chat default.
- CHATGPT_HANDOFF_POLICY.md: per-turn archive is required without a 15–20-turn delay.
- PROJECT_INHERITANCE_INSTRUCTION.md: consolidated one unified Project module for new chats and GPT-generated long-term Project instructions.
- Task README: updated to point to this rollout note.
- No historical snapshots were overwritten; no other Task was edited; no Project Sources were replaced; n8n remained paused.

## Acceptance decision
- Current Project active-chat archive path: VERIFIED.
- GitHub app global installation and app-specific permission: VERIFIED.
- New long-term Project instruction generation: account-level rule exists and repository inheritance module now aligns; actual new-Project end-to-end acceptance remains UNVERIFIED.
- Existing Project instruction deployment: NOT COMPLETE; do not represent other Projects as automatically deployed without Project instruction and fresh-chat evidence.
- Full-account background capture of native ChatGPT messages/replies/tool events: NOT IMPLEMENTED.
- Overall Task: IN PROGRESS until existing Project instruction deployment and independent fresh-chat acceptance are complete.

## Official product references
- https://help.openai.com/en/articles/10169521-projects-in-chatgpt
- https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt

## Protection
No secrets, tokens, API keys, cookies or credentials were read or written. No other Task, Project Sources, historical snapshot, production data, n8n asset, Codex approval setting, browser session or uncommitted local work was modified or deleted.
