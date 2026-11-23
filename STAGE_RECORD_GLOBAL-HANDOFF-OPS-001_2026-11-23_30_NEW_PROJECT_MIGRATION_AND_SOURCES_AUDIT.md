# GLOBAL-HANDOFF-OPS-001｜阶段记录30：新 Project 迁移与 Sources 版本审计

- 日期：2026-11-23（Asia/Shanghai）
- Task ID：GLOBAL-HANDOFF-OPS-001
- 当前 ChatGPT Project：全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- 历史所属 Project：全领域专家（保留至 R28 / Stage29）
- 原对话标题：GPT在Github备份
- 前序快照：R28
- 前序阶段：Stage29
- 本阶段新快照：R29
- 本阶段目标：在不新建 Task ID、不改写历史的前提下，接管新 Project，核对 Sources、GitHub main 与 Mac 镜像，并记录迁移状态。

## 1. 任务身份与项目归属

- Task ID 沿用 `GLOBAL-HANDOFF-OPS-001`，没有创建新 Task。
- 当前会话处于「全局任务交接中枢｜GLOBAL-HANDOFF-OPS」Project 上下文；本 Project 的专属指令已进入当前执行上下文，`01_Project_Instructions.md` 可读取。
- R28 与 Stage29 的历史所属 Project 仍为「全领域专家」，原文保留，不回写、不改名。
- 本阶段将注册表当前归属更新为新 Project，但迁移验收状态为 CONDITIONAL；不得宣称所有最终验收门槛已经通过。

## 2. Project Sources 实际读取与版本审计

Files 项目文件索引返回 13 份 `source_kind=project` 文件，本轮均已实际读取。其构成：
- 12 份有 GitHub main 对应原文件的治理、索引、交接及运行资料；
- 1 份 Project 专属指令文件 `01_Project_Instructions.md`，它是 Project 配置资料，不属于 GitHub 仓库文件。

使用上传来源文件的原始字节执行 Git Blob SHA（`git hash-object`）并与本轮 GitHub main `fetch_file` 返回的 Blob SHA 对照。结果如下：

| Project Source | Project Source Blob SHA | GitHub main Blob SHA (audit base) | Result |
|---|---|---|---|
| GLOBAL_STANDARDS.md | 00d5ab336406e0362294e2b34a55b4dd889e1d70 | 1038bdc805f8caa6086624571851804848ab2526 | MISMATCH |
| PROJECT_REGISTRY.md | e43389978e0a704b37bda3b02453d686723dca58 | 015dc91aca426f6b1c59997580e2ea0399b300b7 | MISMATCH |
| README.md | dce4581b00ab9b2d8a479b81464ec01b5d0a774b | b0248cbfcde39be8e1339892512342b32a912b68 | MISMATCH |
| CHANGELOG.md | 18492d5b6a5e275003e647b0131be13c8430def8 | 2c91df8a154be3254e2e2b108a91a0e849240a41 | MISMATCH |
| R28快照.md | 1da6b3e5036de61695c2134036b7fb72bf2d7868 | 1f332e016547e01caaf5918462539302912c2d8f | MISMATCH |
| Stage29阶段记录.md | a63a6eaf07d7cdae78c4932aed8566c1c2a561fd | d9841e9f54a2d22c67fff0011e02981de65d05b8 | MISMATCH |
| R28新聊天完整接管包.md | b11e4b80cd78ec9fe27714218b25794b1b721918 | b11e4b80cd78ec9fe27714218b25794b1b721918 | MATCH |
| GLOBAL-HANDOFF-OPS-001_NEW_CHAT_QUICKSTART.md | f4b50ed2ea6ee09088ce387b2c167edc808e232d | e563e03c43faa286d114c38dd76dcbd90d4599f1 | MISMATCH |
| GLOBAL-HANDOFF-OPS-001_RUNBOOK_EXPLICIT_ARCHIVE.md | aafe1b9de9a1588cf2306df305cdff116d52da08 | 1d4eb8bc3dd1b13b36d517752397f0a21831543c | MISMATCH |
| GLOBAL-HANDOFF-OPS-001_NEW_CHAT_ACCEPTANCE.md | 82f955640cac4afa45daf46ac72d8bf8e9aebc43 | 82f955640cac4afa45daf46ac72d8bf8e9aebc43 | MATCH |
| CHATGPT_GITHUB_CONNECTION_AND_ACCEPTANCE.md | adddae03ebc924f37c8fe523cffed7c64af6d92c | 6b039654f982862ddf0f928eb4cd26cd3a710c86 | MISMATCH |
| HANDOFF_TEMPLATE.md | 2e352c595860106b982da43c27a6d16d466d3d65 | 2e352c595860106b982da43c27a6d16d466d3d65 | MATCH |

