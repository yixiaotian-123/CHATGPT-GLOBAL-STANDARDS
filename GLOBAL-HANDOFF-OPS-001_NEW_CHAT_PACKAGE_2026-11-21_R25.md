# GLOBAL-HANDOFF-OPS-001｜新聊天完整接管包 R25

本文件为原聊天「GPT在Github备份」的完整任务交接。它不是原始聊天逐字导出；对话中被折叠的消息无法逐字恢复，但重要目标、决策、证据、进度、限制和下一步均已整理。

## 1. 身份
- Task ID：GLOBAL-HANDOFF-OPS-001
- ChatGPT Project：全领域专家
- 原对话标题：GPT在Github备份
- 任务名称：全局交接中枢运行能力审计与闭环完善
- 仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- 分支：main
- 当前快照：R25
- 当前阶段记录：Stage26

## 2. 最终目标
建立长期可用、安全、可审计、严格Task隔离的跨聊天交接中枢：GitHub权威资料库、Mac本地镜像、新聊天动态接管；保留版本历史、证据状态和文件保护。当前MVP为用户显式触发的归档，不是后台监听账号所有聊天。

## 3. 架构决策
ChatGPT负责识别Task、专业判断、进度总结和显式归档；GitHub为权威版本库；Mac Desktop Commander为本地镜像和远程执行通道；Codex负责工程实施，GitHub MCP是待独立验收的增强通道；n8n暂停作为上线依赖，个人实例、工作流、Data Tables和历史测试保留不动。

## 4. 历史工作摘要
- Stage01—03：本地中枢、初始交接和V1.0验收。
- Stage04—07：n8n事件接收、Data Table、CAS锁、Bearer认证试验；未形成上线闭环。
- Stage08—13：Codex MCP、n8n OAuth、DCR/PKCE、资源/audience研究。
- Stage14—17：n8n角色、套餐、独立实例审计，受独立注册邮箱条件限制。
- Stage18：用户回传Codex GitHub MCP只读成功，SOURCE_REPORTED。
- Stage19：ChatGPT GitHub connector独立测试分支写入和回读通过，VERIFIED；不是Codex测试。
- Stage20—21：Codex环境与最终差距审计。
- Stage22：调整为GitHub + Mac直连，n8n暂停。
- Stage23：显式归档和新聊天接管操作卡。
- Stage24：Codex CLI非交互MCP探测未得到工具结果。
- Stage25：全任务复盘和R24交接包。
- Stage26：P0本地索引修复、回读及本交接包更新。

## 5. 第二阶段P0—P3
- P0本地索引修复：VERIFIED。根/Task PROJECT_REGISTRY、README、CHANGELOG，根任务索引和Task本地索引均已同步。9份权威镜像文件经`git hash-object`与GitHub Blob SHA完全一致。
- P1新聊天动态接管：待新聊天读取R25/Stage26/R25包后验收。此前用户回传的R23/Stage24新聊天报告是CONDITIONAL PASS/SOURCE_REPORTED。
- P2 Codex GitHub MCP读取：UNVERIFIED。必须实际用Codex Desktop交互环境读取私有仓库元数据和README；配置enabled不等于读取成功。
- P3 Codex GitHub MCP写入/回读：UNVERIFIED。必须使用独立新建的Codex测试分支，由Codex MCP创建唯一测试文件并回读，核对Commit SHA、Blob SHA和正文一致性；保留分支不合并不删除。

## 6. 当前Mac现场
- Desktop Commander新账号已认证，1台Mac设备Online，版本0.3.4。
- 本聊天成功执行Mac文件读取、写入、回读和终端命令。
- 根目录：`/Users/jitaji/Desktop/HQ/00_全局交接中枢/`
- Task目录：`/Users/jitaji/Desktop/HQ/00_全局交接中枢/任务档案/GLOBAL-HANDOFF-OPS-001/`
- Codex工作目录：`/Users/jitaji/Documents/ChatGPT/GPT在github备份测试`

## 7. P0本地修复的SHA证据
- 根PROJECT_REGISTRY和Task PROJECT_REGISTRY：`9d51c6dc51c33ed535eb7a49d9e918df7f69fa73`
- 根README和Task README：`ca534fec45f76e47a0226e4d2bb970b6cb55f5ec`
- 根CHANGELOG和Task CHANGELOG：`05c0791fe9951a31fe0b30931abbc63f07c38227`
- R24本地副本：`c59884c63c8f925ae5db10b5437759743f2364ff`
- Stage25本地副本：`138f5ba9a848a2e202086d0662de429bc3e323b0`
- R24包本地副本：`b1ff3263a3e48f5ee32dcabdd95cf9d3fd72c140`
以上SHA是Git Blob SHA，不是Commit SHA。

## 8. Codex现场
- CLI 0.167.0。
- `codex mcp list`显示GitHub MCP `github` enabled，URL `https://api.githubcopilot.com/mcp/`，Bearer Token环境变量名 `GITHUB_PAT_TOKEN`。
- 未读取或输出凭据值。
- 工作目录只有.git初始化结构，master无提交、无remote、无业务文件；未修改。
- Stage18 Codex只读成功为SOURCE_REPORTED；Stage24运行时探测未取得结果。
- 不要重复无结果的非交互长时间探测；应在Codex Desktop交互界面进行真实工具调用。

## 9. 已通过的ChatGPT GitHub connector测试（不要重复）
- 分支：`test/global-handoff-ops-001-github-connector-write-acceptance-2026-11-20`
- Commit：`ee65cd85a9580198e593ecd188a56d0505fd4b96`
- 文件Blob：`28477c36db8ab15e81fb5a693d868eff5e823ca6`
- 这是ChatGPT GitHub connector测试，不是Codex MCP测试。保留，不合并，不删除。

## 10. 保护边界
不修改个人n8n、其他Task、业务生产数据；不删除或覆盖历史快照和阶段记录；不执行git clean/reset/force push；不保存PAT、Token、密码、Cookie、API Key或.env；不把不同连接器的测试结果混为一谈。

## 11. 新聊天首条指令
请在「全领域专家」Project继续Task ID GLOBAL-HANDOFF-OPS-001。先读取GitHub仓库README、GLOBAL_STANDARDS、PROJECT_REGISTRY、CHANGELOG；动态发现并读取R25、Stage26和本文件。再读取Mac本地运行说明、根索引、Task索引和注册表，确认P0索引一致。不要要求用户重复提供本包信息，不要重做ChatGPT GitHub connector测试。直接完成P1新聊天接管验收、P2 Codex GitHub MCP真实只读测试、P3 Codex MCP独立分支写入/回读。每项按VERIFIED/SOURCE_REPORTED/UNVERIFIED/BLOCKED标注，最终形成第二阶段完整验收报告。保护所有历史文件、测试分支、其他Task和个人n8n资产。
