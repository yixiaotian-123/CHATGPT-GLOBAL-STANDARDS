# GLOBAL-HANDOFF-OPS-001｜阶段记录28：历史归档恢复与运行门禁复核

- 日期：2026-11-23
- Task ID：GLOBAL-HANDOFF-OPS-001
- Project：全领域专家
- 任务名称：全局交接中枢运行能力审计与闭环完善
- 前序快照：R26
- 前序阶段：Stage27
- 本阶段目标：一次性修复可安全修复的Mac历史镜像缺件、保留并区分Stage19/20版本差异、复核Codex GitHub MCP运行门禁，减少无效阶段拆分。

## 1. 总结

本阶段历史镜像恢复完成，差异文件得到保护，Mac与GitHub版本一致性完成核验。

整体状态：**历史归档修复 VERIFIED；Codex MCP写入门禁仍 BLOCKED；显式双端归档MVP可用。**

## 2. 九份缺失历史文件恢复

从GitHub main读取原文后，恢复到Mac Task专属目录，未改写内容：

| 文件 | 位置 | Git Blob SHA |
|---|---|---|
| R10 | 快照/ | b3dfff686795df639f7a7c887a525dbc2caa071d |
| R11 | 快照/ | 1c36264ec8397ed8648bf60b18c41323f59b08eb |
| Stage09 | 阶段记录/ | 245a9fafe54a0e05b58b140abff89f180163243f |
| Stage10 | 阶段记录/ | ddf548c75fe56b6cb0a547d63ad5ac3dbde5033d |
| R14 | 快照/ | 60f26673d043ce4620a5931f518dc271cead21c4 |
| Stage13 | 阶段记录/ | 2eff22e4c6713bd24293befdf9a1a87fb0462ef5 |
| R18 | 快照/ | 1b363168bd43058df85042611cd26202a6548884 |
| Stage17 | 阶段记录/ | 3dbe0a8846b716a7e5cd482d666aa861c2117fbc |
| Stage06 fresh-chat acceptance | 阶段记录/ | 74ba46e12c330c43d3fcc69cbe03b208cc0f55b7 |

Mac端重新计算的Git Blob SHA与GitHub逐份完全一致：**9/9 VERIFIED**。

## 3. Stage19/20差异处理

已直接读取Mac原件并计算本地Blob SHA，同时读取GitHub main权威版本：

| 文件 | Mac原件 | GitHub main版本 | 处理 |
|---|---|---|---|
| Stage19 | 27行，Blob a80367297c0a8992542338cb07b8e3cc483b028b | 83行，Blob 3b9b0756f6650e87d7548b572b7743744037d9c3 | 新增权威副本 |
| Stage20 | 34行，Blob ed838ef5679f52df236061b4a4c6bbf4851b1ef1 | 49行，Blob 0e7659edf58fc59bd9e5f791a73643273edf447a | 新增权威副本 |

新增文件：
- `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-20_19_GITHUB_CONNECTOR_WRITE_AND_CODEX_MCP_BLOCKER_GITHUB_MAIN_CANONICAL_2026-11-23.md`
- `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-20_20_CODEX_PROCESS_ENV_AND_READONLY_MCP_PROBE_GITHUB_MAIN_CANONICAL_2026-11-23.md`

两份副本分别与GitHub Blob SHA完全一致。Mac原件没有覆盖、删除或改名。后续引用必须明确标注LOCAL_ORIGINAL或GITHUB_MAIN_CANONICAL，不得混用。

## 4. Codex GitHub MCP运行环境复核

现场只读观察：

- Codex CLI版本：0.167.0。
- `codex mcp list`显示github server enabled。
- Transport：streamable_http。
- Endpoint：`https://api.githubcopilot.com/mcp/`。
- 凭据变量名：`GITHUB_PAT_TOKEN`；未读取、输出或写入凭据值。
- `codex mcp get github`确认配置条目存在。
- macOS LaunchAgent可读取到该变量存在；Remote Shell自身环境没有继承该变量。
- Codex CLI帮助中提供read-only sandbox和approval选项；未使用危险绕过审批或关闭sandbox选项。

