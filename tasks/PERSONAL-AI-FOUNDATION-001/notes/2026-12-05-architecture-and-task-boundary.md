# 个人AI基础系统｜架构与任务边界决策记录

- **Task ID：** PERSONAL-AI-FOUNDATION-001
- **ChatGPT Project：** 全领域专家
- **日期：** 2026-12-05
- **状态：** VERIFIED（本轮已完成的登记与本地目录操作） / DRAFT（架构细节待后续阶段验收）

## 1. 用户目标与本轮决策
用户围绕视频中的“本地上下文”和“个人素材库”提出建设需求。经过讨论，确认不将个人上下文、专业Skill与素材资产全部塞入GPT-Codex工作台，而采用“独立系统建设、工作台统一接入”的组织方式。

本轮确立独立Task：
- Task ID：`PERSONAL-AI-FOUNDATION-001`
- Task名称：个人AI上下文与创作资产基础系统
- 所属ChatGPT Project：全领域专家

## 2. 专业判断与架构决策
系统采用四个逻辑层：
1. 个人上下文库：保存经确认的稳定个人背景、经历、兴趣、审美、目标与协作偏好。
2. 个人素材资产库：建立素材元数据与检索入口，保留原件、原路径、来源和使用权限。
3. 专业Skill注册与调用：维护Skill目录、Task所有权、适用范围和调用路由；专业Skill正文由原专业Task独立维护。
4. Agent接入与权限：分别适配ChatGPT、Codex及其他Agent，逐个验证读取能力与权限。

## 3. Task隔离
- GPT-CODEX-WORKBENCH-001继续独立，承担执行、编排和工具协作；只通过接口调用本系统。
- AIVP-AGENT-001、IP-CONTENT-SYSTEM-001、COMMERCIAL-FILM-CONTENT-001等继续独立维护专业知识与Skill。
- IP-CONTENT-SYSTEM-001中的Wild Horse个人IP专用人物档案保持原Task所有权；当前没有证据确认其档案主体与本Task个人上下文主体相同，因此不自动导入。
- 客户、品牌和项目资料继续归属各自Task，不跨项目混用。

## 4. 来源与证据
- 本轮实际读取GitHub当前main的GLOBAL_STANDARDS.md、AGENTS.md、CHATGPT_HANDOFF_POLICY.md、PROJECT_REGISTRY.md、PROJECTS.md、registry.json及README/CHANGELOG相关内容。
- canonical PROJECT_REGISTRY未发现PERSONAL-AI-FOUNDATION-001或同名个人上下文/素材基础Task；PROJECTS.md中GPT-CODEX-WORKBENCH-001仅为候选项，不能据此将本Task并入工作台。
- 相关IP专用个人档案的Task README、范围确认记录及交接资料显示：该档案属于Wild Horse个人IP范围，且用户已明确该档案建档完成，不扩建作品证据库或能力验证库。
- 旧构建分支 `feat/ai-task-hub-bootstrap-2026-11-25` 与当前main比较为DIVERGED（13 ahead / 1179 behind），本轮未使用该旧分支。
- 新分支 `feat/personal-ai-foundation-001-2026-12-05` 从当时读取的main HEAD `3a6c70c0644df3448e7e296b59195be5bca64832` 创建，避免在过期分支上写入。
- 本地Mac Remote已在线；本地目录创建在用户授权的吉他吉AI资料根目录下，详细路径只记录于本地README，不写入公开Task Hub。

## 5. 本轮实际执行
- 创建Task专属GitHub功能分支：`feat/personal-ai-foundation-001-2026-12-05`。
- 创建本地目录骨架：系统治理、个人上下文库、个人素材资产库、Skill注册与调用、Agent接入与权限、来源与版本记录、测试与验收。
- 创建本地README与总体架构/任务边界V0.1。
- 未修改个人上下文V0.2-R1正文；该稿仍待用户审核。
- 未搬移、复制、重命名或删除任何原始素材。
- 未修改其他Task、工作台或专业Skill文件。
- 未部署Project Sources，未宣称跨Agent接入完成。

## 6. 尚未完成
1. 本地README、架构文件及目录结构的写后回读核验。
2. 将Task README、增量Note、初始交接及登记表写入GitHub功能分支并回读。
3. 用户审核个人上下文库V0.2-R1。
4. 素材资产索引试点。
5. 专业Skill目录和路由契约。
6. ChatGPT与Codex独立接入测试及真实任务验证。

## 7. 保护要求
- 不覆盖或改写IP-CONTENT-SYSTEM-001中的Wild Horse个人IP档案。
- 不覆盖AIVP、商业短剧、匠心Talk等专业Task的Skill与知识库。
- 不移动或重命名原始素材。
- 不把个人敏感资料、客户机密或授权不明素材写入PUBLIC Task Hub。
- 不把计划、目录或文档创建描述为自动化运行能力。

## 8. 下一步
先完成本地和GitHub写后回读；随后审核个人上下文V0.2-R1，再进入小批量素材索引试点。
