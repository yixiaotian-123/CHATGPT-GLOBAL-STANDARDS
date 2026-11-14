# GLOBAL-HANDOFF-OPS-001｜阶段记录08：Codex Desktop MCP OAuth隔离探针

- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属ChatGPT Project：全领域专家
- 日期：2026-11-14
- 调用方：Codex Desktop
- GitHub：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（main）
- 前序快照：R09
- 前序阶段记录：07_R07_R08_INDEX_RECONCILIATION

## 1. 用户确认与目标

用户明确Codex主要使用方式为Codex桌面应用，并要求继续本Task的独立OAuth客户端设计与实施。目标是为该Task提供独立、最小权限的MCP接入，不与其他Task或Mac调用方共用身份。

## 2. 官方文档核验

### OpenAI Codex

官方文档确认：
- Codex Desktop支持MCP服务器。
- 支持Streamable HTTP。
- 支持OAuth，包括CIMD与DCR。
- 桌面应用、Codex CLI及IDE扩展共享同一Codex主机MCP配置。
- Desktop UI路径为Settings → MCP servers → Add server → 选择Streamable HTTP并输入URL；需要时Authenticate。
- Codex会依据OAuth元数据选择CIMD或DCR，也可使用预注册Client ID。
- OAuth回调URL须严格按Codex实际显示值登记；loopback回调可能采用动态端口。
- 认证信息保存在Codex本地配置，不应放入Git或插件包。

来源：
- https://learn.chatgpt.com/docs/extend/mcp
- https://developers.openai.com/plugins/build/plugins
- https://developers.openai.com/plugins/build/auth

本Task首选Codex Desktop原生Settings直接添加远程MCP服务器，不需要为简单连接先开发portable plugin。若后续需要将MCP和专业Skill打包分发，再单独评估plugin package。

### n8n

官方文档区分：
1. Instance-level MCP：一个实例级入口，集中配置认证、连接客户端和工作流访问范围。
2. MCP Server Trigger：工作流级入口，只暴露单个工作流连接的工具节点。

MCP Server Trigger提供Test/Production URL；Test URL需监听测试事件，Production URL需激活/发布工作流。节点URL必须从n8n节点面板读取，不凭路径猜测。

官方资料：
- https://docs.n8n.io/connect/connect-to-n8n-mcp-server/
- https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-langchain.mcptrigger/

注意：当前n8n MCP Trigger节点类型定义显示authentication可选n8nOAuth2、bearerAuth、headerAuth；部分官方公开节点文档版本仍描述None/Bearer/Header。必须以当前实例真实版本、节点UI和实际OAuth握手为准，不能仅凭schema验证宣布OAuth兼容。

## 3. 现有工作流现场核验

### 主事件Webhook
- ID：ZpjCnYQYggXOwTAb
- Version：436513a9-33e6-4ab2-8f26-c38f7f5b4fe1
- active=false
- n8nOAuth2 + requireExecuteAccess=true + options.oauthClient=bearer
- 不发布、不改动。

### CAS测试工作流
- ID：hVnKqzWLXNQKlBLQ
- Version：c00a5be3-846e-4fc4-bdba-c9b3e9d13a2b
- active=false
- 不发布、不改动。

### 新增Codex Desktop探针
- ID：Mw6cEY362TkIzylH
- 名称：GLOBAL-HANDOFF-OPS-001｜Codex Desktop OAuth MCP Probe V0.1
- Version：770a4576-eaec-4140-9e3f-eca0323e4f74
- n8n Project：53MDS163k59LUR9V（个人项目）
- Folder：wYZdXjbmC4w2Iomg（GLOBAL-HANDOFF-OPS-001｜全局交接中枢）
- active=false；activeVersionId=null
- MCP Trigger：@n8n/n8n-nodes-langchain.mcpTrigger v2.1
- authentication=n8nOAuth2
- requireExecuteAccess=true
- trustedSource=n8n-internal
- includeUserInOutput=false
- path=global-handoff-codex-mcp-probe-v1
- instructions限制为GLOBAL-HANDOFF-OPS-001专用、只读探针。
- 唯一工具handoff_mcp_health_check：只返回服务身份与只读状态，不读写数据库、不调用其他工作流。
- MCP Trigger和Code Tool节点schema validation通过。
- Workflow SDK validation通过，nodeCount=2。
- 创建后完整回读工作流详情与版本历史，确认节点配置、路径、工具代码和inactive状态：VERIFIED。
- n8n connector的get_workflow_details返回triggerInfo说明MCP Trigger不支持通过该connector的execute_workflow直接执行；这不等于外部MCP协议客户端不能访问MCP Trigger。外部MCP连接仍需在工作流激活后单独验证。

