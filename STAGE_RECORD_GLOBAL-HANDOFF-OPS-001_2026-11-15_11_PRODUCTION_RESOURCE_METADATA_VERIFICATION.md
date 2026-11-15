# GLOBAL-HANDOFF-OPS-001｜阶段记录11：Production Resource Metadata 验证

- Task ID：GLOBAL-HANDOFF-OPS-001
- Project：全领域专家
- 日期：2026-11-15（Mac本地时间约20:21–20:23，UTC请求时间12:21–12:22）
- n8n workflow：Mw6cEY362TkIzylH
- Published version：770a4576-eaec-4140-9e3f-eca0323e4f74
- 最终状态：active=false；activeVersionId=null

## 1. 用户授权范围

用户明确授权临时发布该工作流，唯一目的为读取Production URL及OAuth Resource Metadata。用户明确禁止：
- OAuth客户端注册
- OAuth登录
- 获取/交换Token

要求验证后立即取消发布，并回读active=false。

## 2. 发布前检查（VERIFIED）

通过n8n连接器重新读取完整workflow：
- active=false
- activeVersionId=null
- versionId=770a4576-eaec-4140-9e3f-eca0323e4f74
- MCP Trigger v2.1
- authentication=n8nOAuth2
- requireExecuteAccess=true
- includeUserInOutput=false
- path=global-handoff-codex-mcp-probe-v1
- 仅连接一个工具handoff_mcp_health_check
- 工具输入schema为空对象且additionalProperties=false
- 工具代码只返回固定探针信息，不执行写入
- 主事件Webhook和CAS工作流未操作

n8n project preferences读取：hasPreferences=false。

## 3. 临时发布（VERIFIED）

调用publish_workflow：
- workflowId=Mw6cEY362TkIzylH
- versionId=770a4576-eaec-4140-9e3f-eca0323e4f74
- 返回success=true
- activeVersionId=770a4576-eaec-4140-9e3f-eca0323e4f74

仅发布该只读探针，没有发布其他工作流。

## 4. Production MCP endpoint HTTP验证（VERIFIED）

Production endpoint：
https://jitaji.app.n8n.cloud/mcp/global-handoff-codex-mcp-probe-v1

说明：路径由已截图确认的Test URL路径和n8n官方Test/Production URL规则推导；随后通过该地址实际HTTP请求验证，不再只是推测。

向endpoint发送不带Authorization的MCP initialize POST，收到：
- HTTP/2 401
- WWW-Authenticate: Bearer realm="n8n MCP Server"
- resource_metadata=https://jitaji.app.n8n.cloud/.well-known/oauth-protected-resource/mcp/global-handoff-codex-mcp-probe-v1

此401为预期认证挑战。没有携带token。

## 5. Production Protected Resource Metadata（VERIFIED）

GET WWW-Authenticate中给出的精确resource_metadata URL，收到：
- HTTP/2 200
- Content-Type: application/json
- JSON：
{
  "resource": "https://jitaji.app.n8n.cloud/mcp/global-handoff-codex-mcp-probe-v1",
  "bearer_methods_supported": ["header"],
  "authorization_servers": ["https://jitaji.app.n8n.cloud"]
}

关键结论：
- workflow-specific protected-resource metadata现在可正常解析，不再返回404。
- metadata.resource与实际Production MCP endpoint完全一致。
- resource identifier不是实例级 /mcp-server/http。
- authorization server为当前n8n Cloud实例。
- metadata未声明scopes_supported；不能推断或宣称已完成scope级授权限制。

## 6. 立即取消发布与回读（VERIFIED）

调用unpublish_workflow：
- success=true
- workflowId=Mw6cEY362TkIzylH

随后通过get_workflow_details(full)回读：
- active=false
- activeVersionId=null
- draft version仍为770a4576-eaec-4140-9e3f-eca0323e4f74
- 节点仍只有MCP Trigger和handoff_mcp_health_check
- 无workflow execution记录返回

因此已按用户授权范围完成临时发布、读取metadata、立即取消发布；探针当前不对Production MCP请求保持激活。

## 7. 本轮未执行事项

- 未注册OAuth客户端/DCR。
- 未访问授权登录页。
- 未进行OAuth consent。
- 未向token endpoint请求或交换token。
- 未保存Token/Secret。
- 未调用MCP工具health_check（仅验证HTTP挑战及resource metadata）。
- 未连接Codex Desktop。
- 未发布主事件Webhook或CAS工作流。
- 未修改其他Task或生产数据。

## 8. 证据状态与结论

VERIFIED：
1. 用户明确授权限定范围内的临时发布。
2. 发布前节点结构及只读工具核验。
3. 探针临时发布成功。
4. Production endpoint返回401 Bearer挑战。
5. challenge指向的workflow-specific protected-resource metadata返回200。
6. metadata.resource与Production endpoint精确一致。
7. 探针已取消发布，回读active=false、activeVersionId=null。
8. 无execution记录。

UNVERIFIED：
- OAuth authorization/token阶段是否正确传递resource参数。
- token audience是否绑定到该Production endpoint。
- DCR/CIMD是否与Codex Desktop兼容。
- Codex Desktop授权、工具发现及health check调用。
- requireExecuteAccess对当前调用用户的实际执行效果。
- scopes/权限能否严格限制为单Task。

INFERRED：
- 阶段09 Test URL resource metadata 404的直接原因，很可能是Test listener注册行为/未发布状态；Production发布后该resource metadata正常出现，支持该解释，但未从n8n内部日志确认根因。

结论：
Production resource discovery已通过；OAuth端到端及Task级授权隔离仍未通过验收。下一步可以进入只读的OAuth metadata与Codex Desktop client compatibility设计，但在resource/audience和实际授权边界完成确认前，不得注册客户端或登录。

## 9. 安全与恢复

- 探针当前active=false，activeVersionId=null。
- 主事件Webhook ZpjCnYQYggXOwTAb保持不动。
- CAS工作流hVnKqzWLXNQKlBLQ保持不动。
- 所有OAuth token/client secret均未创建或保存。
- 保留workflow draft version 770a4576-eaec-4140-9e3f-eca0323e4f74。
- 不删除历史阶段记录。

## 接管指令

继续GLOBAL-HANDOFF-OPS-001。先读R12和阶段记录11。生产MCP endpoint为 https://jitaji.app.n8n.cloud/mcp/global-handoff-codex-mcp-probe-v1；其HTTP 401 Bearer challenge指向workflow-specific metadata URL，该metadata返回200且resource与endpoint完全一致。探针已经取消发布，active=false、activeVersionId=null。用户授权只涵盖临时发布和读取Production Resource Metadata，明确禁止OAuth客户端注册、OAuth登录和获取Token。下一步应只读研究Codex Desktop OAuth DCR/CIMD与n8n metadata/resource参数的兼容性，明确token audience验证机制；不得擅自继续注册或授权。
