# PERSONAL-AI-FOUNDATION-001｜个人AI上下文与创作资产基础系统

## Task identity
- **Task ID:** `PERSONAL-AI-FOUNDATION-001`
- **ChatGPT Project:** `全领域专家`
- **Task name:** 个人AI上下文与创作资产基础系统
- **Status:** `ARCHITECTURE_V0.1_CREATED / LOCAL_SCAFFOLD_VERIFIED / PERSONAL_CONTEXT_V0.2-R3_CANDIDATE_CREATED_AND_READBACK_VERIFIED / USER_APPROVED_THREE_WORDING_CHANGES / FINAL_USER_REVIEW_PENDING / R2_PRESERVED / NOT_FROZEN / NOT_DEPLOYED / FEATURE_BRANCH_DIVERGED_FROM_MAIN`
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
- Local directory scaffold and architecture V0.1 created and read back.
- User-supplied Personal Context V0.2-R2 was saved to the private local source path and read back in full (419 lines); it remains DRAFT / NOT APPROVED.
- A full content and internal-consistency audit is complete. The user approved the three wording refinements; a separate 429-line V0.2-R3 candidate was created and read back successfully. R2 remains preserved and unchanged. R3 is still DRAFT pending final user review.
- The earlier V0.2 user-provided draft remains preserved as a separate local historical file. The full R2 body is not published to this PUBLIC Task Hub.
- Asset index, Skill registry implementation, Agent adapters and real-task validation are not built.

## Latest records
- Personal Context V0.2-R2 private save/read-back note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-personal-context-v0.2-r2-local-save-and-readback.md` (Blob `838fd31bc65e38290099cef7bc2a33d39c6e5a7a`; commit `d273052627e5ec551b8c342874189f9da268ad74`)
- Personal Context V0.2-R2 content-audit metadata note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-personal-context-v0.2-r2-content-audit.md` (Blob `dc1d5f93e7211a70a18878bcb66aee8f69870b8b`; commit `b265cf27f6867c36c6abca46a60a22fe1ea1485f`)
- Personal Context V0.2-R3 candidate status metadata note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-personal-context-v0.2-r3-candidate-created.md` (Blob `30cd6b1e925879f70620908bc4e3bf4a8d6b06a3`; commit `39a1fd6ab86c3dac2327aef680b87add776bd737`)
- Latest handoff R09: `tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-05_R09.md` (Blob `4d31d8a5b2c0534ae561413fbaa363361a3e5932`; commit `808ba6ebeb15304fd0c26bf45ce6d514a17b52d5`)
- Previous R01-R08 handoffs are preserved.
- Branch status: DIVERGED from main; no merge/rebase performed. Exact comparison evidence is recorded in the latest Task-scoped branch-check note; do not infer that this feature branch is synchronized with main.
- Feature branch/main divergence check: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-feature-branch-main-divergence-check.md` (Blob `513de46155b7084fe0ffeaa61dac4d9dd107d97e`)
- Local scaffold and GitHub read-back verification note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-local-scaffold-and-github-readback-verification.md` (Blob `ad80391e9411279384261f6938527b2fa58503dd`)
- Architecture and boundary note: `tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-architecture-and-task-boundary.md`

## Next priorities
1. User reviews the complete private V0.2-R3 candidate; the three wording changes have already been approved and R2 remains preserved.
2. After explicit final approval, promote R3 as the current formal version and update canonical local pointers with readback verification.
3. Only then pilot an asset index on a small, reusable, non-sensitive sample without moving originals.
4. Register existing specialist Skills and their Task ownership; define minimum routing metadata.
5. Validate ChatGPT and Codex access separately, then test one real creative task end-to-end.