结论：
- 13/13 Project Source 文件可读取：VERIFIED。
- 12 份 GitHub 对应文件中，3 份 SHA 完全一致，9 份 SHA 不一致：VERIFIED。
- 因此当前 Sources 确实存在并可读，但不是与本轮 GitHub main 完全同步的最新来源集。
- 当前可用工具能够列出和读取 Project Sources，但没有可用的 Project Sources 替换/上传管理动作；本轮不能直接刷新这 9 份旧文件或添加 R29/Stage30/R29 新聊天包。Sources 刷新：BLOCKED（需在 Project Sources 管理界面完成）。
- 不把 GitHub 按需读取当作 Sources 同步，也不把当前 13 份来源可读等同于最新部署验收通过。

## 3. GitHub 独立授权连接与权威版本

- 私有仓库：`yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`。
- 本轮通过 ChatGPT 当前 GitHub 授权工具成功读取仓库元数据及 main 分支文件；仓库权限返回 pull=true、push=true。
- 本轮写入前 main HEAD：`0f73afe004114936086f3b46ee159d5ecf025071`。
- 本轮写入前四份治理入口 Blob SHA：
  - GLOBAL_STANDARDS.md：`1038bdc805f8caa6086624571851804848ab2526`
  - PROJECT_REGISTRY.md：`015dc91aca426f6b1c59997580e2ea0399b300b7`
  - README.md：`b0248cbfcde39be8e1339892512342b32a912b68`
  - CHANGELOG.md：`2c91df8a154be3254e2e2b108a91a0e849240a41`
- PROJECT_REGISTRY 在写入前动态指向 R28、Stage29 与 R28 新聊天包；README 与 CHANGELOG 交叉确认 R28/Stage29 为历史最新指针。
- GLOBAL_STANDARDS.md 为冻结账号级规范，本阶段不修改。
- 本轮 ChatGPT GitHub 授权工具与 Codex Desktop GitHub MCP 是不同执行环境；本轮没有把两条通道混为一谈。

## 4. Mac Remote 与本地现场

- MacBook-Pro.local 在线，设备 ID：`f77cc52e-76bf-4cff-8ffa-b9a7bb31d975`。
- 已定向读取根目录、Task 目录、快照目录、阶段记录目录及索引文件，没有执行全盘扫描。
- Task 目录存在 R01—R28 快照、Stage01—Stage29 阶段记录、R28 新聊天包、Task README、PROJECT_REGISTRY、CHANGELOG 与本地索引。
- Mac 本地 R28、Stage29、R28 新聊天包 Git Blob SHA 与 GitHub main 对应文件一致。
- Mac 根目录及 Task 目录当前 PROJECT_REGISTRY SHA 为 `e43389978e0a704b37bda3b02453d686723dca58`，与 GitHub 当前 main 的写入前 SHA `015dc91aca426f6b1c59997580e2ea0399b300b7` 不一致。
- Mac 根目录及 Task 目录当前 README SHA 为 `dce4581b00ab9b2d8a479b81464ec01b5d0a774b`，与 GitHub 当前 main 的写入前 SHA `b0248cbfcde39be8e1339892512342b32a912b68` 不一致。
- Mac 根目录及 Task 目录当前 CHANGELOG SHA 为 `2c91df8a154be3254e2e2b108a91a0e849240a41`，与 GitHub 当前 main 一致。
- 根目录与 Task 目录均不是 Git worktree；本地目录是文件镜像，不存在可据此报告的 Git branch/commit 或 Git 工作区状态。
- 本轮会将 GitHub main 的最新权威文件同步到 Mac 根目录和 Task 目录，并对写入结果回读及 SHA 核验。