## 4. 重要架构纠正

此前初步考虑先构建Codex Desktop portable plugin包。官方Codex Desktop现已支持原生MCP设置和OAuth，不必为了单个远程MCP入口先创建插件包。下一步优先采用：
Settings → MCP servers → Add server → Streamable HTTP → Authenticate。

本Task采用工作流级MCP Trigger隔离探针，避免一开始向Codex开放n8n实例级全局工作流目录。实例级MCP可作为后续比较方案，但若使用必须在Access中仅开放本Task允许的工作流，并配置最小客户端权限；不得直接开放整个实例。

## 5. 当前真实进度与证据

VERIFIED：
- OpenAI官方Codex Desktop MCP连接方式和OAuth/DCR支持已查阅。
- n8n官方实例级MCP与工作流级MCP差异已查阅。
- 新建探针工作流成功。
- 探针节点配置与工作流结构验证通过。
- 探针工作流回读确认inactive=false（即active=false）。
- 主事件Webhook和CAS测试工作流保持未发布。

UNVERIFIED：
- 探针的Test/Production MCP URL精确值（尚未从节点面板读取）。
- n8n当前实例对MCP Trigger n8nOAuth2的真实支持行为。
- OAuth protected-resource metadata、WWW-Authenticate挑战、resource参数和audience绑定。
- authorization server issuer响应与RFC 9207兼容性。
- DCR/CIMD实际协商结果。
- Codex Desktop OAuth浏览器授权、工具发现与调用。
- 无令牌、错误令牌、有效令牌、无工作流执行权限的HTTP测试。
- Mac调用方的独立身份接入。

## 6. 安全边界

- 不激活或发布探针，除非用户明确批准短时端到端测试窗口。
- 不激活主事件Webhook或CAS测试工作流。
- 不把Codex token、refresh token、client secret写入聊天、GitHub、插件manifest或普通日志。
- 不把Mac与Codex共用同一个OAuth client。
- 不使用实例级MCP全局暴露所有工作流。
- 不把生产事件写入工具放进只读探针。
- 不修改其他Task工作流、凭据、数据表或文件。
- 不改动Remote全局allowedDirectories，不做本地Git清理或提交。

## 7. 下一步

1. 通过n8n Remote/UI只读读取探针MCP Trigger节点的Test URL和Production URL，不猜测端点。
2. 核对当前实例OAuth discovery及protected-resource discovery；确认resource参数、audience、PKCE S256、DCR/CIMD、issuer response和callback兼容性。
3. 若n8n MCP Trigger OAuth不满足Codex OAuth MCP规范，停止发布该探针，转评估n8n Instance-level MCP或独立OAuth代理，不通过共享Bearer密钥规避。
4. 用户批准后，短时激活仅只读探针，在Codex Desktop Settings → MCP servers添加Streamable HTTP URL并执行Authenticate。
5. 测试工具发现和只读调用；完成无token、错误token、有效token及权限不足测试。
6. 测试后停用探针并记录结果。
7. 通过后再设计事件提交工具，加入Task ID allowlist、人工审批、幂等及归档；Mac调用方另行注册独立身份。

## 8. 接管指令

继续GLOBAL-HANDOFF-OPS-001。先读取GLOBAL_STANDARDS、PROJECT_REGISTRY、R09、阶段记录08。n8n探针ID Mw6cEY362TkIzylH、Version 770a4576-eaec-4140-9e3f-eca0323e4f74，保持inactive。先只读获取准确MCP URL与OAuth元数据，完成Codex OAuth兼容性评估。未获用户批准不得激活，不要把Webhook与MCP Trigger混淆，不要开放实例级全局工作流，不复用其他Task凭据。
