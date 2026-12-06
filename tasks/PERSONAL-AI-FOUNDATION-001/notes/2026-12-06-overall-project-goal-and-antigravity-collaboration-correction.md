# 总项目目标纠偏与 Antigravity 协作边界 — 2026-12-06

- Task ID: PERSONAL-AI-FOUNDATION-001
- ChatGPT Project recorded in current Task README: 全领域专家
- Task name: 个人AI上下文与创作资产基础系统
- Status: USER-CONFIRMED_GOAL / ARCHITECTURE_SCOPE_CORRECTION / PROJECT_SETUP_NOT_YET_DEPLOYED
- Source branch: feat/personal-ai-foundation-001-2026-12-05

## 1. User-confirmed overall goal

用户明确要求：本任务必须以完整总项目目标建立和配置，不得把文案知识、创意能力或其他单一分支误设为独立顶层项目。

总目标：
建设一套能够理解创作任务、识别专业问题、调用合适的知识和创作方法，并持续提升实际作品质量的个人AI创作基础设施。

总项目包含六个相互关联的组成部分：
1. 个人上下文与创作偏好。
2. 个人影视素材资产库。
3. 专业知识与创作方法。
4. 专业 Skill 注册与调用路由。
5. GPT、Codex、Antigravity 等 Agent 接入。
6. 真实创作任务验证。

文案、广告文案、短视频文案、剧本、纪录片故事、创意表达及优秀作品案例研究均属于“专业知识与创作方法”下的专业领域/工作流，不构成替代总项目的新顶层 Task。不得创建 AI-CREATIVE-CAPABILITY-001 来取代或拆分本总项目。确有必要时，只能在本 Task 内建立有清晰边界的工作流或子模块；是否另立 Task 必须基于独立生命周期和用户批准。

## 2. Required end-to-end operating loop

项目应支持以下完整流程：
创作任务接收与理解 → 识别任务类型和专业问题 → 按权限检索个人上下文/项目资料/影视资产 → 路由匹配专业知识与 Skill → 形成方案并调用适当 Agent 执行 → 专业审查与验收 → 真实作品/用户反馈 → 记录可复用经验并更新知识、路由和验收标准。

不能以知识文件数量、Skill 数量、目录数量或单次文案产出替代实际作品质量提升的证据。

## 3. Project-level module boundaries

- Personal Context & Preferences：个人长期背景、经历、目标、审美、创作偏好及协作方式；敏感资料由用户控制并按权限提供。
- Personal Visual Asset Library：视频、图片、音频、3D、图形、模板等创作资产的来源、元数据、预览、检索和授权信息；原件位置与权限必须保留。
- Professional Knowledge & Creative Methods：跨专业领域的原始来源、研究、方法、案例、失败经验和版本；文案只是其中一个分支。分类需区分任务/内容领域、跨领域能力、知识对象类型，不能把不同维度混成单一目录树。
- Skill Registry & Routing：登记 Skill 的 Task 所有权、适用任务、输入输出、触发条件、依赖、版本、权限和验证状态；不复制其他专业 Task 的 Skill 正文。
- Agent Access & Coordination：分别管理 ChatGPT、Codex、Antigravity 等 Agent 的连接、权限、上下文范围、执行职责和验证状态；任何 Agent 均不得默认获得全部个人/客户/项目资料。
- Real-task Validation & Learning：通过真实创作任务验证检索、路由、Skill 和 Agent 协作是否改善最终作品；保留基线、评审、缺陷、迭代和验收证据。

## 4. Antigravity collaboration — evidence and boundary

