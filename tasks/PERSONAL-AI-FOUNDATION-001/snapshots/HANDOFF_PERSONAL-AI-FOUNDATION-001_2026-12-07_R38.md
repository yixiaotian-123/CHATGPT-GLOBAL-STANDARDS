# PERSONAL-AI-FOUNDATION-001｜独立 ChatGPT Project 部署交接 R38

- 任务及独立 ChatGPT Project：个人AI上下文与创作资产基础系统。
- 本轮对话：部署个人AI项目。上一版 R37 所记原始对话标题仍为未提供。
- 最后验证日期：2026-12-07（Asia/Shanghai）。
- 分支：`feat/personal-ai-foundation-001-2026-12-05`。本轮写前 HEAD `038cd22d153e86dbc8dfc85a448877779d655255`，与 main 比较为 DIVERGED（领先 223，落后 120）。本轮只在任务分支追加交接，保留分叉历史。
- 继承 [R37](HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-06_R37.md) 的历史验证、保护要求及暂停事项。以下以本轮证据更新独立 Project 和原件恢复状态。

## 最终目标与当前主线

建立用户控制、本地优先的个人AI创作基础系统，覆盖个人上下文、影视素材、专业知识、Skill 注册与路由、GPT/Codex/Antigravity 接入及真实创作验证。当前主线为独立 ChatGPT Project 的设置与来源部署，沿用原 Task ID。

## 实际核验与阻断

| 项目 | 证据状态 | 结果 |
|---|---|---|
| 独立 Project 存在 | VERIFIED | 当前会话的 Project 元数据与已连接浏览器的项目内标签页对应。R37 中“未创建”已过时。 |
| 现有 Project Instructions 和设置 | BLOCKED / UNVERIFIED | 浏览器的站点访问策略拦截 ChatGPT 项目页面的读取与操作。既有指令无法检查。本轮对项目设置进行了零写入。 |
| Project Sources 添加与项目内读取 | BLOCKED | 进入本轮时当前 Project 的来源元数据为 0 个文件。本轮上传 0 份，项目内读取测试未执行。 |
| GitHub 部署包原件 | VERIFIED | 基线提交上的 project-bootstrap 9/9 原始文件已取得，复制到 Mac 的任务专用暂存目录后逐文件回读并匹配 Git Blob SHA。Instructions V0.1 原件 9,155 字节，Blob `78e277bca67dc107cf17afe12b143f99c0b55c0d`，状态为已备妥，保存待执行。 |
| 个人上下文 V0.2-R3 | VERIFIED_LOCAL / PROJECT_DEPLOYMENT_BLOCKED | 外置素材盘上的正式原件 `01_个人上下文库/个人上下文库.md` 已找回。正文 437 行，标题与 APPROVED / FROZEN 状态核对完成，Mac 私有暂存副本逐字节回读一致。R2 历史候选与 V0.2 原文仍保留。 |
| 原始影视素材库 | VERIFIED_LOCAL / PROJECT_DEPLOYMENT_BLOCKED | 已找回原物理库根目录（11 个直接子目录）与原素材库 README、正式资产索引、目录候选清单及物理库 README。候选清单 28 条，正式资产索引 0 条数据记录。媒资原件留在原盘，仅文档作本机暂存。 |
| 专业知识来源原件 | VERIFIED_LOCAL / PROJECT_DEPLOYMENT_BLOCKED | 原登记规则 66 行、登记表 5 条记录已找到，表的 SHA-256 与 R33 记录相符。登记为引用，专业 Task 原文继续由各自 Task 管理。 |

Mac Remote 本轮可用。原件验证和暂存均在本机完成，7/7 份本地原件文档已回读，未向公开 Task Hub 写入私人正文、素材、盘路径或私有来源清单。工作区加载、Agent 接入与真实创作验证未在本轮验收。

## 项目恢复时的首批来源

- 设置栏使用 `PROJECT_INSTRUCTIONS_V0.1.md`。先实际读取现有设置，保留有效规则，在无冲突内容基础上保存并重新打开核对。
- 从 GitHub 部署包优先添加 `PROJECT_CHARTER_ARCHITECTURE_V0.1.md` 和 `AGENT_COLLABORATION_PROTOCOL_V0.1.md`。
- 从已验证的本地原件添加冻结版个人上下文、专业知识来源规则与登记表、素材库的 README 和目录候选清单。物理库 README 与正式索引按项目检索需要加入。添加私人资料前核对 Project 的访问范围。
- GitHub 的旧来源索引与 R34/R35 快照保留历史证据。其中原件未找到与 Project 未创建的旧状态以本 R38 为准。直接可用的创建后状态优先采用本 R38。
- 保存后在 Project Sources 确认每份文件实际列出，再开项目内新对话按文件名抽读，至少验证章程、个人上下文版本与素材索引。素材原视频、授权未明的第三方包、未完成下载和其他 Task 资料继续留在原有位置。

## 保护与接管

保留 R37、冻结资料、用户暂停的 CB-04 与未完成笔刷下载、已跳过的 VFX-011、其他 Task 的资料和所有既有本地未提交成果。不得对分叉分支合并、变基或强制推送。下次继续同一 Project 和 Task ID，先回读 R38、R37 及各自阶段记录。具备访问 Project 页面的权限后从设置检查开始，优先复用已经核验的文件，完成保存、上传、项目内读取测试和 GitHub 增量回读。
