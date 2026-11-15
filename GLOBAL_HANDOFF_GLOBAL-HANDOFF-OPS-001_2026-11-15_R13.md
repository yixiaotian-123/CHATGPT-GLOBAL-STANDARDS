# GLOBAL-HANDOFF-OPS-001｜交接快照 R13

- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属ChatGPT Project：全领域专家
- 任务名称：全局交接中枢运行能力审计与闭环完善
- 日期：2026-11-15
- 本轮原始需求：用户确认Codex主要使用方式为Codex桌面应用，要求继续独立OAuth客户端设计与实施。
- 权威仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（main）
- 前序快照：R08（保留）
- 前序阶段记录：07_R07_R08_INDEX_RECONCILIATION（保留）
- 最新阶段记录：STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-15_11_PRODUCTION_RESOURCE_METADATA_VERIFICATION.md
- n8n Project：53MDS163k59LUR9V（个人项目）
- Task Folder：wYZdXjbmC4w2Iomg（GLOBAL-HANDOFF-OPS-001｜全局交接中枢）

## 1. 目标与边界

持续完善交接中枢的认证与调用闭环。Codex Desktop为首个外部MCP调用方；Mac自动化保留独立调用方身份，后续另行接入。当前只做隔离只读探针，不将现有事件Webhook当作MCP端点。

本Task与CHATGPT-GLOBAL-001及其他所有Task保持隔离。不得复用其他Task凭据、令牌、工作流或数据表。

## 2. 继承状态

- V1.0：FROZEN WITH LIMITATIONS。
- V1.5主事件Webhook：Bearer-only配置已VERIFIED，但保持未发布。
- 主事件Webhook Workflow ID：ZpjCnYQYggXOwTAb；versionId：436513a9-33e6-4ab2-8f26-c38f7f5b4fe1；active=false。
- CAS测试Workflow ID：hVnKqzWLXNQKlBLQ；versionId：c00a5be3-846e-4fc4-bdba-c9b3e9d13a2b；active=false。
- 历史CAS执行结果仍为SOURCE_REPORTED，当前未重跑。

## 3. Codex Desktop MCP实施

已在n8n创建一个独立、停用的MCP Server Trigger探针工作流：
- Workflow ID：Mw6cEY362TkIzylH
- 名称：GLOBAL-HANDOFF-OPS-001｜Codex Desktop OAuth MCP Probe V0.1
- Version ID：770a4576-eaec-4140-9e3f-eca0323e4f74
- 所在n8n Project：吉他吉个人项目（ID 53MDS163k59LUR9V）
- 所在Folder：GLOBAL-HANDOFF-OPS-001｜全局交接中枢（ID wYZdXjbmC4w2Iomg）
- active=false；activeVersionId=null。
- Trigger：@n8n/n8n-nodes-langchain.mcpTrigger v2.1。
- Authentication：n8nOAuth2。
- requireExecuteAccess=true。
- trustedSource=n8n-internal。
- includeUserInOutput=false。
- path=global-handoff-codex-mcp-probe-v1。
- 仅暴露一个工具：handoff_mcp_health_check。
- 工具是只读Code Tool，不写数据、不查询其他工作流、不暴露凭据、不连接事件接收Webhook。
- Node schema validation：通过。
- Workflow SDK validation：通过，2 nodes。
- 创建后完整读取工作流详情与版本历史，确认配置已保存且保持停用：VERIFIED。

## 4. 重要技术发现

### n8n官方节点能力

n8n MCP Server Trigger可通过URL向MCP客户端提供工具；支持SSE及Streamable HTTP，不支持stdio。n8n官方文档说明OAuth选项为n8n User Auth (OAuth2)，会要求调用者同意使用其n8n账户；可以要求工作流执行权限。MCP Trigger不是普通Webhook，二者不能混用。

### Codex Desktop接入形态

OpenAI官方Codex Desktop文档确认可通过原生Settings → MCP servers → Add server添加Streamable HTTP MCP服务器，并支持OAuth/DCR/CIMD。Codex Desktop、CLI及IDE扩展共享Codex主机MCP配置。首选Codex Desktop原生设置，不为单个远程MCP连接先开发portable plugin package。若后续需要分发MCP+Skill组合，再单独评估插件包。

