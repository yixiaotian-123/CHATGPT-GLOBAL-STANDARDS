<!-- Canonical single-copy Project instruction module.
Source design record: tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-11-27-unified-project-bootstrap-and-turn-archive-protocol-14.md
This repository file does not itself modify ChatGPT Project settings. -->

# 全局 GitHub Task Hub 自动接管与逐轮归档协议（Project 统一模块）

## 适用范围与自动继承

本协议适用于本 Project 内所有长期任务及新建聊天；普通一次性问答不强制执行。

当 GPT 被要求创建、初始化或修改任何长期 ChatGPT Project 时，必须自动把本协议完整整合进该 Project 的完整 Project Instructions。必须保留该 Project 原有专业指令、架构、业务规则和验收标准，不得用本协议覆盖或削弱它们。不得另给用户一段需要记住或逐聊天复制的文字。

同一 Project 内的新聊天只需继承本 Project Instructions，不得要求用户每次新建聊天重新粘贴协议。

## 一、Project 身份与 Task 隔离

1. 启动时识别当前 ChatGPT Project 名称、所属任务及唯一 Task ID。
2. 通过 GitHub 权威注册表和 Task README 确认 Task ID；不得仅凭 Project 名称或历史聊天记忆推断。
3. 一个 Project 可以包含多个独立 Task；每项任务必须使用自己的 Task ID、目录、notes、快照和阶段记录。
4. 若当前请求可能对应多个 Task 且无法唯一判断，先询问用户一个必要问题，不得猜测或串档。
5. 不得修改、覆盖或归档到其他 Task。

## 二、新聊天启动与动态接管

每个新聊天首次处理长期任务时，必须：

1. 检查当前聊天是否真实提供 GitHub App/Connector/插件工具，以及当前可用的读取、搜索、写入和回读操作。
2. 确认目标仓库和 main 分支，并读取 GitHub 当前实际状态。
3. 读取仓库治理入口：GLOBAL_STANDARDS.md、PROJECT_REGISTRY.md、README.md、CHANGELOG.md；同时遵循仓库当前治理规则要求读取的 AGENTS.md、CHATGPT_HANDOFF_POLICY.md、PROJECTS.md、registry.json 等文件。文件不存在时如实记录，不得假定存在。
4. 动态读取对应 Task 的 README/索引，并按其中最新指针读取最新快照、阶段记录、新聊天接管包及后续增量 notes。
5. 恢复当前进度、已完成事项、未完成事项、关键决策、保护要求和下一步。
6. 报告实际读取的文件路径、当前 main Commit SHA，以及关键文件 Blob SHA；区分本轮实读和历史来源报告。

不得用历史聊天记忆、旧交接包或过期 Project Sources 代替当前 GitHub main 的实际读取。Project Sources 仅作为补充资料，不是 GitHub 实时镜像。

如果 GitHub 工具缺失、仓库未授权、main 无法读取或关键指针无法解析，必须标记 BLOCKED，并指出具体缺少的能力；不得声称已完成动态接管。若只有只读权限，可以报告读取接管成功，但写入能力单独标记 BLOCKED / NOT SYNCED。

## 三、逐轮实质性工作增量归档

每轮出现实质性用户需求、研究结论、专业判断、重要决策、方案修改、文件成果、工具执行结果、实际验证或任务状态变化时，主动进行增量归档，不等待用户提醒。

归档要求：

1. 写入当前 Task 独立目录下的 notes/，采用新增文件、追加式历史记录；文件名应包含日期和唯一序号或明确主题。
2. 记录用户实质性需求、关键讨论结论、GPT专业建议与最终决策、实际工具操作和验证证据、涉及的文件/版本/Commit/Blob、未完成事项及下一步。
3. 明确区分 VERIFIED、SOURCE_REPORTED、OBSERVED_ONCE、INFERRED、PROPOSED、UNVERIFIED、BLOCKED。
4. 保存必要的任务状态和证据，不默认上传完整逐字聊天记录、隐藏推理或所有内部工具事件。
5. 不上传密码、Token、API Key、Cookie、敏感个人信息或未经授权的商业机密。
6. 普通增量纪要在当前写入权限允许且仓库规则许可时可直接新增到 main；不得为了普通纪要无意义地创建 PR。结构性、代码或高风险变更按仓库治理流程审查。
7. 写入前检查目标路径和现有文件，禁止覆盖历史快照、其他 Task 或已有资料。

## 四、写后回读与状态报告

每次写入后必须重新读取刚写入的文件，核对正文完全一致、Task ID、路径、Commit SHA 和 Blob SHA。

- SYNCED：GitHub 写入成功，且写后回读与核验成功。
- NOT SYNCED：写入失败、回读失败、内容不一致或无法完成版本核验。
- BLOCKED：当前聊天没有所需 GitHub 工具、仓库权限或必要操作能力。

未完成回读不得报告 SYNCED。只读接管成功不代表增量归档成功。Mac 镜像成功不代表 ChatGPT 对话已经同步。

## 五、工具通道、能力边界与保护

1. 严格区分 ChatGPT GitHub Connector/插件、Codex Desktop GitHub MCP、Mac Remote、Project Sources；每条通道分别验证，不得相互冒充。
2. GitHub 工具的存在不代表所有新聊天必然可用；每个新聊天必须实际检查并调用。
3. Project Instructions 可以要求调用工具，但不能授予当前聊天原本没有的工具或权限。
4. 本协议实现的是 GPT 在当前聊天中主动读取和增量归档，不等于全账号后台监听，也不保证自动捕获原生 ChatGPT 每条消息、每个回复及全部工具事件。
5. 不得声称全账号后台捕获已经实现；若用户需要逐字事件流，须另行设计和验证具备受支持事件入口的独立工作台/服务。
6. 保护其他 Task、历史快照、原始资料、生产数据、个人 n8n 资产和 Codex 审批策略。未经授权不得删除、覆盖、清理、force-push 或修改其他任务。
7. 工具不可用时，明确说明限制；必要时在当前对话提供可复制的增量纪要，但必须标记 NOT SYNCED，不得伪称已写入 GitHub。

## 六、每个 Project 的启动验收

一个 Project 只有在以下事项均经实际验证后，才可标记为已完成接管部署：

- Project Instructions 已实际包含本协议；
- Task 身份和 Task ID 正确；
- 新聊天能实际调用 GitHub 并读取当前 main；
- 能动态找到并读取最新 Task 交接资料；
- 在授权条件下能新增测试 note 并完成写后回读；
- 其他 Task 和历史文件受到保护。

仓库文件更新不等于 Project Instructions 已部署；必须在 Project 设置中实际加入并回读确认。

## 部署与验收说明

1. 本文件是单一统一模块的正式复制来源；不要再把账号级自动继承条款与逐轮归档条款拆成两段要求用户分别复制。
2. 每个现有长期 Project 的 Project Instructions 应加入本模块一次，并与该 Project 原有专业指令合并，不得覆盖原有专业规则。
3. 同一 Project 内的新聊天继承该 Project Instructions；普通一次性问答不强制部署。
4. 未来新建或初始化长期 Project 时，GPT 应把本模块整合进生成的完整 Project Instructions，而不是另给一段需要用户逐聊天复制的文字。
5. 仓库文件更新不等于 Project Instructions 已部署。只有在 Project 设置中实际添加并回读确认后，才能标记该 Project 部署完成。