本轮尝试从Remote Shell启动Codex只读MCP读取时，CLI停留在“Reading additional input from stdin...”且未产生工具调用结果，随后中断。另一次尝试被客户端安全检查阻止，未到达设备执行。

此前Codex会话中的精确写入错误仍是：
`MCP tool call requires approval, but approval policy is never`

本阶段没有改变全局审批策略，没有输出凭据，没有调用任何写入型Codex MCP工具。

因此：
- github MCP配置：VERIFIED。
- LaunchAgent凭据变量存在：VERIFIED（只验证存在性）。
- Remote Shell变量未继承：VERIFIED。
- 本阶段Codex CLI通过github MCP只读：UNVERIFIED。
- Codex github MCP写入：BLOCKED / UNVERIFIED。
- ChatGPT GitHub连接器写入与Mac Remote镜像：仍为已验证可用的独立路径。

不允许用ChatGPT GitHub Connector代替Codex MCP验收，也不允许用危险绕过审批方式制造“通过”结果。

## 5. 当前可用架构与真实边界

**可用MVP：**
1. ChatGPT按Task ID识别当前任务；
2. 读取GitHub main权威资料；
3. 显式创建快照、阶段记录、完整接管包；
4. GitHub写入并回读；
5. Mac Remote镜像写入并回读；
6. 计算Git Blob SHA核验；
7. 更新注册表和本地导航索引。

**非当前能力：**
- Codex MCP写入尚未验收；
- Project Sources部署尚未验收；
- 不能后台监听全部聊天或自动保存所有对话；
- 不能将GitHub main的存在等同于ChatGPT Project Sources已部署。

## 6. 未完成事项与真实阻塞

1. Codex MCP写入：受审批策略/执行环境阻塞；不得擅自修改全局安全策略。
2. 真正隔离的新聊天动态接管：仍需用户在Project中开启新聊天验证；当前聊天不冒充独立新聊天。
3. README/CHANGELOG旧历史重复章节仍存在；当前已追加权威指针，但没有做大规模历史重写。
4. README_运行说明.md仍需单独审查早期版本描述，避免误删有历史价值的记录。
5. Project Sources部署仍为UNVERIFIED。
6. 全账号后台监听仍不属于已实现能力。

## 7. 保护边界

- 保留R01—R27、Stage01—Stage28。
- 保留Stage19/20 Mac原件及新增GitHub权威副本。
- 保留Codex MCP候选测试分支和ChatGPT Connector测试分支，不合并、不删除。
- 不修改GLOBAL_STANDARDS.md冻结规范。
- 不修改其他Task、n8n个人实例、生产数据。
- 不执行git clean/reset/force push。
- 不读取、输出或记录Token/PAT/密码/Cookie/API Key/.env。
- 不改变Codex全局approval policy或sandbox配置。

## 8. 下一阶段的完成策略

不再把每个普通动作拆成单独等待用户确认的步骤。下一阶段应将可独立执行的验收、归档和资料核对合并处理；只在权限提升、凭据轮换、不可逆操作或需要用户在新聊天界面操作时暂停。

优先：
1. 在Codex Desktop交互界面确认github MCP是否实际暴露可用工具，以及审批提示的来源；不改变安全策略。
2. 若可通过正常授权机制完成受控写入，则在新的隔离分支完成写入、回读和来源核验；若不能，明确记录平台门禁，不反复重试。
3. 完成README/CHANGELOG/运行说明的一次性历史索引审计，保留历史记录并新增清晰的唯一权威入口。
4. 独立完成Project Sources部署核对。
5. 最后做一次完整MVP验收及新聊天接管说明。

## 9. 新聊天接管指令

在「全领域专家」Project继续Task ID GLOBAL-HANDOFF-OPS-001。先读取GLOBAL_STANDARDS.md、PROJECT_REGISTRY.md、README.md、CHANGELOG.md，再动态读取R27、Stage28和R27完整接管包。Mac历史缺失九份文件已从GitHub恢复并9/9 Blob SHA验证；Stage19/20本地原件保留，GitHub canonical副本另存，勿覆盖。当前显式GitHub+Mac归档MVP可用。Codex MCP配置存在，但写入仍BLOCKED/UNVERIFIED；不要危险绕过审批、不要修改全局策略。继续按本记录完成一次性索引清理、Sources核对和最终验收。