OAuth回调地址必须按Codex桌面端实际显示值配置；不得猜测固定端口或将client secret放入插件包、GitHub或交接文件。

### OAuth兼容性未完成

阶段记录06曾实际读取n8n OAuth authorization server metadata，确认Authorization Code、Refresh Token、DCR、PKCE S256及none/client_secret_post/client_secret_basic等信息。该旧记录不包含当前OpenAI插件认证要求的所有验证证据。尤其尚未独立确认：
- MCP端的protected-resource metadata与WWW-Authenticate挑战。
- OAuth resource参数是否在授权和token请求中完整透传。
- token audience是否绑定到该MCP资源。
- RFC 9207 issuer response支持状态。
- Codex Desktop插件DCR及PKCE端到端兼容。
因此，OAuth/MCP兼容性仍UNVERIFIED，不得宣称已通过。

## 5. 证据状态

VERIFIED：
- n8n探针工作流创建成功。
- 工作流配置回读成功。
- 工作流保持active=false。
- 节点及工作流结构验证通过。
- 探针未连接生产事件接收流程。

UNVERIFIED：
- MCP Trigger节点面板显示的Test/Production URL。
- OAuth protected-resource discovery、WWW-Authenticate、resource/audience与issuer兼容性。
- DCR/CIMD真实协商与Codex Desktop OAuth授权。
- Codex Desktop工具发现与只读调用。
- 无token/错误token/有效token/无执行权限四组真实HTTP测试。
- Mac独立客户端OAuth接入。

BLOCKED：
- 因工作流尚未发布，生产MCP URL未注册；未进行外部客户端连接。

## 6. 安全保护

- 不激活、不发布探针工作流，直到用户明确批准端到端测试窗口。
- 不发布主事件Webhook或CAS测试工作流。
- 不在聊天、GitHub、插件manifest、n8n Code节点或日志中保存Token/Secret。
- 不将n8n owner/admin凭据嵌入OAuth client。
- 不开放实例级全局MCP工具目录给Codex；只连接Task专属探针。
- 保留生产事件接收Webhook独立，不在只读探针暴露。
- 不修改其他Task工作流、数据表、凭据、目录或Git状态。

## 7. 下一阶段优先级

1. 通过n8n Remote/UI只读读取探针节点面板的Test URL/Production URL，记录精确endpoint，不猜测路径。
2. 逐项核验n8n OAuth/MCP兼容性：protected-resource metadata、WWW-Authenticate、resource/audience、PKCE S256、DCR/CIMD、issuer及callback。
3. 优先使用Codex Desktop原生Settings → MCP servers → Add server → Streamable HTTP；不为单一远程MCP连接先开发portable plugin。
4. 用户确认后短时激活仅此只读探针，完成Codex Desktop OAuth授权、工具发现和只读调用测试。
5. 测试无token、错误token、有效token、权限不足。
6. 通过后停用探针，形成验收记录。
7. 再设计提交事件工具；写入能力须人工确认、Task ID allowlist、幂等与审批。
8. Mac调用方另行创建独立客户端身份，不复用Codex客户端。
9. 主事件Webhook仅在独立生产入口和全套安全验收完成后单独申请发布批准。

## 8. 文件与版本保护

- GitHub权威仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS，main。
- Mac本地Task目录：/Users/jitaji/Desktop/HQ/00_全局交接中枢/任务档案/GLOBAL-HANDOFF-OPS-001/
- 保留R01–R08和阶段记录01–07。
- 不执行本地Git清理或提交。
- 不修改GLOBAL_STANDARDS冻结规范。
- 不修改其他Task资料。

## 9. 新聊天接管指令

