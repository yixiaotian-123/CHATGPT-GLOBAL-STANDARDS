# Global rollout execution directive｜2026-11-27

- Task ID: GLOBAL-HANDOFF-OPS-001
- Project: 全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- Date: 2026-11-27 (+08:00)
- Type: append-only decision and work directive.
- Main baseline read before write: 084dbe321ba068b2efd77f58a013bf5365dbac07.

## User's explicit direction
The user reiterates that they define the high-level goal and authorize the expert team to own technical architecture, problem solving, implementation and acceptance. The user does not want repeated explanations of limitations, repeated "next step" prompts, manual copy/paste per chat, or claims of completion based on a single chat test.

## Binding acceptance target
The task is not complete until the supported operational workflow is rolled out to existing long-term Projects and is the default for new long-term Projects:
1. Identify Project identity and unique Task ID.
2. Invoke the globally connected GitHub app/tool in each active Project chat.
3. Read current GitHub main governance and latest Task handoff state.
4. Perform assistant-initiated append-only archival for each substantive turn.
5. Read back and verify exact content, Task ID, Commit SHA and Blob SHA.
6. Keep Mac AUTO-MIRROR in parity.
7. Restore the correct Task state in a new chat without asking the user to repeat context.
8. Do not require repeated Project Sources replacement or repeated manual copying of the protocol.

## Current evidence retained
- Current Project active-chat GitHub read/write + read-back: VERIFIED.
- GitHub main → Mac AUTO-MIRROR: VERIFIED.
- GitHub app global installation and app permission: VERIFIED from previous live audit.
- Chrome is installed/running on the authorized Mac; GitHub CLI is authenticated through macOS keyring. No credential material was read or exposed.
- Browser content access to chatgpt.com was explicitly denied by the browser security gate. No attempt was made to bypass it through CDP, browser scripting, extensions, alternate browser surfaces, or indirect page access.
- Current tool inventory does not expose a supported operation for bulk editing ChatGPT Project Instructions. The ChatGPT Space tools manage Spaces/pages, not the native ChatGPT Project settings.
- Existing Projects have not yet been individually accepted; do not claim account-wide deployment.

## Engineering decision
Stop treating another single-chat test, another Project Sources replacement, or another handoff document as the solution. Keep the already verified GitHub + Mac archive path stable. The remaining work is a single controlled rollout of the unified Task Hub startup/archive rule across the existing Project instruction layer, plus default integration for future Project setup, followed by representative fresh-chat acceptance. Use supported account/Project configuration mechanisms only; do not bypass browser security or fabricate a deployment result.

## User experience requirement
The user should not be asked to paste the protocol into every conversation or repeat technical setup. If one account-level configuration action is required, consolidate it into one clearly scoped operation and explain only after the implementation package and exact target are ready. Do not ask for serial confirmations for routine engineering steps.

## Status
- Overall Task: IN PROGRESS — account-wide rollout not yet accepted.
- Current Project sync path: VERIFIED.
- Existing Project rollout: NOT YET VERIFIED.
- Future Project default integration: REQUIRED.
- Full hidden background capture of every native ChatGPT message/reply/tool event: NOT IMPLEMENTED; do not conflate it with assistant-initiated active-chat archival.

## Protection
No other Task, historical snapshot, Project Source, Mac file, n8n asset, production data, Codex approval setting, or Git history was deleted or overwritten.
