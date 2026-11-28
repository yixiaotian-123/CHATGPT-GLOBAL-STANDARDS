# Final acceptance gate and execution decision｜2026-11-28

- Task ID: GLOBAL-HANDOFF-OPS-001
- Project: 全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- Main baseline: `ad5ffccbb67f23686640e31cf0870c2b31dcae19`
- Type: final-gate revalidation; append-only.

## User direction

The user reiterated that the expert team is responsible for professional diagnosis, architecture, implementation and acceptance; the user owns the strategic goal. The request is to complete the final rollout step without another cycle of repetitive infrastructure tests or asking the user to restate known context.

## Current authoritative reads

All read directly from GitHub main in this turn:
- `GLOBAL_STANDARDS.md` Blob `1038bdc805f8caa6086624571851804848ab2526`
- `PROJECT_REGISTRY.md` Blob `8076d22c107b3a6cc44dc37a1eb1ca82cfb3860c` (version 1.4.25)
- `README.md` Blob `fe75549e24632941eaff219a3e5a58a59dc3f9c5`
- `CHANGELOG.md` Blob `65e2f90eab1e844dc2cbefdda39362a8d3de09d0`
- `PROJECT_INHERITANCE_INSTRUCTION.md` Blob `d0d5e86b535c81de73a04f071f4c2ff79d4258f5`
- `PROJECT_ONBOARDING_TEMPLATE.md` Blob `9474d38c8b46a6ee14d4998a3172d8bd6a9e758b`
- Task README Blob `5197f68224c50b930c926cb7b7db222720a5dab8`
- Latest R49 / Stage53 historical handoff, note26 rollout closure, note25 project-wide rollout, note28 mirror verification and note29 execution-path audit were also fetched and read from main.

## Official product documentation checked

1. ChatGPT Projects documentation: project instructions are set per Project using Project → more options → Project settings → Instructions; they apply only inside that Project and override global custom instructions. Connected apps can be used in Project chats by selecting them in the tools menu or referring to the app by name:
   https://help.openai.com/en/articles/10169521-projects-in-chatgpt
2. ChatGPT Work Cloud Browser documentation: Work Cloud Browser can interact with supported signed-in websites, but a website may block automated access:
   https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt
3. API Platform Projects documentation describes API organization/project resources and roles, not the native ChatGPT Projects settings surface:
   https://help.openai.com/en/articles/9186755-managing-projects-in-the-api-platform

Do not confuse API Platform Projects with native ChatGPT Projects.

## Runtime capability and security finding

- Current connected tool inventory has GitHub read/write, read-only Browser tab metadata/content (subject to host policy), ChatGPT Space/Pages actions for Drive-backed Spaces, and Remote Desktop Commander file/terminal actions.
- No supported native ChatGPT Project listing or Project Instructions editor is exposed in this runtime.
- The earlier attempt to read a ChatGPT tab's page content was explicitly denied by the browser host security policy. The denial explicitly forbids achieving the same result via workarounds, indirect execution, raw CDP, browser commands, alternate browser surfaces or policy circumvention. This boundary is binding; do not retry via Work Cloud Browser, TinyFish, another browser, desktop scripting or another surface in this runtime.
- ChatGPT Space/Pages tools are not native ChatGPT Project settings controls.
- No native Project settings were changed in this turn.

## Project rollout matrix (source: current PROJECT_REGISTRY.md)

- 全局任务交接中枢｜GLOBAL-HANDOFF-OPS: current Project Instructions include the Task Hub module; this active chat has performed GitHub dynamic read/write/read-back. VERIFIED for this Project/chat only.
- 匠心Talk｜Grok Bot团队建设与能力升级: protocol addition is SOURCE_REPORTED; Project settings read-back and independent fresh-chat write test remain UNVERIFIED.
- 商业产品短剧创作方法研究与实战: Task registered; Project instruction deployment and independent new-chat acceptance UNVERIFIED.
- AIVP｜AI电影导演与跨平台视觉制作总监: Project instruction deployment and independent new-chat acceptance UNVERIFIED.
- AI自动剪辑项目: Task ID AI-AUTO-EDIT-V2-001 remains PROVISIONAL; Project instruction deployment and independent new-chat acceptance UNVERIFIED.
- 汝山明｜李可明创始人IP与商业增长: Project instruction deployment and independent new-chat acceptance UNVERIFIED.
- This is the known registry matrix, not a guaranteed complete inventory of every Project in the account.

## Expert decision

- Do not repeat completed GitHub connector, GitHub write/read-back, Mac AUTO-MIRROR or Codex MCP tests.
- The unified inheritance module and onboarding template are already present in GitHub main. Account-level user instructions already direct GPT to integrate the module when generating long-term Project Instructions.
- The only unresolved deployment/acceptance gate is the native per-Project Instructions field and independent fresh-chat acceptance for each existing Project, plus a fresh-project acceptance test.
- Because this runtime has no supported native Project settings write action and the ChatGPT host explicitly denied alternate browser access, this execution cannot truthfully mark existing Project rollout complete. No unsupported API or alternate UI surface is to be used to bypass the denial.
- Future work should resume only when a supported native Project-settings action is actually available in the active runtime, or when the user performs the official Project settings action. Then deploy the existing module (do not redesign it), preserve original professional instructions, and verify the settings plus a fresh chat's GitHub read/write/read-back. Process all registry-listed Projects in one controlled rollout, not one-by-one conversational loops.
- The official native UI action, when performed by the Project owner, is Project → more options → Project settings → append the unified module to Instructions while preserving existing instructions. No Project Sources replacement is required for this gate.

## Final status

- Current Project active-chat GitHub dynamic read/write/read-back: VERIFIED.
- Unified inheritance module and onboarding template in GitHub main: VERIFIED.
- GitHub main → Mac AUTO-MIRROR: VERIFIED at note29 Commit `ad5ffccbb67f23686640e31cf0870c2b31dcae19`; local mirror HEAD and origin/main equal; clean worktree.
- Existing native Project Instructions rollout: NOT COMPLETE.
- Existing Project independent fresh-chat acceptance: UNVERIFIED.
- Freshly created Project end-to-end acceptance: UNVERIFIED.
- Full-account background capture of all native ChatGPT messages/replies/tool events: NOT IMPLEMENTED; active-chat archival is assistant-initiated where Project instructions and GitHub tool are available.
- Overall Task: IN PROGRESS. Do not issue final PASS.

## Protection

No Project settings, Project Sources, other Task, historical snapshot, n8n asset, production data, Codex approval policy, browser session, credential or secret was modified. No browser-policy bypass was attempted.
