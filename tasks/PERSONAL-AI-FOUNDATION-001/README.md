# PERSONAL-AI-FOUNDATION-001｜个人AI上下文与创作资产基础系统

## Task identity
- **Task ID:** `PERSONAL-AI-FOUNDATION-001`
- **ChatGPT Project:** `全领域专家`
- **Task name:** 个人AI上下文与创作资产基础系统
- **Status:** `ARCHITECTURE_V0.1_CREATED / LOCAL_SCAFFOLD_VERIFIED / TASK_HUB_READBACK_VERIFIED / USER_APPROVED_PERSONAL_CONTEXT_V0.2-R1 / SOURCE_BODY_UNAVAILABLE / CANONICAL_SAVE_BLOCKED / FEATURE_BRANCH_DIVERGED_FROM_MAIN / NOT_MERGED_TO_MAIN / NOT_DEPLOYED`
- **Task Hub:** `yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`（PUBLIC；仅存非敏感登记、决策摘要和交接）
- **Private local source of truth:** 用户控制的本地目录；具体路径仅保存在本地README，不写入公开Task Hub。
- **Current branch:** `feat/personal-ai-foundation-001-2026-12-05`
- **Base:** 当前main（创建分支时读取的main HEAD：`3a6c70c0644df3448e7e296b59195be5bca64832`）
- **Last verified:** 2026-12-05

## Goal
建设本地优先、跨Agent可调用、由用户控制的个人AI基础设施，为不同AI Agent按需提供个人上下文、个人素材资产检索入口，以及由专业Task独立维护的Skill目录和调用路由；通过标准接口供GPT-Codex工作台及其他Agent调用。

## Architecture
1. **Personal Context Library：** 个人长期背景、专业经历、兴趣、审美、目标和协作偏好；事实保留来源、日期和可信状态。
2. **Personal Asset Library：** 个人可复用素材的元数据索引和检索入口；保留原件、原路径、来源与使用权限。
3. **Skill Registry & Routing：** 登记专业Skill的Task归属、适用范围、输入输出、触发条件、版本和验证状态；不复制专业Skill正文。
4. **Agent Access：** 为ChatGPT、Codex及其他Agent分别建立访问适配和权限；逐个验证，不假定自动共享。

## Task boundaries
- 独立于 `GPT-CODEX-WORKBENCH-001`；工作台是执行与编排入口，只通过接口调用，不拥有本系统的唯一资料管理权。
- 不接管或合并 `AIVP-AGENT-001`、`IP-CONTENT-SYSTEM-001`、`COMMERCIAL-FILM-CONTENT-001` 等专业Task；只登记其Skill入口和调用契约。
- `IP-CONTENT-SYSTEM-001` 中的Wild Horse个人IP专用人物档案属于其原Task范围；本Task不自动导入，也不推定该档案主体与本Task主体相同。
- 客户、品牌和项目资料继续归各自Task管理；未经授权不跨项目共享。
- 原始素材不移动、不覆盖；索引不等于复制、授权或获得使用权。
- 本地资料不自动同步到GitHub或Project Sources；各通道分别验证。
- 本系统提供检索上下文，不训练模型权重，也不代表所有Agent自动读取全部资料。

## Current progress
- GitHub canonical registry and current main governance read in this execution.
- No duplicate Task ID or existing Personal Context/Asset Library Task found in the canonical registry.
- Task-specific feature branch created from current main.
- Local directory scaffold and architecture V0.1 created; local read-back is the next verification gate.
- Personal Context V0.2-R1 has been explicitly approved by the user, but its exact full body could not be recovered; canonical private save is BLOCKED. No substitute was reconstructed.
- Asset index, Skill registry implementation, Agent adapters and real-task validation are not built.

## Latest records
- Personal Context V0.2-R1 approval/source recovery blocker: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-personal-context-v0.2-r1-approval-source-recovery-blocker.md` (Blob `257800921d2f676964ae4e3016a9f37b291b7228`)
- Latest handoff R04: `tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R04.md` (Blob `99612693c048535fc1de004d030c498096e1c248`; commit `5c02a017c2ad7ad6cce470c7c089659c323bb1c8`)
- Feature branch/main divergence check: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-feature-branch-main-divergence-check.md` (Blob `513de46155b7084fe0ffeaa61dac4d9dd107d97e`)
- Local scaffold and GitHub read-back verification note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-local-scaffold-and-github-readback-verification.md` (Blob `ad80391e9411279384261f6938527b2fa58503dd`)
- Architecture and boundary note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-architecture-and-task-boundary.md`
- Latest handoff R03: `tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R03.md` (Blob `ea9bf1f34753f1a049014a747ae9c9119645a938`; commit `83e078e7c01d55d381d2c0e90806313602eb3cf6`)
- Previous handoffs R01 and R02 are preserved.

## Next priorities
1. Verify local README, architecture file and directory scaffold by read-back.
2. Review and approve the Personal Context Library V0.2-R1 draft; only then save its private canonical copy.
3. Pilot an asset index on a small, reusable, non-sensitive sample without moving originals.
4. Register existing specialist Skills and their Task ownership; define minimum routing metadata.
5. Validate ChatGPT and Codex access separately, then test one real creative task end-to-end.