- SOURCE_REPORTED from prior conversation: “反重力”指 Google 独立桌面版 Antigravity；用户已登录，并要求保持官方原版，不修改 app.asar、不安装汉化补丁。
- SOURCE_REPORTED from prior conversation: GPT 负责目标理解、研究、架构、任务拆解、专业审核与验收；Antigravity 负责在授权工作区读取文件、实施代码/文件修改、运行命令、测试与调试。
- SOURCE_REPORTED from prior conversation: GPT → GitHub → Mac → Antigravity 及 Antigravity → GPT 的回传流程曾在另一个独立项目 jiangxintalk-os-app 中验证，协作目录使用过 GPT_TO_ANTIGRAVITY、ANTIGRAVITY_TO_GPT 和 decisions。
- IMPORTANT LIMIT: 上述 Antigravity 流程不证明 PERSONAL-AI-FOUNDATION-001 的工作区、仓库授权、目录和回传通道已部署或可用。本 Task 必须单独配置和验收；不得沿用其他项目的仓库、目录或权限。
- Proposed for this Task, NOT DEPLOYED: establish a Task-specific coordination area for GPT task packets, Antigravity execution reports, decisions and acceptance evidence. Each task packet must specify objective, scope, allowed files, prohibited actions, expected deliverables, tests and report format.
- Codex remains a separately verified engineering Agent option. Avoid concurrent uncontrolled edits to the same files; assign one execution owner per bounded change and use another Agent for independent review when useful.

## 5. Current verified repository state at this correction

- Current main HEAD: c7ff86584e770ecbc93cd9723e9501280fb370fd.
- Current Task feature branch HEAD: 54f14619a28d36842d808790853f0f29698ac348.
- Compare main...feature branch: DIVERGED, 195 commits ahead / 111 behind.
- PERSONAL-AI-FOUNDATION-001 is not present in current main PROJECT_REGISTRY.md; its current README and R33 handoff exist on the Task feature branch.
- Current Task README Blob: 23f2917c12c01aeb9c70776f6d41e224171b9b1f.
- R33 handoff Blob: db80843e6435530b119c9832f6c4717893c4385e.
- No merge, rebase, force-push or history rewrite was performed. Do not integrate this divergent branch without a separate controlled reconciliation plan.
- Personal Context V0.2-R3 is approved/frozen locally, but Project Sources and Agent deployment are not verified.
- Personal Asset Library storage root exists; formal asset index remains header-only (zero assets indexed).
- Professional source registry V0.1 exists locally with five initial candidate records; it is not a complete or deployed knowledge system.
- Skill registry/routing implementation, Agent adapters, Antigravity access for this Task, and end-to-end real-task validation remain NOT DEPLOYED / NOT VERIFIED.
- CB-04 was explicitly paused by the user and remains paused.

## 6. Required correction to future project setup

1. Preserve Task ID PERSONAL-AI-FOUNDATION-001 and the full six-part overall goal.
2. Configure any dedicated ChatGPT Project around the whole Personal AI Foundation, not around copywriting or another single branch.
3. Treat all professional domains, including copywriting, as subdomains/workstreams under the overall project.
4. Keep specialist Tasks and their original sources independently owned; register and call them by reference.
5. Include GPT, Codex and Antigravity in the Agent access design, but mark each integration only after task-specific permission and end-to-end testing.
6. Do not claim ChatGPT Project creation, Project Instructions deployment, Project Sources deployment, Antigravity integration or overall completion until each is actually performed and read-back/acceptance verified.

## 7. Evidence labels

- VERIFIED: current GitHub main and feature branch heads; current Task README/R33 and source registry records were read in this execution; branch divergence was checked.
- SOURCE_REPORTED: Antigravity product identity, prior role division and successful coordination flow in the separate jiangxintalk-os-app project.
- USER-CONFIRMED: overall six-part goal and requirement that the total project, not the copywriting branch, governs Project setup.
- PROPOSED: Task-specific Antigravity coordination area and end-to-end operating loop.
- NOT DEPLOYED / UNVERIFIED: new native ChatGPT Project, its Project Instructions and Sources, this Task's Antigravity workspace/permissions/coordination, Agent adapters, and complete real-task validation.
