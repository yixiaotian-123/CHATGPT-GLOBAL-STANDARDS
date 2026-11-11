# GLOBAL-HANDOFF-OPS-001｜阶段记录04：V1.5事件接收与登记链路试点

- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属Project：全领域专家
- 任务：全局交接中枢运行能力审计与闭环完善
- 日期：2026-11-11
- 阶段：V1.5 / Event Intake Prototype
- GitHub：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（main）

## 1. 本阶段目标

在不修改V1.0冻结基线、不触碰其他Task资源的前提下，验证显式结构化事件进入n8n、规范化、持久化及重复事件抑制的可行性。此阶段只建立事件接收底座，不自动写GitHub/Mac，不自动批准或发布交接。

## 2. 环境核查

- n8n当前可见个人项目：`53MDS163k59LUR9V`，名称为用户个人项目。
- 未找到现有GLOBAL-HANDOFF专属工作流、Data Table或n8n项目偏好。
- 未修改匠心Talk、DOUYIN-AUTO-001等其他Task工作流、表、凭据。
- Desktop Commander当时剩余额度显示13%；本阶段未开展大范围Remote扫描。

## 3. 已创建的隔离资源

### n8n目录
- 名称：`GLOBAL-HANDOFF-OPS-001｜全局交接中枢`
- Folder ID：`wYZdXjbmC4w2Iomg`
- 位置：个人项目根目录下

### 事件登记表
- 名称：`GLOBAL_HANDOFF_EVENTS_V01`
- Data Table ID：`ZW4Nvuf2Ow1f06hp`
- 字段包括：event_id、task_id、project_name、task_name、event_type、stage_name、summary、完成项/决策/未解决/下一步/证据JSON、文件路径、Git元数据、证据状态、原始payload、payload_signature、draft_markdown、review_status、GitHub归档字段、本地镜像状态和错误信息。

### 接收工作流
- 名称：`GLOBAL-HANDOFF-OPS-001｜交接事件接收与幂等登记 V0.1`
- Workflow ID：`ZpjCnYQYggXOwTAb`
- URL：`https://jitaji.app.n8n.cloud/workflow/ZpjCnYQYggXOwTAb`
- 9个节点。
- 当前active=false，activeVersionId=null；没有发布。
- Webhook配置为POST、n8nOAuth2、requireExecuteAccess=true、trustedSource=n8n-internal；详情回读确认配置字段存在。但工具生成的triggerInfo仍显示“No credentials required”，真实HTTP请求认证尚未独立验证，不能标记为认证VERIFIED。
- 工作流仅做校验、规范化、事件ID存在性检查、首次登记及重复事件忽略；不连接GitHub/Mac写入动作。

## 4. 运行测试及实际证据

### 首次有效事件
- Execution ID：111
- 状态：success
- event_id：`GHO-TEST-20261111-001`
- Data Table回读：1条记录，status=received，review_status=pending。
- 证明：有效事件可经规范化后写入专属Data Table。

### 重复事件
- Execution ID：112（初版连接存在校验旁路问题，见下文）
- 修复后重复事件测试 Execution ID：115
- 状态：success
- 相同event_id的匹配记录数仍为1，未重复插入；重复分支被触发。响应节点分支的最终HTTP行为尚未通过真实Webhook验证。

### 无效事件
- 初版工作流在规范化节点同时连接IF和rowNotExists，导致无效事件绕过IF写入一条测试记录。该问题已发现并修复。
- 修复后无效事件测试 Execution ID：114
- 状态：success
- lastNodeExecuted=返回参数错误；保存节点未执行；event_id=`GHO-TEST-INVALID-002`匹配记录数为0。
- 初版意外写入的`GHO-TEST-INVALID-001`记录保留为测试审计痕迹，未删除或覆盖。它属于无效测试记录，不能当作有效事件。

### 修复后首次有效事件
- Execution ID：116
- 状态：success
- event_id：`GHO-TEST-20261111-002`
- lastNodeExecuted=返回已接收；保存节点执行；Data Table回读1条记录，status=received，review_status=pending。