继续GLOBAL-HANDOFF-OPS-001（全领域专家）。先读取GLOBAL_STANDARDS.md、PROJECT_REGISTRY.md、README.md、CHANGELOG.md，再读取R10和阶段记录08。n8n Codex Desktop探针Workflow ID Mw6cEY362TkIzylH，versionId 770a4576-eaec-4140-9e3f-eca0323e4f74，active=false；主事件Webhook ZpjCnYQYggXOwTAb和CAS工作流hVnKqzWLXNQKlBLQ均保持停用。优先使用Codex Desktop原生Settings → MCP servers → Add server → Streamable HTTP。先只读读取准确MCP URL与OAuth metadata，验证protected-resource、resource/audience、DCR、PKCE及issuer兼容性。未获得用户批准不得激活探针；不复用其他Task凭据，不暴露全局MCP工作流，不连接生产写入工具。


## 阶段09补充：OAuth资源元数据实测（2026-11-14）

- Test URL：`https://jitaji.app.n8n.cloud/mcp-test/global-handoff-codex-mcp-probe-v1`（用户截图确认）。
- 用户报告已启动Test Event监听（SOURCE_REPORTED）。
- 从授权Mac发起不带凭据的MCP initialize请求，返回HTTP 401及Bearer挑战；挑战指向workflow-path protected-resource metadata。
- 精确GET该metadata地址返回HTTP 404 `Unknown protected resource`。
- 根级 `/.well-known/oauth-protected-resource` 返回HTTP 200，但resource为实例级 `/mcp-server/http`，scopes包含workflow、credential、project、dataTable等多项实例能力。
- 根级 `/.well-known/oauth-authorization-server` 返回HTTP 200，支持Authorization Code、Refresh Token、PKCE S256及DCR registration endpoint。
- n8n官方MCP Server Trigger文档说明n8n User Auth (OAuth2)自节点v2起可用；调用者需同意使用其n8n账户，可选Require Workflow Execute Permission控制调用者是否需拥有该工作流执行权限。官方文档不保证当前workflow-path metadata异常已被解决。
- 因resource metadata URL 404且根级resource指向实例级MCP，不继续DCR注册、OAuth授权或Token交换。Task级resource/audience和最小权限边界未验证。
- 工作流仍active=false，activeVersionId=null；没有发布、修改生产Webhook或CAS工作流。


## 阶段11补充：Production Resource Metadata验证（2026-11-15）

用户明确授权临时发布唯一只读探针，仅读取Production URL和OAuth Resource Metadata，禁止DCR、OAuth登录和获取Token。发布前重新核验工作流：active=false、activeVersionId=null；版本770a4576-eaec-4140-9e3f-eca0323e4f74；仅含MCP Trigger和handoff_mcp_health_check只读工具。临时发布成功，随后从Mac向Production endpoint `https://jitaji.app.n8n.cloud/mcp/global-handoff-codex-mcp-probe-v1` 发起无凭据MCP initialize，返回HTTP 401 Bearer challenge，resource_metadata指向workflow-specific URL。GET该metadata返回HTTP 200：resource与Production endpoint完全一致；bearer_methods_supported=["header"]；authorization_servers=["https://jitaji.app.n8n.cloud"]。未返回scopes_supported，不能推断scope级隔离已完成。随后立即unpublish成功，n8n回读active=false、activeVersionId=null，节点配置未变。未注册客户端、未OAuth登录、未获取Token、未连接Codex Desktop。Production resource discovery通过；OAuth audience及Task级授权边界仍UNVERIFIED。详见阶段记录11。


## 阶段12补充：OAuth Client Compatibility Review（2026-11-15）

OpenAI官方认证文档确认Codex与ChatGPT共用MCP OAuth契约：MCP resource metadata的resource值必须原样通过authorization与token请求，并由授权服务器绑定至access token audience；资源服务器逐请求验证iss、aud、exp和scopes；要求Authorization Code + PKCE S256。OpenAI支持DCR、CIMD和预注册客户端。n8n现场授权服务器metadata重新读取确认registration_endpoint存在、PKCE S256、authorization_response_iss_parameter_supported=true、token auth methods none/client_secret_post/client_secret_basic；未声明client_id_metadata_document_supported，因此不假设CIMD已启用。scope词汇表包含广泛实例权限，但这不等于本客户端实际授予所有scope。下一阶段先检查n8n项目角色/套餐和专用非管理员身份的最小权限能力；不得用owner/admin作为长期Codex身份。DCR、OAuth登录和Token获取仍需单独授权。详见阶段记录12。
