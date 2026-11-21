# GLOBAL-HANDOFF-OPS-001｜阶段记录22：直连架构调整与可用工作流

- 日期：2026-11-21
- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属Project：全领域专家
- 原对话标题：GPT在Github备份

## 1. 本阶段决策
依据用户在2026-11-21明确要求“执行下一步，直至可以使用”，并指出此前n8n尝试不顺，决定暂停n8n作为上线前置依赖。当前个人n8n、旧工作流、Webhook、Data Tables及历史测试全部保留，不删除、不迁移、不修改。

新主线采用直连架构：
- ChatGPT：任务识别、按需读取GitHub、生成快照/阶段记录、显式触发归档、验收。
- GitHub：权威版本库，保存全局标准、项目注册表、Task快照与阶段记录。
- Mac Remote：本地Task目录镜像、定向读写和回读核验。
- Codex：负责本地工程实现、脚本开发、测试与部署；GitHub MCP可作为增强通道，但在独立读写验收通过前不作为主链路必要条件。
- n8n：暂停，不再作为本任务可用版本的前置依赖；保留全部既有资产。

## 2. 已验证可用能力
VERIFIED：
- ChatGPT当前GitHub连接器可读取私有仓库。
- ChatGPT GitHub写入工具已在隔离测试分支成功创建文件并回读，正文完全一致（阶段记录19）。
- ChatGPT GitHub工具可在main新增交接文件并回读。
- Mac Remote可在Task目录定向读写并回读。
- 本地运行说明明确支持“聊天内显式触发”的GitHub权威归档→本地镜像→索引更新流程。
- 2026-11-21重新读取了Mac运行说明、根索引、Task索引、R20和阶段21，确认当前目录结构及运行说明存在。

## 3. Codex现状与证据边界
- Codex CLI 0.167.0。
- ~/.codex/config.toml中GitHub MCP github已配置，URL为https://api.githubcopilot.com/mcp/，使用环境变量名GITHUB_PAT_TOKEN。
- Codex相关进程中观察到该环境变量名，但未读取秘密值。
- Codex Desktop GitHub MCP只读成功曾由用户于2026-11-19回报，阶段18标记SOURCE_REPORTED。
- 本聊天此前尝试通过Codex CLI非交互调用复验未获得最终工具结果。
- Codex通过GitHub MCP写入与回读仍UNVERIFIED。
- 本阶段不修改Codex配置、不创建或撤销Token、不触碰秘密值。

## 4. 最小可用版本（MVP）定义
用户在一个Task聊天中明确要求“保存交接/阶段归档/生成新聊天接管包”时，执行：
1. 识别并锁定所属Project、Task ID、任务名称及原对话标题。
2. 从GitHub main读取GLOBAL_STANDARDS.md、PROJECT_REGISTRY.md、该Task最新快照及其后阶段记录。
3. 从Mac读取该Task本地索引和相关现场文件；有冲突时标记差异，不覆盖。
4. 形成新增阶段记录；必要时新增滚动快照。每个文件使用新文件名，不覆盖历史。
5. 先通过GitHub工具写入main并回读，核对Task ID、文件名、关键正文和Blob SHA。
6. GitHub写入与回读通过后，通过Mac Remote将同一正文写入Task专属目录并回读。
7. 更新PROJECT_REGISTRY、README或本地索引；更新后再次回读。
8. 输出新聊天接管指令、文件路径、Commit/Blob SHA及各通道证据状态。
9. 若任一环节失败，明确标记GITHUB_WRITE_PENDING、LOCAL_MIRROR_PENDING或INDEX_UPDATE_PENDING，不宣称双端归档完成。

## 5. 不承诺的能力
- 不会自动读取账号所有历史聊天。
- 不会后台监听所有新消息或自动捕捉所有对话事件。
- 不会在没有用户触发或受支持事件机制时自动保存每条聊天。
- 不会自动把GitHub内容同步到ChatGPT Project Sources。
- 新聊天必须通过明确的Task ID/任务名称和GitHub读取机制接管；是否具备工具访问取决于该聊天产品环境，必须实测。
- ChatGPT GitHub连接器与Codex GitHub MCP是不同连接通道，不能混淆证据。

## 6. 本地项目目录现场
- /Users/jitaji/Documents/ChatGPT/GPT在github备份测试 当前只有Git初始化结构；git status显示“尚无提交在master”，没有已确认的业务文件或远程仓库。
- 未在该目录初始化提交、添加remote、修改文件或清理内容。
- 因此Codex工程目录尚未形成可执行应用；本阶段不虚构软件已开发完成。

## 7. 安全和保护
- 不在GitHub或本地归档中保存Token、密码、Cookie、API Key。
- 疑似曾在页面上下文暴露的旧Token应由用户在GitHub安全设置中自行轮换；本阶段未进行撤销或重建。
- 保留所有R01—R20及阶段记录01—21。
- 保留GitHub测试分支，不合并、不删除。
- 不修改个人n8n、其他Task、业务项目目录或生产数据。
- 不执行git clean/reset/force push，不擅自创建提交。

## 8. 下一阶段与最终验收
1. 建立一份简明的“新聊天接管操作卡”和“阶段归档操作卡”，内容严格依据现有GitHub及Mac工具实际能力。
2. 在本聊天完成一次模拟归档演练：新增专用测试阶段记录、GitHub写入回读、Mac镜像回读、索引更新回读；测试文件必须明确标记为测试，不覆盖业务文件。
3. 若Codex MCP后续可运行，单独验证其读写；未通过不阻塞MVP显式归档。
4. 在一个真正新聊天中，执行动态接管验收：读取注册表、发现R21和阶段22、读取Task索引，核对关键事实。未执行前标记UNVERIFIED。
5. 通过后发布MVP使用说明；明确手动触发点和产品能力边界。

## 9. 接管指令
继续Task ID GLOBAL-HANDOFF-OPS-001，所属Project“全领域专家”，原对话标题“GPT在Github备份”。当前架构已调整为ChatGPT GitHub工具 + Mac Remote显式双端归档，Codex负责工程实现；n8n暂停作为上线依赖。先读取GLOBAL_STANDARDS.md、PROJECT_REGISTRY.md、最新快照R21和阶段记录22，再核对Mac本地索引。不要重试旧n8n账户注册，不要修改个人n8n。不要把Codex MCP未验证写成通过。优先完成操作卡、演练和新聊天动态接管验收。
