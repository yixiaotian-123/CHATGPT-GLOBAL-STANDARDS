# JCH-CULTURE-CONTENT-SYSTEM-001｜阶段三架构启动与GitHub仓库方案

- Task ID：`JCH-CULTURE-CONTENT-SYSTEM-001`
- ChatGPT Project：匠仓文化｜独立商业影像品牌与AI制作体系建设
- 日期：2026-11-30
- 记录类型：阶段决策与执行计划（append-only）
- 证据状态：本轮GitHub仓库检索、权限与文件读取为 VERIFIED；Google AI Studio/Gemini仓库连接状态 UNVERIFIED。

## 1. 本轮决策

用户要求继续执行下一阶段，并要求项目资料能够由ChatGPT与Google AI Studio/Gemini共同读取。

阶段推进决定：
- 阶段一研究成果V1.1维持有条件通过状态。
- 阶段二方法论V1.0-R1.1.1作为当前工作基线，仍为 NOT_APPROVED / NOT_FROZEN；不得声称正式批准或冻结。
- 不再为非关键文档细节启动新的全面修订轮次。
- 阶段三总体软件架构草案立即启动。
- 真实性、HC岗位权责/用户审批、业务对象与状态边界三项核心规则作为架构硬约束继续收口；未核实细节不提前冻结。
- 软件开发、数据库实现、真实案例生产均未开始。

## 2. GitHub仓库核验

已检索用户账号可访问的仓库：

1. `yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`
   - Visibility：PUBLIC
   - Default branch：main
   - ChatGPT GitHub Connector：当前连接具有admin/maintain/pull/push权限，已实际读取治理文件及本Task记录。
   - 用途：账号级治理、Task登记、交接与非敏感状态记录；不是本项目专属代码仓库。
   - 安全边界：不得在此公开仓库放入未授权商业机密、敏感客户资料或完整内部制作资产。

2. `yixiaotian-123/jiangxintalk-grok-knowledge`
   - Visibility：PRIVATE
   - 属于匠心Talk知识资料，不得与本Task混合。

3. `yixiaotian-123/AIFILM-SKILL-001`
   - Visibility：PRIVATE
   - 属于AIVP独立任务，不得与本Task混合。

4. `yixiaotian-123/cinebreak-director-studio`
   - Visibility：PRIVATE
   - README显示为独立AI Studio工程；没有证据证明它属于本Task，不得挪用或混合。

本次账号仓库搜索未发现匠仓非遗故事化内容系统专属私有仓库。

## 3. 仓库方案

建议新建独立私有仓库：
`yixiaotian-123/jiangcang-heritage-content-system`

建议用途：
- 保存本项目专属需求、方法论正式版本、架构蓝图、原型说明、软件源码、测试记录和项目交接。
- 通过GitHub授权分别向ChatGPT GitHub Connector与Google AI Studio/Gemini开放所需权限。
- 主分支保存已批准版本；开发采用独立分支和受控合并。
- 大型视频、图片原件及未授权原始资料不直接存入Git；仅存元数据索引或受控外部存储引用。
- 不保存Token、API Key、Cookie、密码或其他凭证。

当前可用GitHub Connector工具没有创建新Repository的动作；因此本轮未创建仓库。需用户在GitHub创建Private仓库，并分别授权ChatGPT GitHub App和Google AI Studio/Gemini连接。两端的实际读取与写入均须各自回读验证。

## 4. 阶段三架构草案范围

总体架构蓝图将覆盖：
1. 产品边界与用户工作台。
2. 从选题到交付的端到端业务流程。
3. 内容决策、文化证据、故事剧本、IP人物、导演制作、视觉资产、质量审批、项目交付等业务能力。
4. HC岗位协作与任务唯一OWNER。
5. 事实证据、内容性质、视觉来源、事实核查结果、任务执行状态和用户审批记录的分离。
6. 关键业务对象及关系（仅为候选概念，不冻结数据库字段）。
7. 人工审批、版本快照、权限和审计。
8. MVP范围与明确不做事项。
9. AI模型、外部视觉工具、GitHub及文件存储的集成边界。
10. 验收指标与阶段门槛。

架构设计必须遵循：
- 先建设系统，再用真实题材案例验证。
- 不把方法论、原型或提示词描述成已实现软件功能。
- AI不得替代HC-A1事实签发或用户审批。
- HC-A1事实核查四态与HC-00任务执行六态不得混用。
- Brief、方案、生成执行记录、实际资产、验收记录、正式冻结记录属于不同性质的业务记录，不做成单一线性Status。
- 不合并HC岗位、AIVP、匠心Talk、AI自动剪辑或其他独立任务。

## 5. 当前状态

- Stage 1：CONDITIONAL_PASS。
- Stage 2：R1.1.1为工作基线，NOT_APPROVED / NOT_FROZEN。
- Stage 3：ARCHITECTURE_DRAFT_IN_PROGRESS。
- Project-specific private repository：NOT_CREATED / BLOCKED（等待用户创建并授权）。
- Google AI Studio/Gemini读取：UNVERIFIED。
- Software code/database：NOT_STARTED。
- Real case production：NOT_STARTED。

## 6. 下一步

1. 在当前对话形成总体架构蓝图V1.0草案。
2. 用户创建并授权项目专属私有GitHub仓库后，将完整项目文档与后续成果同步至该仓库。
3. 对三项核心规则作一次集中确认，不再因非关键细节阻塞架构。
4. 完成架构评审后进入可交互原型设计。

