# GLOBAL-HANDOFF-OPS-001｜阶段记录12：OAuth Client Compatibility Review

- Task ID：GLOBAL-HANDOFF-OPS-001
- Project：全领域专家
- 日期：2026-11-15
- Probe workflow：Mw6cEY362TkIzylH
- Probe final state：active=false；activeVersionId=null
- Production resource：https://jitaji.app.n8n.cloud/mcp/global-handoff-codex-mcp-probe-v1

## 1. 官方资料复核（只读）

OpenAI官方认证文档：
https://developers.openai.com/plugins/build/auth

文档说明：
- MCP OAuth认证契约适用于ChatGPT与Codex。
- Client可使用CIMD、DCR、预注册OAuth client及PKCE。
- Resource Server必须发布protected-resource metadata。
- protected metadata中的resource是MCP服务规范资源标识，客户端会将该精确值作为resource参数传给授权请求和token请求。
- Authorization Server应将resource值绑定进access token，通常体现在aud claim。
- Resource Server必须在每次请求验证token issuer、audience、expiration和scopes。
- Authorization Code + PKCE S256是要求。
- DCR由registration_endpoint提供；CIMD需要authorization server metadata显式支持client_id_metadata_document_supported。

OpenAI官方文档还说明CIMD可采用public-client token auth none或private_key_jwt；DCR仍受支持：
https://developers.openai.com/api/docs/mcp

## 2. n8n OAuth Authorization Server Metadata现场复读（VERIFIED）

从授权Mac GET：
https://jitaji.app.n8n.cloud/.well-known/oauth-authorization-server

实际字段：
- issuer=https://jitaji.app.n8n.cloud
- authorization_endpoint=https://jitaji.app.n8n.cloud/mcp-oauth/authorize
- token_endpoint=https://jitaji.app.n8n.cloud/mcp-oauth/token
- registration_endpoint=https://jitaji.app.n8n.cloud/mcp-oauth/register
- revocation_endpoint=https://jitaji.app.n8n.cloud/mcp-oauth/revoke
- jwks_uri=https://jitaji.app.n8n.cloud/rest/.well-known/jwks.json
- response_types_supported=["code"]
- grant_types_supported=["authorization_code","refresh_token"]
- token_endpoint_auth_methods_supported=["none","client_secret_post","client_secret_basic"]
- code_challenge_methods_supported=["S256"]
- authorization_response_iss_parameter_supported=true
- scopes_supported含大量实例级权限类别：workflow、credential、project、user、role、securitySettings、dataTable、execution等。
- metadata没有client_id_metadata_document_supported字段；因此不应假设CIMD已支持/已声明。
- registration_endpoint存在，说明DCR endpoint已公布；但本Task未调用该endpoint。

## 3. 与Production Protected Resource Metadata对照（VERIFIED）

Production protected-resource metadata：
{
  "resource": "https://jitaji.app.n8n.cloud/mcp/global-handoff-codex-mcp-probe-v1",
  "bearer_methods_supported": ["header"],
  "authorization_servers": ["https://jitaji.app.n8n.cloud"]
}

对照结果：
- authorization_servers与issuer完全一致。
- resource是唯一的workflow-specific Production MCP endpoint。
- OAuth authorization server metadata和resource metadata在issuer层面匹配。
- resource在OAuth authorize/token请求中的透传、aud claim写入与Resource Server token验证尚未测试。

## 4. 兼容性判断

VERIFIED：
- Production endpoint的401 Bearer challenge能定位到workflow-specific protected-resource metadata。
- Protected resource metadata返回200且resource精确等于Production MCP endpoint。
- Authorization server metadata公布authorization code、refresh token、DCR registration endpoint、PKCE S256、iss parameter支持。
- token endpoint auth methods公布none、client_secret_post、client_secret_basic。
- 探针已unpublish，active=false、activeVersionId=null。

