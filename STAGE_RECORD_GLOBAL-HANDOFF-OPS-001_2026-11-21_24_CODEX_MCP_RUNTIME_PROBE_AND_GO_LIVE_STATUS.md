# GLOBAL-HANDOFF-OPS-001｜阶段记录24：Codex MCP运行探测与可用状态

- 日期：2026-11-21
- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属Project：全领域专家
- 原对话标题：GPT在Github备份

## 1. 本阶段目标
继续验证Codex CLI能否实际通过已配置的GitHub MCP读取私有仓库，并判断当前显式归档MVP是否已可用。

## 2. 本轮现场证据
VERIFIED：
- Mac Remote连接的设备为MacBook-Pro.local。
- Codex CLI版本为0.167.0。
- `codex mcp list`显示名为github的MCP配置已enabled，transport为streamable_http，URL为https://api.githubcopilot.com/mcp/，Bearer Token环境变量名为GITHUB_PAT_TOKEN。未读取或输出凭据值。
- `codex mcp get github`返回相同配置，证明配置条目存在。
- Codex exec只读探测启动后输出thread.started与turn.started，但没有得到GitHub MCP工具调用结果、仓库元数据或README内容。
- 本轮结束时主动停止了两个由本轮启动的只读Codex测试进程；没有对仓库或文件进行写入。

UNVERIFIED：
- Codex CLI运行时是否成功继承并使用有效GitHub凭据。
- Codex是否能通过GitHub MCP读取目标私有仓库。
- Codex通过GitHub MCP写入与回读。
- 本轮无法从当前输出判断停滞原因，不将其推断为认证失败或服务器故障。

## 3. 当前MVP可用性
当前显式归档MVP不依赖Codex MCP：
- ChatGPT GitHub工具已验证私有仓库读取、写入及回读。
- Mac Remote已验证Task文件写入及回读。
- R22操作卡、阶段归档文件、快照及索引已同步到GitHub与Mac并回读。
- 用户在支持相应工具的聊天中明确触发归档时，可以按操作卡执行双端归档。
因此，Codex MCP未通过不阻塞当前显式归档MVP使用。

## 4. 新聊天接管验收
尚未执行。真正的新聊天必须由用户在「全领域专家」Project中创建，并在新聊天里动态读取GitHub注册表及最新快照/阶段记录。当前聊天不能冒充新聊天验收。

## 5. 本地资源与安全
- 本地Codex工作目录仍未建立工程文件；本阶段没有改动其Git状态。
- 不修改Codex配置、不创建/撤销Token、不读取秘密值。
- 不修改个人n8n及既有工作流。
- 不删除或覆盖任何历史快照、阶段记录和测试分支。
- Mac Remote本月用量在本阶段执行期间提示达到99%；后续应优先减少本地重复读取，仅进行必要的最终验收。

## 6. 当前结论
显式归档MVP：可用（VERIFIED，限已验证的当前聊天工具环境）。
Codex GitHub MCP：配置存在，但运行时读取未获结果（UNVERIFIED）。
新聊天动态接管：待真正新聊天测试（UNVERIFIED）。
全聊天后台自动监听：不支持，不属于MVP承诺。

## 7. 下一步
1. 用户在全领域专家Project中开启真正新聊天，使用`GLOBAL-HANDOFF-OPS-001_NEW_CHAT_QUICKSTART.md`执行动态接管验收。
2. 如需继续Codex MCP验证，先在本机Codex交互界面确认GitHub MCP工具是否可见及是否出现认证/授权提示，再做只读仓库读取；不要反复运行无输出的非交互进程。
3. 新聊天验收通过后，记录实际证据并更新最终MVP验收状态。
