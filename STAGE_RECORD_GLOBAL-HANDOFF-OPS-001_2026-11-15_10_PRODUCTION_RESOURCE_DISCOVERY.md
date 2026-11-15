# GLOBAL-HANDOFF-OPS-001｜阶段记录10：Production MCP Resource Discovery

- Task ID：GLOBAL-HANDOFF-OPS-001
- Project：全领域专家
- 日期：2026-11-15
- 当前工作流：Mw6cEY362TkIzylH
- 当前Draft version：770a4576-eaec-4140-9e3f-eca0323e4f74
- 当前状态：active=false；activeVersionId=null

## 1. 本阶段只读现场核验

通过n8n工作流详情重新读取探针，确认：
- MCP Server Trigger：@n8n/n8n-nodes-langchain.mcpTrigger v2.1
- authentication=n8nOAuth2
- requireExecuteAccess=true
- includeUserInOutput=false
- path=global-handoff-codex-mcp-probe-v1
- 仅连接一个工具handoff_mcp_health_check
- 工具代码只返回Task身份、read_only状态和固定说明，不写入数据
- 工作流仍未发布、未激活。

Mac现场截图确认n8n Overview列表中该探针仍存在，且未显示Published标识。截图读取发生于2026-11-15（Mac本地约08:01）。

## 2. 官方文档核验

n8n官方MCP Server Trigger文档：
https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-langchain.mcptrigger

文档明确：
- Test URL：在工作流未激活时，点击Listen for Test Event或Execute workflow后注册。
- Production URL：发布工作流时注册。
- n8n User Auth (OAuth2)从节点v2起可用；调用者同意使用n8n账户。
- Require Workflow Execute Permission控制调用者是否必须有权执行该工作流。

n8n官方Instance-level MCP文档：
https://docs.n8n.io/connect/connect-to-n8n-mcp-server

文档明确：
- Instance-level MCP与单工作流MCP Server Trigger是不同机制。
- Instance-level MCP的所有连接客户端共享已启用工作流集合，不能按单个MCP客户端分别限制工作流集合。
- 因此本Task继续保留独立MCP Server Trigger，不迁移至Instance-level MCP。

OpenAI OAuth/MCP官方认证要求：
https://developers.openai.com/plugins/build/auth

其要求Resource Server发布protected-resource metadata，并对token的issuer、audience、expiration、scopes进行验证。不能把n8n实例级metadata当作当前工作流专属resource。

## 3. 同类故障研究（社区证据，非官方承诺）

n8n社区2026-10-16讨论：
https://community.n8n.io/t/n8n-cloud-mcp-trigger-oauth-fails-with-invalid-target-when-connecting-to-chatgpt/321964

同类案例中：
- n8n Cloud MCP Trigger OAuth。
- Test/Production resource metadata 404。
- 工作流保存但未激活。
- 社区答复指出OAuth resolver需要已注册的production webhook和active published version；建议发布工作流后使用精确Production URL，并验证对应路径的protected-resource metadata。
- 该答复属于社区支持，不是官方文档承诺或本账户已验证事实。

## 4. 对阶段09结论的修正

阶段09已验证的事实保持不变：
- Test URL无凭据MCP initialize返回401 Bearer challenge。
- challenge中workflow-path resource metadata URL返回404 Unknown protected resource。
- 根级protected-resource metadata指向实例级/mcp-server/http。

修正此前“OAuth架构可能不兼容”的推断：
- 现在更可能是测试端点/未发布状态造成workflow-level OAuth resource metadata尚未注册。
- 尚未验证生产endpoint的metadata行为。
- 因此不能据此判定workflow-level OAuth不兼容，也不能判定Task-level audience已通过。

## 5. 安全与决策

建议的下一项真实测试：
1. 仅发布当前隔离探针工作流Mw6cEY362TkIzylH。
2. 确认只开放handoff_mcp_health_check一个只读工具。
3. 使用节点面板精确读取Production URL，不猜测URL。
4. 访问该生产URL，读取WWW-Authenticate challenge。
5. 访问challenge指向的精确protected-resource metadata URL，检查resource是否与Production URL一致。
6. 若resource metadata与audience边界正确，再继续Codex Desktop OAuth授权、工具发现与health check。
7. 测试完成后立即unpublish，回读active=false。

当前没有执行发布或激活。用户此前要求探针保持未发布，R10安全规则要求用户明确批准端到端测试窗口。用户本轮仅要求“执行下一步”，尚未明确批准将生产URL临时公开，因此发布动作等待明确批准。

## 6. 当前证据状态

VERIFIED：
- 现有探针工作流参数和只读工具结构回读。
- 工作流仍active=false、activeVersionId=null。
- n8n官方文档确认Test/Production URL注册条件。
- n8n官方文档确认Instance-level MCP不能按客户端分别限制已开放工作流集合。
- 官方OpenAI OAuth文档要求resource metadata与audience校验。

SOURCE_REPORTED：
- 之前用户曾启动测试监听。

INFERRED：
- workflow-path metadata 404最可能与使用Test URL及工作流未发布有关。
- 生产URL发布后可能解决资源元数据404，但尚未实测。

UNVERIFIED：
- 当前生产URL精确值。
- 生产URL对应protected-resource metadata。
- token audience是否与Production URL一致。
- Codex Desktop OAuth/DCR/PKCE端到端连接。
- health check真实调用成功。

## 7. 保护规则

- 未获用户明确批准，不发布/激活探针。
- 不启用Instance-level MCP。
- 不注册OAuth客户端，不交换或保存Token。
- 不修改主事件Webhook ZpjCnYQYggXOwTAb、CAS工作流hVnKqzWLXNQKlBLQ。
- 不修改其他Task或任何生产数据。

## 接管指令

继续GLOBAL-HANDOFF-OPS-001。下一步仅需用户明确批准：临时发布唯一隔离的只读MCP探针，以读取Production URL及其OAuth resource metadata。获批后仅发布Mw6cEY362TkIzylH；验证生产resource metadata和audience；完成后立即unpublish并回读active=false。若metadata/audience仍异常，停止OAuth，不做DCR或Codex登录。