## 5. 已发现并修复的问题

初版SDK图把规范化节点直接并行连接到IF与rowNotExists，造成校验旁路。已通过n8n workflow update移除规范化节点到rowNotExists的连接，并把rowNotExists改接到IF true输出。修复后实际验证：
- 无效event_type不再写入表；
- 已存在event_id不重复插入；
- 新的有效event_id成功登记。

更新后工作流仍保持未发布。

## 6. 证据状态

| 项目 | 状态 | 说明 |
|---|---|---|
| n8n专属目录创建 | VERIFIED | 创建结果回读 |
| Data Table创建 | VERIFIED | 搜索表结构及记录回读 |
| 工作流草案创建 | VERIFIED | 9节点、inactive=false? 实际active=false；详情回读 |
| 事件规范化 | VERIFIED | Execution 111/116 |
| 无效事件拦截（修复后） | VERIFIED | Execution 114，无效事件002未入库 |
| 重复event_id不重复插入 | VERIFIED（单线程测试） | Execution 115，记录数保持1 |
| 并发重复请求原子性 | UNVERIFIED | Data Table rowExists/rowNotExists后插入并非已证明原子操作 |
| OAuth2真实HTTP认证 | UNVERIFIED | 仅回读节点配置，未做真实HTTP认证测试 |
| GitHub/Mac自动归档 | NOT IMPLEMENTED | 本阶段未创建归档工作流 |
| 人工审批闭环 | NOT IMPLEMENTED | 当前review_status只作为字段 |
| 工作流生产发布 | NOT PUBLISHED | 用户未要求开放生产Webhook，保持停用 |

## 7. 关键风险与限制

1. rowExists/rowNotExists + insert只能防止已存在事件的常规重复插入；并发请求可能同时通过检查，不能承诺原子幂等。后续需研究唯一约束/原子Upsert或事务锁。
2. n8nOAuth2配置字段已保存，但真实请求认证、权限边界、外部调用方令牌流程没有测试。
3. workflow的HTTP响应路径尚未通过真实Webhook验证；当前是n8n测试工具的节点执行验证。
4. 初版错误测试记录`GHO-TEST-INVALID-001`保留在Data Table中，不删除；应在后续审计视图中标注为历史错误测试。
5. 当前无自动审批、GitHub写入、Mac Remote写入、双端SHA比对、自动重试或自动回滚。

## 8. 保护声明

- V1.0冻结规则不变。
- 其他Task工作流、Data Table、凭据不修改。
- 不发布当前Webhook。
- 不清理测试记录、不删除错误测试痕迹。
- 不修改Remote全局allowedDirectories设置。
- 不将当前试点描述为生产可用或后台自动监听。

## 9. 下一阶段优先级

1. 审查并补齐Webhook真实认证路径，确认n8nOAuth2适用的外部调用方式；在未确认前保持未发布。
2. 设计原子幂等机制和并发测试，解决rowExists/rowNotExists竞态。
3. 设计人工审批状态机：pending → approved/rejected；审批前不得写GitHub/Mac。
4. 设计独立归档工作流：GitHub先写后读，Mac随后镜像并回读；冲突保留差异副本，不自动覆盖。
5. 只有以上安全条件和测试通过后，再请求用户确认发布生产Webhook。

## 10. 新聊天接管指令

继续GLOBAL-HANDOFF-OPS-001（全领域专家）。先读取本阶段记录04及R05快照、PROJECT_REGISTRY和GLOBAL_STANDARDS；必要时读取n8n工作流`ZpjCnYQYggXOwTAb`、Data Table `ZW4Nvuf2Ow1f06hp`。当前工作流active=false，不得发布。先解决OAuth2真实HTTP认证和并发原子幂等问题，再设计人工审批及GitHub/Mac归档。保留`GHO-TEST-INVALID-001`测试痕迹，不清理其他Task资源。
