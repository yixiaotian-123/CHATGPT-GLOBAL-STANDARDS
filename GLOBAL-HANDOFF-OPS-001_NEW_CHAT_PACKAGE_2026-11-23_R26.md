# GLOBAL-HANDOFF-OPS-001｜新聊天完整接管包 R26

本文件是原对话「GPT在Github备份」的任务交接，不是逐字聊天导出。请按Task ID接管，不要求用户重复提供本包已包含的信息。

## 1. 身份
- Task ID：GLOBAL-HANDOFF-OPS-001
- ChatGPT Project：全领域专家
- 任务名称：全局交接中枢运行能力审计与闭环完善
- 原对话标题：GPT在Github备份
- 仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- 权威分支：main
- 最新快照：R26
- 最新阶段记录：Stage27

## 2. 最终目标与架构
建立安全、可审计、严格Task隔离的跨聊天交接中枢。当前MVP为用户显式触发的GitHub权威归档 + Mac本地镜像 + 新聊天动态接管，不是后台监听所有聊天。
- ChatGPT负责Task识别、专业判断、阶段总结和显式归档。
- GitHub main为权威版本库。
- Mac Desktop Commander为本地镜像和远程执行通道。
- Codex负责工程实施；独立github MCP只读已验证，写入尚未通过。
- n8n暂停作为上线依赖；个人实例、工作流、Data Tables和历史资产保留不动。

## 3. Stage27最新状态
- P0：VERIFIED（继承Stage26九份镜像SHA证据；本阶段再次读取索引/目录）。
- P1：CONDITIONAL PASS。本聊天读取了治理入口、注册表、R25、Stage26、R25交接包和操作卡；README存在重复/歧义，且未在完全隔离新聊天中完成独立验收。
- P2：VERIFIED。本机Codex会话日志证明独立MCP server github发生实际只读工具调用。
- P3：BLOCKED/UNVERIFIED。原始Codex会话调用mcp__github__create_branch失败，错误为“MCP tool call requires approval, but approval policy is never”，随后停止，未调用文件写入工具。后来出现的分支/提交/文件存在，但不能证明是Codex MCP写入。
- Mac本地索引/归档：OBSERVED_ONCE后已完成本轮双端归档写入和回读；Stage27、R26、R26包、注册表、README、CHANGELOG的九份GitHub对应文件均已核对Git Blob SHA完全一致；根/Task导航索引已回读。
- Project Sources：UNVERIFIED。
- 后台全聊天监听：NOT IMPLEMENTED。

## 4. 关键GitHub证据
- main读取时HEAD：e016de57d658d5fa6b186e96f7f69924c34ffe7b。
- Stage27：STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-23_27_SECOND_STAGE_ACCEPTANCE_AND_ARCHIVE.md，Blob 752a7889ae1b7e67a703b6208a51a695c0baa460。
- 候选Codex写入分支：test/global-handoff-ops-001-codex-mcp-write-acceptance-2026-11-23。
- 候选分支HEAD/Commit：eca19a3dcc3ad40453a556b0ad4be8e334bb4b72。
- 候选文件：mcp-tests/codex-mcp-write-acceptance-2026-11-23.md；Blob e112bdd85b9c5af4d6e55f7e58a1e136968947bb。
- ChatGPT Connector历史测试分支：test/global-handoff-ops-001-github-connector-write-acceptance-2026-11-20；HEAD ee65cd85a9580198e593ecd188a56d0505fd4b96。此分支与Codex MCP候选分支完全独立。
- 不得删除、覆盖、合并以上测试分支；不得把Connector证据说成Codex MCP证据。

## 5. Mac现场与历史镜像缺口
Mac根目录：/Users/jitaji/Desktop/HQ/00_全局交接中枢/
Task目录：/Users/jitaji/Desktop/HQ/00_全局交接中枢/任务档案/GLOBAL-HANDOFF-OPS-001/
本聊天读取根运行说明、根索引、Task索引、归档操作卡和目录清单；R25/Stage26/R25包存在。
在检查的Task目录中缺少九份GitHub历史文件：R10、R11、Stage09、Stage10、R14、Stage13、R18、Stage17、Stage06 fresh-chat acceptance。
Stage19本地27行/GitHub 83行；Stage20本地34行/GitHub 49行。必须保留本地差异原件，先做diff，不直接覆盖。
README有重复R21/R22及多个current/latest标签；CHANGELOG重复1.15.0；README_运行说明仍保留早期R04/Stage03描述。

## 6. 下一步优先级
1. P3阻塞排查：在Codex Desktop只读检查approval policy和MCP写操作审批配置；未经用户明确批准不改变权限策略。之后在新隔离分支重新做Codex MCP写入/回读，失败则停止，不能换通道。
2. Stage28：从GitHub main原样恢复九份缺失历史文件；Stage19/20先生成差异报告，保留本地原件并新增差异副本/恢复副本，逐文件核验Git Blob SHA。
3. Stage29：用真实Task测试GitHub写入、Mac镜像、回读、新聊天动态接管。
4. 独立处理README/CHANGELOG/运行说明过期和歧义。
5. Project Sources部署单独验收。

## 7. 保护边界
保留R01—R26、Stage01—Stage27、所有其他Task资料、Codex MCP候选测试分支、ChatGPT Connector历史测试分支和个人n8n资产。不执行git clean/reset/force push；不删除历史文件；不保存或输出Token/PAT/密码/Cookie/API Key/.env；不修改其他Task和生产数据；不修改冻结的GLOBAL_STANDARDS.md。

## 8. 新聊天首条指令
请在「全领域专家」Project继续GLOBAL-HANDOFF-OPS-001。先读取GLOBAL_STANDARDS.md、PROJECT_REGISTRY.md、README.md、CHANGELOG.md；从注册表动态发现并读取R26、Stage27和本文件。核对Mac HQ根索引、Task索引与目录。不要重复P0、P2已完成工作；P3仍BLOCKED/UNVERIFIED，先只读检查Codex Desktop approval policy，不经批准不得改权限。然后执行Stage28历史镜像修复、Stage29端到端验收。保护所有历史文件、测试分支、其他Task与个人n8n资产。