## 5. 历史决策与当前架构恢复

- GitHub main 是权威版本库；Mac HQ 是本地镜像和执行环境。
- ChatGPT 负责显式任务识别、分析、阶段记录/快照、写入与回读。
- Codex 负责工程实施；Stage29 记载 Codex GitHub MCP P2 独立只读、P3 隔离分支写入及回读均 VERIFIED。本阶段按用户要求不重复测试，当前引用状态为 SOURCE_REPORTED。
- n8n 暂停作为上线依赖；个人实例、既有工作流和数据保持不变。
- 当前归档是用户显式触发工作流，不是账号所有聊天的后台监听或自动保存。
- Stage28 的九份历史文件恢复 9/9 SHA、Stage19/20 本地原件与 GitHub canonical 副本分别保留，均沿用 Stage29 历史证据，不重复操作。

## 6. 本阶段迁移验收矩阵

| 项目 | 状态 | 依据 |
|---|---|---|
| Task ID 沿用与隔离 | VERIFIED | 当前 Project 指令与本阶段任务身份 |
| 新 Project 上下文 | VERIFIED | 当前会话 Project 上下文及专属指令 |
| Project Sources 文件存在与可读 | VERIFIED | Files 项目索引 13 份，逐份读取 |
| Project Sources 最新版本同步 | UNVERIFIED | 12 份 GitHub 对应文件仅 3 份 SHA 一致 |
| Project Sources 直接刷新 | BLOCKED | 当前工具无 Project Sources 上传/替换动作 |
| ChatGPT GitHub 私有仓库读取 | VERIFIED | 仓库元数据及 main 文件实际读取 |
| GitHub main 动态发现 R28/Stage29 | VERIFIED | 注册表、README、CHANGELOG 交叉读取 |
| Mac Remote 在线及任务目录 | VERIFIED | 设备状态、目录清单、定向文件读取 |
| Mac R28/Stage29/R28 包镜像 | VERIFIED | 三份文件 Blob SHA 与 GitHub main 一致 |
| Codex MCP P2/P3 | SOURCE_REPORTED | Stage29 原始阶段记录；本轮未重复测试 |
| 新 Project 隔离新聊天接管 | UNVERIFIED | 必须在新 Project 内另开独立聊天 |
| 全账号后台监听/自动保存 | NOT IMPLEMENTED | 当前架构无全局聊天事件钩子 |

## 7. 保护与未执行事项

- 保留 R01—R28、Stage01—Stage29、R28 新聊天包及 Stage19/20 两种历史副本。
- 不删除、合并或改写任何 GitHub 测试分支；Codex MCP 与 ChatGPT GitHub 测试分支均保留。
- 不修改 GLOBAL_STANDARDS.md 冻结规范。
- 不操作其他 Task、业务生产数据、个人 n8n 资产。
- 不读取或输出 Token、PAT、Cookie、密码、API Key。
- 不执行 git clean/reset/force push；不修改 Codex 全局 approval policy 或 sandbox。
- 不重跑 Stage29 已通过的 Codex P2/P3。

## 8. 结论与下一步

本阶段完成了新 Project 上下文接管、13 份 Sources 实际读取、GitHub main 动态读取、Mac 现场核对，并将当前 Task 所属 Project 指针迁移至新 Project。迁移状态为 CONDITIONAL，而非最终 FULL PASS。

剩余两项最终验收：
1. 在新 Project 的 Sources 管理界面刷新 9 份旧版本来源，并添加 R29、Stage30 与 R29 新聊天包；完成后逐项回读并核对。
2. 在新 Project 中另开一个真正独立的新聊天，按 R29 新聊天包动态读取注册表、R29、Stage30 与包文件，完成隔离接管验收。

上述两项通过后，再以新的阶段记录将迁移状态改为正式完成。