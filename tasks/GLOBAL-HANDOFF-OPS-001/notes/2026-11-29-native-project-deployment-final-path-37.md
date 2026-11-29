# Native ChatGPT Project deployment — final supported path｜2026-11-29

- Task ID: GLOBAL-HANDOFF-OPS-001
- Project: 全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- Main before write: 2a00e54c3faf7d2faa56a2cfbbd92eb3a0f36a8f
- Prior zero-cost launcher: `tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-11-28-zero-cost-native-project-rollout-alternative-35.md`, Blob `82624f0f126ff7e2c261251762a44a29274dd224`.
- Prior zero-cost execution note: `tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-11-29-zero-cost-rollout-next-step-36.md`, Blob `ff0df428a39a6bf7a01003b3c6faee7fa2ee9015`.

## User request
User again directs execution of the next step and resolution of all remaining issues, with no additional TinyFish payment and no repetitive testing.

## Current authoritative GitHub reads
- Current PROJECT_REGISTRY.md Blob: `a9504f4196def2403966dc97bde695ff83c8c439`, version 1.4.31.
- Current PROJECT_INHERITANCE_INSTRUCTION.md Blob: `d0d5e86b535c81de73a04f071f4c2ff79d4258f5`.
- Current PROJECT_ONBOARDING_TEMPLATE.md Blob: `9474d38c8b46a6ee14d4998a3172d8bd6a9e758b`.
- Current Task README Blob: `784ab9424f5c6ec13f9c0ed2247339604a53f0f1`.
- Current note36 Blob: `ff0df428a39a6bf7a01003b3c6faee7fa2ee9015`.
- Registry records six known Project groups, but explicitly states the list is not guaranteed to include every Project in the account. Known groups: GLOBAL-HANDOFF-OPS; 匠心Talk (multiple Tasks); 商业产品短剧; AIVP; AI自动剪辑 (Task ID remains PROVISIONAL); 汝山明.

## Official OpenAI product documentation rechecked
Source: https://help.openai.com/en/articles/10169521-projects-in-chatgpt
- Lines 49–55: Project instructions are edited from each Project's own menu → Project settings; instructions apply only within that Project and override global custom instructions.
- Lines 86–89: connected apps can be used in Project chats by selecting from the tools menu or referencing the app by name.
- Lines 134–137: a Project owner can update instructions and project resources.
- Lines 280–302: the Compliance API relates to shared-project/workspace compliance controls, not a general native Project Instructions editor.
- OpenAI API Platform Projects are a distinct API resource surface; they are not native ChatGPT Projects.
This confirms that the native setting is per-Project and connected GitHub can be invoked from Project chats. No supported bulk native Project Instructions mutation endpoint is documented in this official product path.

## Tool capability check
- Current environment has GitHub read/write, Mac Remote Desktop Commander, and ChatGPT Space/Pages tools.
- ChatGPT Space list returned zero Drive-backed Spaces; those tools do not manage native ChatGPT Project settings.
- No native ChatGPT Project Instructions list/read/write action is exposed in the current supported tool inventory.
- Previous ChatGPT browser access was explicitly denied by host security policy; this denial is binding. No alternate browser, Work browser, TinyFish, CDP, local browser scripting or other workaround was attempted.
- TinyFish wallet top-up remains declined; no paid service used.

## Final implementation decision
Preserve native ChatGPT Projects as the primary experience. Do not pivot to a separate workbench or claim a GitHub file update mutates native Project settings.

The unified module and exact compact launcher already exist in GitHub main at note35. Use that one launcher once per existing Project's native Instructions, appended without replacing its existing professional instructions. New GPT-generated long-term Project Instructions must include it automatically as already required by the user's account-level instructions and the repository onboarding template. Within each configured Project, new chats inherit its Project Instructions; the assistant then calls the connected GitHub app, resolves the Task ID from the registry, reads latest Task handoff and notes, and archives substantive work with exact read-back.

## Remaining execution boundary
The only remaining operation that changes existing native Project settings is owner-side editing of each Project's Instructions. This runtime cannot perform that action. The user does not need to paste anything into every new chat; the launcher is a one-time per-existing-Project setting update. Fresh-chat read/write acceptance must be tested after each Project has the launcher.

## Status
- Current Project active-chat GitHub read/write/read-back: previously VERIFIED.
- GitHub → Mac AUTO-MIRROR: previously VERIFIED; latest note36 sync exit 0, HEAD=origin/main=2a00e54c3faf7d2faa56a2cfbbd92eb3a0f36a8f, clean.
- Unified module and compact launcher: VERIFIED in GitHub main.
- Official native Project settings mechanism: SOURCE_VERIFIED.
- Existing other Project settings deployment: NOT EXECUTED.
- Per-Project fresh-chat acceptance: NOT EXECUTED.
- Full-account passive background capture of all native ChatGPT messages/replies/tool events: NOT IMPLEMENTED; this is separate from assistant-initiated per-turn archival.
- Do not report account-wide rollout as complete until actual Project setting and fresh-chat evidence exists.

## Protection
No Project Instructions, Project Sources, other Tasks, historical snapshots, n8n assets, production data, Codex approval policy, credentials, secrets or local project files were modified.
