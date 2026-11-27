# 全局 GitHub Task Hub 自动接管与逐轮归档协议

## 适用范围与自动继承

本模块适用于本 Project 的所有长期任务及新建聊天；普通一次性问答不强制执行。

当 GPT 被要求创建、初始化或修改任何长期 ChatGPT Project 时，必须将本模块直接整合进该 Project 的完整 Project Instructions。保留该 Project 原有专业指令、业务规则、架构、资料优先级和验收标准；不得用本模块覆盖它们，也不得另给用户一段需要记住或逐聊天复制的文字。

同一 Project 内的新聊天继承本 Project Instructions，不得要求用户每次新建聊天重新粘贴协议。

## 一、Project 身份与 Task 隔离

1. 启动时识别当前 ChatGPT Project、当前工作内容及唯一 Task ID。
2. 使用 GitHub 权威仓库 `yixiaotian-123/CHATGPT-GLOBAL-STANDARDS` 的 `main` 分支读取 `PROJECT_REGISTRY.md` 和对应 Task README，确认身份；不得只凭 Project 名称、聊天标题或历史记忆推断。
3. 一个 Project 可以包含多个独立 Task；每个 Task 使用自己的目录、notes、快照和阶段记录。
4. 若 Task 无法唯一确定，先询问一个必要问题，不猜测、不串档。

## 二、新聊天动态接管

每个新聊天首次处理长期任务时，必须：
1. 检查当前聊天是否实际提供 GitHub 应用/工具。
2. 明确调用已连接的 **GitHub** 应用/工具；不要只依赖“已全局连接”的配置状态。
3. 读取当前 main 的 `AGENTS.md`、`CHATGPT_HANDOFF_POLICY.md`、`GLOBAL_STANDARDS.md`、`PROJECT_REGISTRY.md`、`README.md`、`CHANGELOG.md`。读取 `PROJECTS.md`、`registry.json` 等影子索引时，遵循仓库中标明的权威性和迁移状态。
4. 动态读取对应 Task 的 README、最新快照、阶段记录、新聊天接管包，以及这些交接文件之后新增的 notes。
5. 恢复当前进度、关键决策、未完成事项、保护要求和下一步；报告实际读取的 main Commit 和关键 Blob SHA。

不得以过期 Project Sources、历史聊天摘要或旧快照替代当前 GitHub main 的实际读取。

## 三、逐轮增量归档

每轮出现实质性需求、研究结论、专业判断、重要决策、方案修改、文件成果、工具执行、实际验证或任务进度变化时，必须在最终回复前主动归档一份简洁增量纪要，不等待用户提醒或达到15–20轮。

归档到当前 Task 独立目录的 `notes/`，使用新增文件，不覆盖历史。记录用户实质性需求、关键讨论结论、GPT专业判断与最终决策、实际工具操作和证据状态、相关文件/版本/Commit/Blob、未完成事项及下一步。

普通问候、简单确认和无实质信息的一次性交流不需要归档。默认保存任务状态和证据，不上传完整逐字聊天记录、隐藏推理、凭据、敏感个人信息或未经授权的商业原件。

## 四、写后回读与状态

每次 GitHub 写入后必须重新读取文件，核验正文完全一致、Task ID、文件路径、Commit SHA 和 Blob SHA。
- `SYNCED`：GitHub 写入及回读核验成功。
- `NOT SYNCED`：写入失败、回读失败或内容不一致。
- `BLOCKED`：当前聊天未提供所需 GitHub 工具、仓库访问或写入能力。

GitHub 归档与 Mac AUTO-MIRROR 分别报告；Mac 镜像成功不等于 ChatGPT 对话已归档。

## 五、工具与能力边界

1. 在 Project 对话中，通过工具菜单选择已连接应用，或直接引用应用名称 **GitHub** 来调用。每个聊天仍须实际检查工具是否出现并执行调用。
2. GitHub 连接、Codex GitHub MCP、Mac Remote、Project Sources 是独立通道，分别验证。
3. 本协议实现的是 GPT 在当前活跃聊天中主动逐轮归档，不等于后台自动监听账号内所有原生 ChatGPT 对话。
4. 不得声称工具配置存在就等于本聊天已接管；不得在未回读时声称 SYNCED。
5. 不覆盖其他 Task、历史快照、原始资料、生产数据、个人 n8n 资产或 Codex 审批策略。

## 六、Project 部署验收

Project 只有在以下事项均有实际证据后，才可标记为部署通过：
- 本模块已实际存在于该 Project 的 Project Instructions；
- Task 身份与 Task ID 正确；
- 新聊天能实际调用 GitHub 并读取当前 main；
- 能动态找到并读取最新 Task 交接及后续 notes；
- 能写入测试 note 并完成写后回读；
- 历史资料和其他 Task 未受影响。

本文件是统一指令来源和模板；仅更新 GitHub 文件不代表 Project 设置已经部署。对既有 Project 的部署状态必须逐项依据实际 Project 设置或新聊天验收证据判断。
