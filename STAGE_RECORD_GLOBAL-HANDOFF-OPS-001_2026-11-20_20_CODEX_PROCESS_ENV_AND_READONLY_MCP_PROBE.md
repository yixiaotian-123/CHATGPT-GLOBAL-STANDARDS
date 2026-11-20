# GLOBAL-HANDOFF-OPS-001｜阶段记录20：Codex进程环境与只读MCP探测

- 日期：2026-11-20
- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属Project：全领域专家
- 关联阶段：阶段记录19

## 1. 新增现场证据

VERIFIED（Mac现场进程环境检查）：
- Codex CLI版本：0.167.0。
- Codex GitHub MCP配置存在且enabled，URL为https://api.githubcopilot.com/mcp/。
- MCP配置引用环境变量GITHUB_PAT_TOKEN。
- macOS LaunchAgent中该变量存在。
- 使用ps对Codex相关进程仅检查环境变量名是否存在，不读取或输出值；Codex主进程、Codex CLI子进程及相关renderer进程均观察到GITHUB_PAT_TOKEN存在。
- 因此修正阶段记录19的判断：Codex Desktop主进程继承凭据变量这一点现已OBSERVED_ONCE/VERIFIED；Remote Shell缺少变量不代表Codex Desktop缺少变量。

## 2. 只读MCP探测

- 已从Mac Remote启动Codex CLI非交互只读任务，要求仅通过配置的GitHub MCP读取目标私有仓库元数据和README.md。
- 命令使用LaunchAgent中的变量值作为进程环境输入；未打印或输出变量值。
- 任务启动后持续处于运行状态，当前仅返回“Reading additional input from stdin...”，尚未得到Codex最终结果。
- 因此GitHub MCP实际调用成功与否仍UNVERIFIED；不将进程启动等同于工具调用通过。
- 未执行任何GitHub写操作。

## 3. 当前结论

- Codex Desktop应用进程环境变量继承：已观察到存在。
- Codex CLI MCP读取：正在探测，尚无结果。
- Codex Desktop MCP写入：未测试。
- ChatGPT GitHub连接器独立分支写入：阶段记录19已VERIFIED，不能替代Codex MCP验收。

## 4. 安全与保护

- 不读取、不输出、不记录Token值。
- 不撤销、不重置或创建新Token；本阶段只观察进程环境变量名存在性。
- 不修改GitHub main中的业务源文件；仅新增本阶段记录。
- 不修改n8n或其他Task资源。

## 5. 下一阶段

1. 继续检查当前Codex CLI只读任务是否返回最终结果；若挂起，先查明stdin/非交互调用方式，不重复启动多个任务。
2. 只读MCP成功后，再单独评估受控写入测试；必须使用独立分支和新测试文件。
3. 处理疑似暴露风险的旧Token：在用户可控的GitHub安全设置中撤销并重新签发最小权限Token；不在聊天中传递秘密值。
4. 完成Codex Desktop MCP真实写入后，再设计Task白名单自动归档、审批、审计和跨聊天接管。

## 6. 接管边界

阶段记录19中“未能证明Codex Desktop进程实际继承环境变量”的历史描述应保留为当时证据；以本阶段新现场检查为后续判断依据。Codex MCP读取/写入仍不得标记通过，直至收到真实工具调用结果和写后回读证据。