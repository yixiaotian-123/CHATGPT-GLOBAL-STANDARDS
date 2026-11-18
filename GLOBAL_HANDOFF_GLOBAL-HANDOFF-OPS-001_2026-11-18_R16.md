# GLOBAL-HANDOFF-OPS-001｜交接快照 R16

- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属ChatGPT Project：全领域专家
- 任务名称：全局交接中枢运行能力审计与闭环完善
- 日期：2026-11-18
- 权威仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（main）
- 最新阶段记录：STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-18_15_ARCHITECTURE_DECISION.md
- n8n当前个人项目：53MDS163k59LUR9V
- Codex探针：Mw6cEY362TkIzylH
- 探针状态：active=false；activeVersionId=null

## 最终目标
建立安全、可审计、Task隔离的全局交接中枢，让Codex Desktop以独立OAuth身份访问GLOBAL-HANDOFF-OPS-001专属只读MCP；随后再独立接入Mac调用方和写入型事件接口。

## 当前已验证
- GitHub治理仓库读写及回读正常。
- Codex专属MCP探针已建立。
- Production protected-resource metadata与workflow-specific endpoint一致。
- n8n OAuth metadata支持Authorization Code、Refresh Token、DCR、PKCE S256及issuer response iss。
- 当前n8n用户/角色/项目只读审计完成。
- 当前仅有personal project；Team Project数量0；Custom Roles页面提示Enterprise。
- Billing直接URL返回404；精确套餐仍UNVERIFIED。
- 官方研究确认普通workflow Editor具有Update + Run权限，不满足仅执行隔离。

## 架构决策
**ARCHITECTURE_SELECTED = 独立n8n实例。**

不采用：
- 当前个人n8n作为Codex长期生产边界；
- 仅通过共享workflow/Editor角色实现最小权限；
- 立即建设OAuth代理；
- 立即升级当前实例Enterprise。

推荐结构：
Codex Desktop → 独立OAuth client → 独立n8n实例 → GLOBAL-HANDOFF专属MCP探针 → 仅handoff_mcp_health_check。

## 安全状态
- 主Webhook active=false。
- CAS active=false。
- Codex探针 active=false。
- 未注册DCR、未OAuth登录、未获取Token。
- 未创建新n8n实例。
- 未产生付费。
- 当前个人n8n保持原状。

## 下一阶段
只读核验n8n Cloud当前账号是否可以创建独立实例、是否需要新增订阅、具体费用与隔离方式。得到明确费用和创建条件后，再决定是否授权创建。若创建，独立实例从零建立专属探针，不迁移现有其他Task资源。

## 接管指令
继续GLOBAL-HANDOFF-OPS-001。读取GLOBAL_STANDARDS.md、PROJECT_REGISTRY.md、README.md、CHANGELOG.md、R16及阶段记录15。当前架构已选“独立n8n实例”，但尚未创建。不要修改当前个人n8n，不注册DCR，不OAuth登录，不获取Token。下一阶段只读核查新增实例入口、套餐和费用；创建/付费需用户明确授权。
