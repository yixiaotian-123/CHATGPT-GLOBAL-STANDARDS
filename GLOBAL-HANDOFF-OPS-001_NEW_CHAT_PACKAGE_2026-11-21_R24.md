# GLOBAL-HANDOFF-OPS-001｜新聊天完整接管包 R24

> 本文件用于从原聊天「GPT在Github备份」接管到新聊天。它汇总本轮对话、已回传的新聊天验收报告、GitHub权威资料和Mac现场核验。它不是原始聊天逐字导出；被系统折叠/跳过的历史消息无法逐字还原，但所有可恢复的Task身份、决策、进度、证据、限制和未完成工作均在此整理。

## A. 任务身份

- Task ID：`GLOBAL-HANDOFF-OPS-001`
- 所属ChatGPT Project：全领域专家
- 原对话标题：GPT在Github备份
- 任务名称：全局交接中枢运行能力审计与闭环完善
- GitHub权威仓库：`yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`
- 权威分支：`main`
- 前序快照：R23
- 前序阶段：Stage 24
- 当前接管快照：R24
- 当前阶段记录：Stage 25

## B. 最终目标

建立一个可长期使用的全局任务交接中枢：
1. 严格区分ChatGPT Project与独立Task。
2. 每个Task使用稳定唯一Task ID。
3. GitHub保存权威治理标准、注册表、快照、阶段记录和操作规范。
4. Mac保存对应Task的本地镜像并可现场回读。
5. 新聊天按Task ID动态发现最新资料，恢复进度后继续执行。
6. 重要结论必须有证据状态，文件变更必须有版本、路径和回读证据。
7. 保护历史版本、其他Task、生产数据、凭据和未提交成果。

当前可用MVP是“用户显式触发→GitHub权威归档→Mac镜像→回读核验→新聊天动态接管”。不能描述为后台监听账号内全部聊天或自动保存每条消息。

## C. 已确认架构决策

### 当前主线
- ChatGPT负责任务理解、专业判断、进度整理、交接和显式归档。
- GitHub Private Repository是权威版本库。
- Mac Desktop Commander是本地镜像和远程读写工具。
- Codex负责本地工程实施；GitHub MCP是可选增强通道，读写能力需独立验收。
- n8n暂停作为上线依赖；个人实例、工作流、Data Tables和历史测试全部保留，不修改、不删除。

### 已放弃/暂停的路线
早期Stage04—17探索n8n事件入口、CAS锁、Bearer认证、OAuth、DCR、PKCE、资源/audience、用户角色、套餐及独立Cloud实例。虽然部分元数据和测试工作流验证完成，但独立n8n账号边界及完整端到端授权/审批/归档未完成。用户表示此前n8n尝试不顺，因此Stage22正式暂停n8n作为上线前置依赖。不要重新要求注册第二个n8n账号，也不要操作个人n8n。

## D. 历史阶段成果

- Stage01—03：本地中枢审计、初始任务接管、V1.0验收与限制冻结。
- Stage04—07：n8n事件接收、Data Table、CAS锁、Bearer认证试验；工作流保持未发布，自动化闭环未完成。
- Stage08—13：Codex Desktop MCP、n8n OAuth资源元数据、DCR/PKCE和权限兼容性探索。
- Stage14—17：n8n角色、项目、套餐和独立实例审计；独立实例受注册邮箱条件限制。
- Stage18：用户回传Codex Desktop GitHub MCP只读成功，SOURCE_REPORTED；没有写入测试。
- Stage19：ChatGPT GitHub connector在独立分支创建测试文件并回读，正文一致，VERIFIED；不是Codex MCP测试。
- Stage20—21：Codex环境变量继承和最终能力差距审计；Codex MCP运行时读写仍未验证。
- Stage22：切换为ChatGPT GitHub + Mac Remote直连架构，n8n暂停。
- Stage23：显式归档操作卡、新聊天快速操作卡、MVP本地镜像验收。
- Stage24：Codex CLI 0.167.0、github MCP配置enabled；非交互只读探测无最终工具结果，运行时读取未验证。
- Stage25：本聊天完成全任务复盘、Mac Remote恢复核验、索引差异复查和新聊天交接包。

