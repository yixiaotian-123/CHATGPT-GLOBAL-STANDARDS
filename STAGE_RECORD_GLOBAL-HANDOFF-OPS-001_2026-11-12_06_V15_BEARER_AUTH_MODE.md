# GLOBAL-HANDOFF-OPS-001｜阶段记录06：V1.5 OAuth2 Bearer-only入口配置

- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属Project：全领域专家
- 任务：全局交接中枢运行能力审计与闭环完善
- 日期：2026-11-12
- 阶段：V1.5 / Bearer-only Authentication Configuration
- GitHub：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（main）
- n8n Project：53MDS163k59LUR9V

## 1. 继承与现场核验

- 读取GLOBAL_STANDARDS.md、PROJECT_REGISTRY.md、R06及阶段记录05。
- n8n project preferences回读：无已保存偏好。
- 主工作流ZpjCnYQYggXOwTAb active=false。
- CAS测试工作流hVnKqzWLXNQKlBLQ active=false。
- 未修改其他Task工作流、表或凭据。

## 2. 官方OAuth元数据验证

实际读取公开端点：
`https://jitaji.app.n8n.cloud/.well-known/oauth-authorization-server`

返回：
- issuer：`https://jitaji.app.n8n.cloud`
- authorization_endpoint：`/mcp-oauth/authorize`
- token_endpoint：`/mcp-oauth/token`
- registration_endpoint：`/mcp-oauth/register`
- grant_types_supported：authorization_code、refresh_token
- token_endpoint_auth_methods_supported：none、client_secret_post、client_secret_basic
- code_challenge_methods_supported：S256

结论：该n8n实例公开提供OAuth Authorization Code + PKCE及动态客户端注册能力。此处元数据是公开能力，不代表当前未发布Webhook已完成资源级授权。

## 3. 主Webhook配置调整

Workflow ID：`ZpjCnYQYggXOwTAb`

将Webhook V2.2节点options.oauthClient从默认auto显式设为bearer：
- httpMethod=POST
- authentication=n8nOAuth2
- requireExecuteAccess=true
- trustedSource=n8n-internal
- options.oauthClient=bearer
- responseMode=responseNode

节点独立配置校验：VALID。
n8n工作流更新返回appliedOperations=2。
保存版本：
- 名称：V0.2.1｜OAuth2仅Bearer模式
- Version ID：`436513a9-33e6-4ab2-8f26-c38f7f5b4fe1`

更新后重新读取工作流详情，确认配置字段准确保存。
主工作流active=false、activeVersionId=null，未发布。

此配置使无Bearer Token的请求不采用浏览器交互式OAuth自动模式；目标客户端需提供Bearer Access Token。由于Webhook未发布，真实资源端点尚未提供可完成授权的运行态验证。

## 4. 调用方身份方案（当前设计，不代表已实施）

| 调用方 | 计划方式 | 状态 |
|---|---|---|
| ChatGPT当前连接器 | 通过已授权n8n连接器直接管理/执行，不把连接器身份暴露给Webhook | PROPOSED |
| Codex/本地开发环境 | 独立OAuth public client，Authorization Code + PKCE，用户浏览器同意，Bearer access token | PROPOSED |
| Mac自动化脚本 | 独立OAuth public client/本地安全token cache；不与Codex共享客户端凭据 | PROPOSED |
| n8n内部工作流 | Execute Sub-workflow及callerPolicy/callerIds限制，不经外部Webhook | PROPOSED |

禁止将一个全局Header Auth密钥共享给所有调用方。禁止复用其他Task凭据。

## 5. 未完成的真实认证验收

- 未注册动态OAuth客户端。
- 未发起用户登录/同意授权。
- 未获取或保存access_token、refresh_token。
- 未对Webhook真实HTTP URL进行无令牌、错误令牌、有效令牌三组测试。
- 未激活主工作流。
- 当前未发布Webhook的资源级protected-resource metadata无法通过真实触发端点完成端到端验证。
- 因此真实外部HTTP认证仍为UNVERIFIED。

下一步需要先决定正式生产Webhook启用时机，并完成目标调用方浏览器授权与Token安全存储。用户需在授权页面亲自同意，不在聊天中提供密码或Token。

## 6. 保护边界

- 主工作流继续active=false。
- CAS测试工作流继续active=false。
- 不修改V1.0冻结基线。
- 不读取或修改现有Header Auth密钥。
- 不复用JT Dispatch Webhook Auth V01或其他Task凭据。
- 不触碰其他Task的工作流、表、凭据。
- 不写入Mac Remote权限配置。
- 不触发GitHub/Mac正式归档。

## 7. 下一阶段优先级

1. 确认生产Webhook发布策略：建议先创建独立生产入口/隔离版本，避免在验证前发布现有草案。
2. 通过OAuth动态注册创建独立Codex及Mac public clients，使用PKCE S256。
3. 通过n8n登录与人工consent获取token，token只保存于各自设备安全存储，不在聊天中暴露。
4. 对每个调用方执行无Bearer、无效Bearer、有效Bearer及无workflow execute权限测试。
5. 完成后再设计锁续租/fencing token和异常恢复。
6. 然后实现人工审批与GitHub/Mac双端归档。

## 8. 新聊天接管指令

继续GLOBAL-HANDOFF-OPS-001（全领域专家）。先读取R07及阶段记录06、PROJECT_REGISTRY、GLOBAL_STANDARDS、R06和阶段记录05。核验主工作流ZpjCnYQYggXOwTAb当前节点配置options.oauthClient=bearer，保持active=false。CAS测试工作流hVnKqzWLXNQKlBLQ保持active=false。OAuth元数据已公开验证支持Authorization Code + PKCE、S256及DCR，但未注册客户端、未授权用户、未获得token、未对实际Webhook做HTTP测试。先制定独立生产入口和用户同意流程，再验证Codex/Mac身份；不复用其他Task凭据，不发布现有草案。
