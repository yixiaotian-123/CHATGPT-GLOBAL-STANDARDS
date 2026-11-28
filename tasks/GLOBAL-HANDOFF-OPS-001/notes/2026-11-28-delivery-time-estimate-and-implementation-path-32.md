# Delivery time estimate and implementation path｜2026-11-28

- Task ID: GLOBAL-HANDOFF-OPS-001
- Project: 全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- Main baseline read: 69ffbcb00f3870fc66b7d0bc9f3f650852f75ccd.
- Type: append-only decision note.

## User question
The user asks when the actual goal can be completed: every long-term native ChatGPT Project's new chats should automatically resolve the correct Task, dynamically take over from GitHub, and archive substantive work to GitHub.

## Current source findings
- Current PROJECT_REGISTRY.md (Blob 170c25f5908ec49b02ed3852425084d55ce27170, v1.4.28) lists five known other long-term Project groups beyond this Task Hub Project: 匠心Talk, 商业产品短剧, AIVP, AI自动剪辑, 汝山明. The registry explicitly says this is a known list, not guaranteed to be the complete account Project inventory.
- Unified Project module exists at `PROJECT_INHERITANCE_INSTRUCTION.md` (Blob d0d5e86b535c81de73a04f071f4c2ff79d4258f5) and onboarding template at `PROJECT_ONBOARDING_TEMPLATE.md` (Blob 9474d38c8b46a6ee14d4998a3172d8bd6a9e758b).
- Current Task Hub Project active-chat GitHub read/write/read-back and GitHub → Mac mirror have already been verified. Do not rebuild or retest these components.
- The official OpenAI Projects help page (updated 2026-11-28) says Project instructions are set in each Project's own Project settings, apply only in that Project and override global custom instructions; connected apps can be used in Project chats via the tools menu or by referencing the app by name: https://help.openai.com/en/articles/10169521-projects-in-chatgpt
- Official Agents API session docs expose sessions, turns, events and webhooks for API-managed Agent sessions, not for native ChatGPT Project chats: https://developers.openai.com/api/docs/guides/agents-api/sessions and https://developers.openai.com/api/docs/guides/agents-api/sessions/webhooks

## Professional decision
Preserve the user's native ChatGPT Project workflow as the primary target. Do not replace it with a separate workbench unless the user explicitly changes the product-surface requirement. Do not conflate passive background capture with assistant-initiated active-chat archival.

The correct native-Project implementation path is one-time per-Project instruction deployment, then one genuinely new chat acceptance per Project:
1. Preserve existing project-specific professional instructions.
2. Append the unified Task Hub module exactly once.
3. In a fresh chat, invoke the connected GitHub app/tool.
4. Resolve the correct Task ID from the registry (for projects with multiple tasks, resolve the current task from context; never guess).
5. Read current main and latest Task handoff plus subsequent notes.
6. Write one controlled Task-scoped acceptance note, fetch it back and verify exact content, Commit SHA and Blob SHA.
7. Mark that Project accepted only after the above evidence exists.

## ETA — honest conditional estimate
- For the five currently known other Project groups, once a supported native Project-settings UI control is available in the active execution environment, estimated execution effort is approximately 60–120 minutes for instruction deployment and one fresh-chat acceptance per Project, excluding any Project-specific ambiguity such as the provisional AI-AUTO-EDIT Task ID.
- A complete account-wide calendar ETA cannot honestly be committed until the full native Project inventory is visible and the supported settings-control path is available. The current runtime has GitHub, Mac filesystem/terminal and read-only browser metadata tools, but no supported native Project Instructions editor. The prior host security denial for reading ChatGPT page content remains binding; do not bypass it through alternate browser surfaces, CDP or scripting.
- This is not an estimate that the work will take weeks; it is a conditional focused rollout of known Projects, not a rebuild of the already working sync engine.

## User experience contract
- Do not ask the user to copy/paste the module into every new chat.
- Do not repeat GitHub connector, Codex MCP P2/P3 or Mac mirror tests.
- Do not repeatedly replace Project Sources.
- For future long-term Project creation, GPT must include the unified module directly in the full Project Instructions it generates.
- If native Project UI control is unavailable, do not give a false completion date or pretend a GitHub file update changes native settings. State the exact access prerequisite once, then resume the rollout when the supported control is available.

## Status
- Current Project active-chat archive: VERIFIED.
- Unified Project module and onboarding template in GitHub main: VERIFIED.
- Five known other Project groups: rollout not yet individually accepted.
- Full account Project inventory: UNVERIFIED / registry is not exhaustive.
- Native Project settings write control in current runtime: UNAVAILABLE.
- Overall Task: ACTIVE / ACCOUNT-WIDE ROLLOUT IN PROGRESS; no false PASS.

## Protection
No other Task, Project Instructions, Project Sources, historical snapshot, n8n asset, production data, Codex approval policy, browser session, credentials or secrets were modified.