## E. GitHub权威资料及现场读取SHA

仓库：`yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`，分支`main`。

| 文件 | Blob SHA |
|---|---|
| README.md | `b98ce3b2896dab174c7a551e2a9ccf2dd9f64a83` |
| GLOBAL_STANDARDS.md | `1038bdc805f8caa6086624571851804848ab2526` |
| PROJECT_REGISTRY.md | `c7d4d8ab1fc3c5539850758c0ff22b5c17d86dd0` |
| CHANGELOG.md | `351739d2de77f98df697738338514653f15cf191` |
| R23 | `68a027d1f805f089e640a1b0c4eb8b40c2c8377c` |
| Stage 24 | `eeb00f354d533a7f1bb1b67bedc85c322caedb68` |
| 显式归档操作卡 | `1d4eb8bc3dd1b13b36d517752397f0a21831543c` |
| 新聊天快速操作卡 | `e563e03c43faa286d114c38dd76dcbd90d4599f1` |
| 新聊天动态验收指令 | `82f955640cac4afa45daf46ac72d8bf8e9aebc43` |

本轮读取时main最新提交：
`f5a5ec75c5b996f473daeee9f8b0a6c4fa529a8f`。

## F. 新聊天验收报告（用户回传，SOURCE_REPORTED）

用户在本聊天粘贴的另一新聊天接管报告，基准时间为2026-11-21 15:04（北京时间），报告称：
- GitHub仓库成功连接，动态读取R23和Stage24。
- GitHub核心治理文件、README、CHANGELOG和注册表交叉核对通过。
- Task身份、Project归属、任务隔离和当前进度恢复通过。
- 整体判定CONDITIONAL PASS。
- 该聊天发现本地Task专属PROJECT_REGISTRY和根任务索引过期；报告当时称根PROJECT_REGISTRY指向R23。
本聊天后续最新Mac现场读取与其中“根PROJECT_REGISTRY已指向R23”的说法不一致，详见下节。不能把用户回传报告中的每项调用描述为本聊天亲自观察。

## G. Mac Remote当前状态

本轮已实际调用Desktop Commander：
- 新账号已认证，设备数1。
- Mac设备名/IP显示为`192.168.2.67`，状态Online，客户端版本0.3.4。
- 账户接口剩余调用额度显示100%；usage stats显示约99%剩余。
- 已成功实际读取Mac上的Task本地索引文件，证明远程通道可执行文件读取。
- 不记录账号邮箱、设备完整ID或任何Token。

本地根目录：
`/Users/jitaji/Desktop/HQ/00_全局交接中枢/`

Task目录：
`/Users/jitaji/Desktop/HQ/00_全局交接中枢/任务档案/GLOBAL-HANDOFF-OPS-001/`

Codex测试工作目录：
`/Users/jitaji/Documents/ChatGPT/GPT在github备份测试`

## H. 本地索引现状（本聊天直接读取，VERIFIED）

本轮Remote现场读取四份本地索引：
1. Task `本地索引.md`：R23 / Stage24（当前正确）。
2. Task `PROJECT_REGISTRY.md`：R22 / Stage23（过期）。
3. 根 `任务索引_本地镜像.md`：R22 / Stage23（过期）。
4. 根 `PROJECT_REGISTRY.md`：R22 / Stage23（本轮读取与用户此前回传报告不一致）。

因此至少三份本地副本落后。新聊天应再次现场读取，并仅修复确实过期的Task指针；保留注册表中其他项目/Task内容，更新后逐文件回读。不要凭旧报告判断。

## I. Codex GitHub MCP现状

本轮通过Mac终端只读检查：
- Codex CLI：0.167.0。
- `codex mcp list`显示GitHub MCP server `github` enabled。
- URL：`https://api.githubcopilot.com/mcp/`。
- 认证类型：Bearer token；环境变量名称：`GITHUB_PAT_TOKEN`。
- 未读取、打印或保存Token值。
- 本地目录`/Users/jitaji/Documents/ChatGPT/GPT在github备份测试`只有.git初始化结构；分支master、无提交、无remote、无项目文件。未修改。
- 配置存在不等于Codex MCP运行时调用成功。
- Stage18用户回传的Codex只读成功属于SOURCE_REPORTED。
- Stage24非交互只读探测启动但未取得工具结果，不能标记Codex运行时读取通过。
- Codex MCP独立写入/回读仍UNVERIFIED。

