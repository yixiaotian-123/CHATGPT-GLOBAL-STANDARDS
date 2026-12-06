# 新聊天接管包 R35｜PERSONAL-AI-FOUNDATION-001

- Task ID：PERSONAL-AI-FOUNDATION-001
- 任务：个人AI上下文与创作资产基础系统
- 当前Project：全领域专家（旧归属，尚未迁移）
- 目标独立Project：个人AI上下文与创作资产基础系统（尚未创建）
- 日期：2026-12-06
- Task Hub：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Task分支：feat/personal-ai-foundation-001-2026-12-05
- 最新Task快照：tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-06_R35.md
- 最新Task README：tasks/PERSONAL-AI-FOUNDATION-001/README.md

## 1. 最终目标（用户明确确认）

建设一套能够理解创作任务、识别专业问题、调用合适的知识和创作方法，并持续提升实际作品质量的个人AI创作基础设施。

六大一级模块：
1. 个人上下文与创作偏好。
2. 个人影视素材资产库。
3. 专业知识与创作方法。
4. 专业Skill注册与调用路由。
5. GPT、Codex、Antigravity等Agent接入。
6. 真实创作任务验证。

文案仅是第三模块的一个分支。不能把总项目缩小为文案知识库；完成任何单一模块都不代表总项目完成。

## 2. Project身份与治理

- 用户已同意建立独立ChatGPT Project，名称为“个人AI上下文与创作资产基础系统”。
- 沿用原Task ID，不创建新的文案/创意Task。
- Task已登记在权威main注册表：PROJECT_REGISTRY.md V1.4.80；Commit d9009ef52e179c242678351a10858351531a7ab1；Blob 206a657912aff939067b934e33c23fda0334a248。
- main CHANGELOG V1.50.52；Commit/main HEAD c4eabf53cc17341fe5c62495170338ce8aac6613；Blob d51c407bd1d266f81013ee2f2741ab62aa0b502b。
- main登记明确写明：当前Project仍是“全领域专家”，目标独立Project创建待验收。
- 当前工具不能直接创建原生ChatGPT Project、修改Project Instructions或添加Project Sources；用户需在ChatGPT界面创建并保存。不得声称已部署。

## 3. 已准备的部署文件

目录：tasks/PERSONAL-AI-FOUNDATION-001/project-bootstrap/
- PROJECT_INSTRUCTIONS_V0.1.md：粘贴到新Project Instructions。
- PROJECT_CHARTER_ARCHITECTURE_V0.1.md：总目标和六大模块。
- AGENTS.md：Antigravity/Codex项目级规则。
- AGENT_COLLABORATION_PROTOCOL_V0.1.md：GPT、Antigravity、Codex分工。
- PROJECT_SOURCES_INDEX_V0.1.md：Sources清单和来源状态。
- DEPLOYMENT_CHECKLIST_V0.1.md：部署验收。
- NEW_CHAT_HANDOFF_R35.md：本文件。

以上文件均在Task分支写入并回读核验；详细Blob SHA见Task README/交接记录。

## 4. 当前真实进度

- 个人上下文：历史Task README报告V0.2-R3已用户批准冻结（437行），但本轮未定位原文件；SOURCE_REPORTED / CURRENT_FILE_NOT_LOCATED，不得凭记忆重建。
- 素材库：历史记录报告本地目录结构已建，但当前精确根目录未恢复；外部路径 /Volumes/日常素材盘/吉他吉素材 返回NOT_FOUND；正式资产索引仍为0条。
- 专业知识：747条候选文件清单、SHA-256重复报告和5条专业来源登记已存在；5条文件元数据/哈希已核验；三份商业短片研究仍属于原Task且PROPOSED；JT来源部分审查；R6 Skill来源/许可证未核验。
- Skill Registry：尚无运行时注册/路由实现。
- Agent接入：Antigravity本地工作区创建与AGENTS.md加载尚未验证；Codex也未完成本Task端到端接入测试。
- 真实验证：整体六模块端到端任务尚未完成；CB-04高级TVC按用户要求暂停，禁止自行恢复。

## 5. Antigravity协作

- 目标本地工作区：~/Desktop/HQ/个人AI上下文与创作资产基础系统
- Antigravity官方支持工作区根目录AGENTS.md，但本机Remote后续离线，创建目录和读取回读未完成。
- 不修改全局~/.gemini配置、不改其他Task工作区、不改Codex全局审批。
- 首次打开工作区后先确认AGENTS.md加载，再进行只读测试；每个文件明确唯一写入Agent。

## 6. Project Sources首批候选

优先添加：项目章程/架构、来源索引、专业知识来源登记表及规则、Agent协作协议。
可选添加：747条候选文件清单和重复报告（只代表候选索引，不代表内容审查）。
待找回后添加：Personal Context V0.2-R3原件、个人素材库README和真实资产索引。
所有Sources添加后必须在新Project内抽查读取。当前尚未添加任何Sources。

## 7. 下一步

1. 用户创建新ChatGPT Project并粘贴PROJECT_INSTRUCTIONS_V0.1.md。
2. 添加已取得的首批Sources，读取测试。
3. 恢复Mac Remote，将project-bootstrap文件放入目标本地工作区并回读。
4. 在Antigravity打开工作区，验证AGENTS.md规则加载。
5. 继续六大模块的最小可运行实现，先恢复原始来源和目录，不做大规模重新收集。
6. 每个模块分别验收；最终以真实创作任务证明整套系统可用。

## 8. 接管规则

新聊天首先读取main治理文件与PROJECT_REGISTRY.md，再读取Task分支README、最新R35和后续notes；重新核验main/branch HEAD及DIVERGED状态。不要重新分配Task ID，不要重复已完成的资料盘点，不要把任务缩小为文案知识库，不要合并/变基/强推当前Task分支。
