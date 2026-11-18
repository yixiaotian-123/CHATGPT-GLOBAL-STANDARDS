# GLOBAL-HANDOFF-OPS-001｜交接快照 R17

- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属ChatGPT Project：全领域专家
- 任务名称：全局交接中枢运行能力审计与闭环完善
- 日期：2026-11-18
- 权威仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（main）
- 最新阶段记录：STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-18_16_N8N_CLOUD_INSTANCE_PRECHECK.md
- 当前个人n8n实例：jitaji.app.n8n.cloud
- Codex探针：Mw6cEY362TkIzylH
- 探针状态：active=false；activeVersionId=null

## 最终目标
建立安全、可审计、Task隔离的全局交接中枢，让Codex Desktop以独立OAuth身份访问GLOBAL-HANDOFF-OPS-001专属只读MCP；随后再独立接入Mac调用方和写入型事件接口。

## 架构
ARCHITECTURE_SELECTED：
- **独立n8n Cloud账户/实例**
- Codex Desktop独立OAuth client
- 只部署GLOBAL-HANDOFF-OPS-001专属只读MCP
- allowlist：handoff_mcp_health_check
- requireExecuteAccess：true
- 现有个人n8n不迁移、不改造为Codex长期生产安全边界

## 已验证
- 当前个人n8n仅显示Personal项目；GLOBAL-HANDOFF资源在其中。
- 官方n8n当前Cloud价格：Starter 20€/月年付展示价、2.5K executions；Pro 50€/月年付展示价、10K executions；Enterprise Contact Sales。
- 官方创建新Cloud实例说明要求使用与当前实例不同的邮箱，并从n8n.io Get Started创建新的实例/子域名。
- Starter/Pro试用无需信用卡。
- 当前个人n8n未发现普通“新增第二Cloud实例”入口。

## 当前阻塞
- 第二邮箱未确认。
- 新实例计划未选定（Starter/Pro）。
- 未创建新实例。
- 未产生付费。

## 安全状态
- Codex探针 active=false、activeVersionId=null。
- 未DCR、未OAuth、未Token。
- 主Webhook/CAS保持停用。
- 当前个人n8n保持原状。

## 下一步
准备创建独立Cloud实例。需要一个不同于当前实例的邮箱；创建/试用前明确计划。若使用试用，可先无信用卡验证实例、MCP、OAuth兼容性，再决定正式付费。