## J. ChatGPT GitHub Connector测试（已完成，不要重复）

- 测试分支：`test/global-handoff-ops-001-github-connector-write-acceptance-2026-11-20`
- Commit：`ee65cd85a9580198e593ecd188a56d0505fd4b96`
- 测试文件Blob：`28477c36db8ab15e81fb5a693d868eff5e823ca6`
- 文件明确说明是ChatGPT GitHub connector test，不是Codex MCP test。
- 分支必须保留，不合并、不删除。
- 该测试不能作为Codex MCP写入能力的证据。

## K. 第二阶段P0—P3状态及下一步

### P0｜本地索引修复
- 现场已发现三份旧索引指向R22/Stage23。
- 将Task专属PROJECT_REGISTRY、根PROJECT_REGISTRY、根任务索引与Task本地索引统一到最新R24/Stage25。
- 保留其他Task行和所有历史文件。
- 每个文件写后回读，并与GitHub权威内容核对。

### P1｜新聊天动态接管
- 用户回传报告：CONDITIONAL PASS / SOURCE_REPORTED。
- 当前聊天已直接读取GitHub核心文件和Mac本地索引。
- 新聊天需动态发现并读取R24、Stage25和本交接包，核对身份、版本、索引和剩余任务；不依赖旧聊天记忆。

### P2｜Codex MCP只读
- 通过Codex Desktop交互环境检查github MCP工具是否可见。
- 用Codex MCP读取私有仓库元数据和README。
- 记录实际工具调用结果及错误；不打印Token。
- 不要重复Stage24无结果的长时间非交互探测方法。

### P3｜Codex MCP独立写入
- 使用一个新建的、独立于ChatGPT connector测试分支的Codex测试分支。
- 由Codex MCP本身创建唯一测试文件并回读。
- 核对Commit SHA、Blob SHA、正文一致性和权限边界。
- 保留分支，不合并、不删除。
- 只有Codex MCP自身完成写入回读才算通过。

## L. 其他未完成但非当前MVP阻塞项

- Project Sources是否部署治理文件：UNVERIFIED；GitHub按需读取不等于Project Sources已部署。
- 全账号聊天后台监听、自动捕获每条消息、自动保存：不支持，不属于当前MVP。
- 未来可评估显式事件/API自动化，但必须先有明确触发、Task白名单、幂等、审批、审计、失败恢复和读回机制。
- n8n不作为本阶段上线依赖，旧资产保持原样。

## M. 保护规则

- 保留R01—R24、Stage01—25及所有历史资料。
- 保留现有ChatGPT GitHub connector测试分支，不合并、不删除。
- 不修改其他Task、业务生产目录、个人n8n或其工作流/Data Tables。
- 不执行git clean/reset/force push。
- 不在仓库或交接文件存储PAT、Token、密码、Cookie、API Key或.env。
- 不因Codex配置enabled就推断其访问成功。
- 不混淆ChatGPT GitHub connector与Codex GitHub MCP两条通道。
- 不把Project Sources部署或后台监听说成已完成。

## N. 新聊天第一条指令

请在「全领域专家」Project中继续Task ID `GLOBAL-HANDOFF-OPS-001`。先读取GitHub仓库`yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`的README.md、GLOBAL_STANDARDS.md、PROJECT_REGISTRY.md、CHANGELOG.md；从注册表动态发现并读取最新R24快照、Stage25和`GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-21_R24.md`。然后使用Mac Remote读取本地运行说明、根索引、Task索引和Task注册表。不要要求用户重复提供本包已有信息。先完成P0索引修复及回读，再完成P2 Codex MCP实际只读、P3 Codex MCP独立分支写入/回读，最后完成本新聊天的动态接管验收。所有证据状态准确标注，不得将ChatGPT GitHub connector测试混为Codex MCP测试。未经授权不改动其他Task、n8n、生产数据或历史分支。
