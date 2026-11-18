# GLOBAL-HANDOFF-OPS-001｜阶段记录15：OAuth承载架构决策

- 日期：2026-11-18
- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属Project：全领域专家
- 本阶段性质：只读研究 + 架构决策；没有创建实例、升级套餐、注册OAuth客户端或发布工作流。

## 1. 研究依据

OpenAI官方MCP OAuth要求：
- Protected Resource Metadata必须正确发布。
- OAuth流程必须携带resource参数，并将其绑定到access token audience。
- MCP server逐请求验证issuer、audience、expiration和scopes。
- Authorization Code + PKCE S256必须支持。
来源：https://developers.openai.com/plugins/build/auth

n8n官方当前定价/权限资料：
- Starter：1 shared project；无Project Editor、Instance Admin、Project Viewer、Custom Roles。
- Pro：3 shared projects；提供Project Admin、Project Editor、Instance Admin，但没有Project Viewer或Custom Roles。
- Enterprise：Unlimited shared projects，并提供Project Viewer和Custom Roles。
- n8n官方Workflow Sharing文档显示，普通workflow Editor可View、View executions、Update、Run、Export；因此“共享workflow给非管理员”并不能构成仅执行权限隔离。
来源：https://n8n.io/pricing/
来源：https://docs.n8n.io/workflows/sharing/
来源：https://support.n8n.io/article/n-8-n-cloud-subscription-features-per-tier

## 2. 三种架构评估

### A. 继续使用当前个人n8n实例
结论：不推荐作为长期生产方案。

原因：
- 当前实例存在其他工作流/任务。
- 当前只有Owner身份证据。
- Team Project数量为0。
- Custom Roles未开放。
- 普通workflow共享的Editor权限包含Update和Run，不能满足“Codex只能执行只读探针”的最小权限目标。
- 即使requireExecuteAccess=true，也不能单独证明OAuth token已经被限制到Task级资源。

可用于：
- 临时协议验证、开发和兼容性测试。
不用于：
- Codex长期生产身份。

### B. 为GLOBAL-HANDOFF-OPS-001建立独立n8n实例
结论：当前最推荐。

安全优势：
- 实例边界本身成为Task边界。
- Codex长期身份即使属于该实例Owner，也不会天然看到其他业务Task。
- 可以只部署GLOBAL-HANDOFF-OPS-001需要的MCP探针、Data/Workflow资源。
- 不依赖Enterprise Custom Roles才能获得基础任务隔离。
- 未来Mac客户端可以在同一专属实例中使用不同OAuth客户端身份。

代价：
- 增加一个n8n运行实例及相应费用/维护。
- 如果采用n8n Cloud，当前账号是否能直接新增实例及具体价格尚未验证。
- 如果采用self-hosted，需要自行维护部署、HTTPS、备份、升级和安全。

适用：
- 当前阶段以及未来将GLOBAL-HANDOFF作为独立长期基础设施。

### C. 在当前n8n前增加独立OAuth代理
结论：暂不推荐作为第一选择。

理论优势：
- 可以自定义Codex client、resource、audience、scope和Task级策略。
- 可以把OAuth身份层与n8n实例权限层分离。

主要问题：
- 增加一个新的安全关键组件，需要自行维护OAuth 2.1/MCP resource metadata、token issuance/validation、audience、PKCE、密钥、日志和故障恢复。
- 后端仍然需要安全调用n8n；如果后端使用Owner级身份，代理反而可能把高权限集中到一个新的单点。
- 对当前只有一个只读Task的需求，工程复杂度明显高于独立n8n实例。

适用：
- 未来需要统一管理多个外部MCP客户端、多个Task、复杂组织级授权时再评估。

## 3. 最终专业建议

当前采用：

**B：GLOBAL-HANDOFF-OPS-001独立n8n实例**

不升级当前个人实例到Enterprise作为第一选择，也暂不建设OAuth代理。

理由不是“最便宜”，而是：
1. 安全边界最直观；
2. 对当前任务规模最容易审计；
3. 避免把用户现有个人n8n的其他工作流暴露给Codex；
4. 不需要先购买Enterprise才能获得最基本的Task隔离；
5. 后续仍可在独立实例内部继续验证DCR/PKCE/resource/audience。

## 4. 决策状态

ARCHITECTURE_SELECTED：

- Target：独立n8n实例
- Codex：独立OAuth client
- MCP：只部署GLOBAL-HANDOFF-OPS-001专属只读探针
- Tool allowlist：handoff_mcp_health_check
- requireExecuteAccess：保持true
- 当前个人n8n：继续保留，不迁移、不删除、不修改
- 主事件Webhook/CAS：继续保持停用
- 当前探针：保持active=false

UNVERIFIED：
- n8n Cloud新增独立实例的具体购买/计费方式。
- 独立实例是否可直接复用当前n8n Cloud账号。
- 新实例OAuth metadata与Codex Desktop的最终端到端兼容性。

## 5. 下一阶段

下一阶段只做“独立n8n实例落地前置核验”：
1. 查询n8n Cloud当前账号是否存在创建/新增实例入口。
2. 确认是否需要新订阅、具体套餐和费用。
3. 确认是否能在不影响现有个人实例的情况下创建独立实例。
4. 只有用户明确批准实例创建/付费后，才创建。
5. 创建后重新建立专属MCP探针，再进入DCR/OAuth测试。

本阶段不执行任何付费、创建实例或OAuth操作。
