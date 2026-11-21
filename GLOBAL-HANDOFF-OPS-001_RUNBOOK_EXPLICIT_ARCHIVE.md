# GLOBAL-HANDOFF-OPS-001｜阶段归档操作卡（MVP）

- Task ID：GLOBAL-HANDOFF-OPS-001
- Project：全领域专家
- 版本：1.0
- 架构：ChatGPT GitHub工具 + Mac Remote；Codex为可选工程执行通道；n8n暂停作为依赖。

## 什么时候使用
当你说“保存交接”“阶段归档”“整理本轮进度”“生成新聊天接管包”时，当前聊天执行本卡。不要等待对话满额。

## 操作流程
1. 确认所属Project、Task ID、任务名称、原聊天标题。一个聊天多个Task时分别归档。
2. 从GitHub main读取README.md、GLOBAL_STANDARDS.md、PROJECT_REGISTRY.md、CHANGELOG.md。
3. 从PROJECT_REGISTRY动态确定本Task最新快照和最新阶段记录；读取正文。不要猜路径或版本。
4. 读取Mac本地根索引、Task本地索引和相关现场文件。检查是否有未提交成果；不得清理或覆盖。
5. 形成一份新阶段记录。重要里程碑或需要跨聊天时，另建新快照。文件名必须唯一。
6. GitHub先写入main；写后立即fetch_file回读，检查Task ID、正文、路径和Blob SHA。不得并行更新同一路径。
7. GitHub成功后，Mac Remote将完全相同的正文写入Task专属目录；read_file回读并核对正文。
8. 更新PROJECT_REGISTRY的最新快照/阶段记录指针、版本与日期；更新README索引和CHANGELOG。每项更新后回读。
9. 更新Mac Task索引和根索引；回读验证。记录对应GitHub Blob SHA及同步时间。
10. 输出结果：GitHub Commit SHA、各文件Blob SHA、本地路径、回读结果、未完成事项和新聊天接管指令。

## 失败处理
- GitHub创建/回读失败：标记GITHUB_WRITE_PENDING，不写本地正式镜像。
- GitHub成功但Mac失败：标记LOCAL_MIRROR_PENDING，不宣称双端完成。
- 文件已存在或SHA冲突：停止该文件更新，读取现场并新增版本；不得覆盖。
- Project Sources不可操作：标记PROJECT_SOURCES_NOT_DEPLOYED，不影响GitHub/Mac归档结论。
- Codex MCP未通过：继续用ChatGPT GitHub工具与Mac Remote完成显式归档，不把不同通道混为一谈。

## 安全
- 不保存Token、Cookie、密码、API Key或.env。
- 不将用户提供的凭据写入仓库或交接文件。
- 不修改其他Task、个人n8n、业务项目生产资源。
- 不执行git clean/reset/force push。
- 不删除或覆盖历史快照、阶段记录和未提交成果。

## 能力边界
这是“用户在聊天中显式触发”的归档工作流。没有全局聊天事件钩子，不能后台监听或自动保存账号内所有聊天。GitHub更新也不会自动同步Project Sources。
