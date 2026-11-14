# GLOBAL-HANDOFF-OPS-001｜阶段记录09：MCP OAuth元数据与临时监听验证

- Task ID：GLOBAL-HANDOFF-OPS-001
- Project：全领域专家
- 日期：2026-11-14
- n8n workflow：Mw6cEY362TkIzylH
- Draft version：770a4576-eaec-4140-9e3f-eca0323e4f74
- Codex Desktop：尚未接入
- Test URL（截图核实）：https://jitaji.app.n8n.cloud/mcp-test/global-handoff-codex-mcp-probe-v1

## 本轮实际操作与结果

### A. 用户确认启动临时测试监听
用户明确回复“已启动”。此为用户报告状态 SOURCE_REPORTED；本轮通过HTTP访问Test URL得到响应，证明端点可访问，但n8n execution search没有发现该workflow的execution记录。不能将“用户启动监听”写成“已完成MCP session初始化”。

### B. 无凭据MCP初始化请求
从授权Mac发起HTTP POST：
- URL：Test URL
- Method：POST
- Content-Type：application/json
- Accept：application/json, text/event-stream
- JSON-RPC method：initialize
- 不含Authorization header或任何secret。

实际响应：
- HTTP/2 401 Unauthorized
- WWW-Authenticate: Bearer realm="n8n MCP Server"
- resource_metadata=https://jitaji.app.n8n.cloud/.well-known/oauth-protected-resource/mcp-test/global-handoff-codex-mcp-probe-v1

这是预期认证挑战；只证明端点返回Bearer认证挑战，不证明OAuth授权成功。

### C. OAuth Protected Resource Metadata
GET上述WWW-Authenticate中resource_metadata精确地址，实际响应：
- HTTP/2 404
- JSON：{"message":"Unknown protected resource"}

### D. 根级Protected Resource Metadata
GET https://jitaji.app.n8n.cloud/.well-known/oauth-protected-resource
实际HTTP/2 200，JSON核心字段：
- resource=https://jitaji.app.n8n.cloud/mcp-server/http
- bearer_methods_supported=["header"]
- authorization_servers=["https://jitaji.app.n8n.cloud"]
- scopes_supported包含workflow:read、workflow:write、workflow:execute、credential:read、credential:update、dataTable:read、dataTable:write、project:read、project:write等多项实例级能力。

该资源标识是实例级MCP路径 /mcp-server/http，而非当前MCP Trigger测试URL。

### E. OAuth Authorization Server Metadata
GET https://jitaji.app.n8n.cloud/.well-known/oauth-authorization-server
实际HTTP/2 200，关键字段：
- issuer=https://jitaji.app.n8n.cloud
- authorization_endpoint=https://jitaji.app.n8n.cloud/mcp-oauth/authorize
- token_endpoint=https://jitaji.app.n8n.cloud/mcp-oauth/token
- registration_endpoint=https://jitaji.app.n8n.cloud/mcp-oauth/register
- revocation_endpoint=https://jitaji.app.n8n.cloud/mcp-oauth/revoke
- response_types_supported=["code"]
- grant_types_supported=["authorization_code","refresh_token"]
- token_endpoint_auth_methods_supported=["none","client_secret_post","client_secret_basic"]
- code_challenge_methods_supported=["S256"]
- authorization_response_iss_parameter_supported=true
- scopes_supported包含大量实例/用户级权限，包括workflow、credential、project、dataTable、user、role、securitySettings等权限。

未调用registration_endpoint、authorization_endpoint或token_endpoint；未注册客户端、未发起OAuth登录、未取得或保存任何token。

### F. 当前结论

VERIFIED：
1. Test URL截图实证准确。
2. 无凭据MCP initialize请求返回401及Bearer挑战。
3. 挑战中指向的workflow-path protected-resource metadata返回404 Unknown protected resource。
4. 根级protected-resource metadata返回实例级resource /mcp-server/http。
5. 根级authorization-server metadata支持Authorization Code、Refresh Token、PKCE S256及registration_endpoint。
6. n8n工作流仍active=false，activeVersionId=null。
7. n8n execution search未返回本workflow执行记录。

SOURCE_REPORTED：
- 用户表示已点击“测试此触发器”。

UNVERIFIED：
- 临时测试监听是否持续活跃（HTTP端点可达不等于MCP listener session已建立）。
- Codex Desktop OAuth客户端注册及授权。
- workflow-level MCP Trigger与n8n实例级OAuth resource的兼容性。
- 有效token后是否只允许调用当前工作流只读工具。
- 无token/错误token/有效token/权限不足完整四组测试。
- Codex Desktop工具发现和health check成功。
- 测试监听是否已结束。

## 关键风险与设计判断

当前MCP Trigger返回的WWW-Authenticate声明了一个workflow-path protected-resource metadata URL，但该精确URL返回404。可用的根级metadata反而声明resource为实例级 /mcp-server/http，且scopes列表覆盖广泛实例能力。

因此当前不能把此OAuth配置判定为已实现Task级最小权限隔离。不要将根级metadata的实例级resource直接替换进workflow-level MCP endpoint，也不要通过共享Bearer token绕过resource/audience验证。

## 安全边界

- 不调用DCR registration endpoint，除非先完成resource/audience和权限边界评估。
- 不进行OAuth授权，不保存token或secret。
- 不发布/激活工作流。
- 主事件Webhook ZpjCnYQYggXOwTAb与CAS工作流hVnKqzWLXNQKlBLQ保持停用。
- 不访问或修改其他Task资源。

## 下一阶段建议

1. 查明n8n MCP Trigger的OAuth2模式是否受当前n8n Cloud实例支持，以及是否存在已知限制/版本差异。
2. 向n8n官方支持确认workflow-level MCP Trigger的resource metadata路由为什么返回Unknown protected resource。
3. 评估n8n Instance-level MCP Access能否按客户端/项目/工作流实施严格allowlist；不得默认开放全实例。
4. 如果无法保证Task级最小权限，采用独立OAuth代理或专属n8n实例/项目边界，完成audience绑定和allowlist后再接Codex Desktop。
5. 在上述问题解决前，不继续OAuth DCR注册或用户授权测试。

## 接管指令

继续GLOBAL-HANDOFF-OPS-001。先读取R10和阶段记录09。当前测试URL为截图确认值；workflow-path protected-resource metadata返回404 Unknown protected resource，而root metadata指向实例级 /mcp-server/http。不要DCR注册、不要OAuth登录、不要共享Bearer、不要发布工作流。先解决OAuth resource/audience和Task级权限边界，再决定Codex Desktop接入路径。
