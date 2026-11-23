# GLOBAL-HANDOFF-OPS-001｜新聊天完整接管包 R29

## 身份
- Task ID：GLOBAL-HANDOFF-OPS-001
- 当前 Project：全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- 历史 Project：全领域专家（截至 R28 / Stage29）
- 任务：全局交接中枢运行能力审计与闭环完善
- 原对话：GPT在Github备份
- 仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（main）
- 当前快照：R29
- 当前阶段：Stage30

## 接管原则
本任务跨 Project 迁移，Task ID 不变。R28 与 Stage29 是历史记录，保留其原始 Project 归属「全领域专家」，不得覆盖或改写。

## 当前结论
新 Project 上下文已建立，专属指令已进入当前上下文。Project Sources 中 13 份来源可读取，但 12 份 GitHub 对应资料只有 3 份 SHA 与本轮 GitHub main 一致，9 份不一致。当前工具无法直接替换 Project Sources；Sources 刷新仍待 Project 管理界面完成。真正隔离新聊天验收也尚未完成，因此迁移状态为 CONDITIONAL，不是最终 FULL PASS。

## 当前主线
- GitHub main 是权威版本库。
- Mac HQ 是本地镜像。
- ChatGPT 执行显式任务识别、归档、写入与回读。
- Codex 负责工程实施；Codex MCP P2/P3 已由 Stage29 记录为 VERIFIED，本轮不重复测试。
- n8n 暂停作为上线依赖，既有资产保留。
- 不存在账号所有聊天的后台监听/自动保存能力。

## 关键现场
- GitHub 私有仓库 main 已由当前 ChatGPT 授权工具读取。
- MacBook-Pro.local 当前在线。
- Mac Task 目录已有 R01—R28、Stage01—Stage29 与 R28 新聊天包。
- R28、Stage29、R28 包的 Mac 本地 SHA 与 GitHub main 一致。
- 根/Task Registry 与 README 在同步前落后于 GitHub；CHANGELOG 同步前匹配。
- Mac 根目录和 Task 目录不是 Git worktree。

## 下一步
1. 读取 GitHub main 四份治理入口。
2. 从 PROJECT_REGISTRY 动态发现 R29、Stage30、R29 新聊天包，读取正文。
3. 在 Project Sources 管理界面刷新旧版本来源并添加 R29/Stage30/R29 包，逐项回读和 SHA 核验。
4. 在本 Project 新开真正独立的聊天，使用本包执行动态接管验收。
5. Sources 与独立新聊天两项均通过后，才将迁移状态标记为正式完成。

## 保护
保留 R01—R28、Stage01—Stage29、所有测试分支和 Stage19/20 双版本；不修改 GLOBAL_STANDARDS.md；不删除/合并测试分支；不操作其他 Task、个人 n8n、生产数据；不读取或输出 Token、PAT、Cookie、密码、API Key；不执行 git clean/reset/force push；不修改 Codex 全局 approval policy 或 sandbox。