INFERRED：
- 按公开协议要求，DCR + Authorization Code + PKCE S256是目前最值得优先验证的候选路线。
- 由于metadata没有声明client_id_metadata_document_supported，暂不采用CIMD作为默认路径。
- authorization_response_iss_parameter_supported=true与resource metadata授权服务器issuer一致，为issuer识别提供了正向信号，但仍需验证实际授权响应中的iss行为。

UNVERIFIED：
- DCR注册端点是否接受Codex实际提交的client metadata字段和redirect URI。
- Codex Desktop当前版本使用DCR还是CIMD优先策略及其具体设置流程。
- resource参数是否被n8n授权端点完整保留到token签发。
- access token的aud claim是否等于workflow-specific resource URL。
- n8n MCP Trigger是否对aud/iss/exp及用户workflow execute permission逐请求强制验证。
- n8n实际签发的token scopes是否只包含所需最小权限。
- Codex Desktop实际OAuth授权、工具发现、health check调用。

## 5. 权限隔离风险评估

n8n Authorization Server metadata列出很广的scope词汇表。该列表是服务器支持的scope能力声明，不等于本客户端实际拿到所有scope；不得直接将其误读为已授予权限。

但仅凭workflow-specific resource URL，也不能证明token已被正确audience绑定或用户权限已限制到该Task。

MCP Trigger的requireExecuteAccess=true提供一层工作流执行权限检查；但需要使用非owner/admin的专用测试用户、且该用户只对专用项目/工作流有必要权限，才能真正验证最小权限。当前没有创建用户、修改角色或分享项目。

建议权限设计：
- 不使用n8n owner/admin账号作为Codex长期身份。
- 优先评估专用非管理员n8n用户。
- 该用户只加入GLOBAL-HANDOFF-OPS-001专属项目，不加入其他Task项目。
- 只授予该只读探针所需的workflow execute权限。
- 不授予credentials、workflow edit/publish、project admin等不必要权限。
- 如果当前n8n Cloud套餐/角色模型无法实现上述隔离，则采用独立OAuth代理/独立n8n实例边界，而不是退回Instance-level MCP共享工作流集合。

## 6. 授权边界

用户本次授权只允许临时发布探针并读取Production Resource Metadata。用户明确禁止：
- DCR客户端注册
- OAuth登录/consent
- Token获取或交换

本阶段遵守该限制；没有执行以上操作，也没有保存任何secret/token。

## 7. 下一阶段决策门

进入真实DCR/OAuth测试前，必须先完成：
1. 检查n8n Cloud套餐是否支持项目级成员和自定义角色/最小权限。
2. 若支持，建立或指定一个非管理员测试身份，并仅授权该Task专属项目/工作流执行权限；涉及新增付费用户或账号权限变更须先获得用户确认。
3. 确认Codex Desktop当前版本的MCP server设置入口、OAuth redirect URI及DCR行为；以本机UI显示为准。
4. 设计只允许该resource、短时效token、单一只读工具的验收用例。
5. 另行取得用户明确授权后，才可调用DCR、打开OAuth登录或获取Token。
6. 授权完成后检查token aud、iss、exp、scope；若无法安全读取token claims，使用n8n/IdP日志或验证端点证明，不将token本身写入聊天或文件。

## 8. 接管指令

继续GLOBAL-HANDOFF-OPS-001。当前探针Mw6cEY362TkIzylH保持active=false。Production resource metadata已验证与endpoint精确匹配；n8n authorization metadata支持DCR、PKCE S256、authorization code和refresh token，但未声明CIMD。OpenAI官方OAuth文档要求resource参数在authorize/token请求中透传，并将resource绑定至token aud，MCP server逐请求验证iss/aud/exp/scopes。DCR/OAuth尚未执行，用户之前明确禁止注册、登录和获取Token。下一步先只读检查n8n Cloud项目角色/套餐与Codex Desktop OAuth配置；任何账号权限变更、DCR或OAuth登录均须另行明确授权。
