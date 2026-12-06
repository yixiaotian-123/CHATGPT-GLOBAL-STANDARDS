# PERSONAL-AI-FOUNDATION-001｜独立 ChatGPT Project 部署包

- Task ID：PERSONAL-AI-FOUNDATION-001
- 正式任务名称：个人AI上下文与创作资产基础系统
- 目标 ChatGPT Project 名称：个人AI上下文与创作资产基础系统
- Project 状态：PROPOSED / READY_FOR_USER_UI_CREATION / NOT_CREATED
- Task Hub 分支：`feat/personal-ai-foundation-001-2026-12-05`
- 版本：Bootstrap Package V0.1
- 日期：2026-12-06

## 本部署包的目的

把整个个人AI创作基础设施作为一个总项目建立，不把文案知识库、素材库、Skill或任何单一分支误设为总项目。沿用原 Task ID，不新建替代 Task。

## 文件清单

1. `PROJECT_INSTRUCTIONS_V0.1.md`：粘贴到 ChatGPT Project 的 Instructions。
2. `PROJECT_CHARTER_ARCHITECTURE_V0.1.md`：总目标、六大模块、系统边界和验收。
3. `AGENTS.md`：Antigravity / Codex 项目工作区共享规则。
4. `AGENT_COLLABORATION_PROTOCOL_V0.1.md`：GPT、Antigravity、Codex协作职责与交接方式。
5. `PROJECT_SOURCES_INDEX_V0.1.md`：Project Sources建议清单、来源状态及缺口。
6. `NEW_CHAT_HANDOFF_R34.md`：历史新聊天接管资料，保留不覆盖。
7. `NEW_CHAT_HANDOFF_R35.md`：最新新聊天接管资料。
8. `DEPLOYMENT_CHECKLIST_V0.1.md`：ChatGPT Project与本地Agent部署验收清单。

## 当前可验证状态

- GitHub Task Hub：已有Task README、R36快照、专业来源登记和本轮纠偏记录。
- Mac Remote：设备曾显示Online，但本轮后续请求超时；最新调用返回当前无设备在线，最后心跳约16分钟前。
- Antigravity规则：官方文档确认工作区可读取根目录 `AGENTS.md`；本部署包提供该文件，但尚未在Antigravity应用中打开工作区或确认规则加载。
- 本地工作区目录创建请求超时，目录存在性及文件写入均未验证；不得据此宣称本地部署完成。
- ChatGPT原生Project：当前连接没有创建Project、编辑Project Instructions或添加Project Sources的专用操作；必须由用户在ChatGPT界面完成这些步骤。
- Project Sources：尚未部署。
- 个人上下文V0.2-R3：历史Task记录报告已批准冻结，但本轮在可访问的Mac目录和当前Library搜索中未找到原文件；不得用记忆重建替代原件。

## 使用顺序

1. 用户在ChatGPT中创建独立Project，名称使用本包中的目标名称。
2. 将 `PROJECT_INSTRUCTIONS_V0.1.md` 完整粘贴到Project Instructions。
3. 按 `PROJECT_SOURCES_INDEX_V0.1.md` 添加核心Sources；只添加已可取得且权限清楚的文件。
4. 将本工作区目录作为Antigravity workspace打开，确认根目录 `AGENTS.md` 已加载。
5. 在新Project的第一个聊天中粘贴 `NEW_CHAT_HANDOFF_R35.md` 或让GPT按Task ID动态接管。
6. 逐项完成验收清单。任何未做的步骤保持 NOT_DEPLOYED / BLOCKED。

## 重要边界

- 本包是总项目部署候选，不代表六大模块均已完成。
- 不把747份候选文件清单视为747份已审查知识。
- 不把文件登记、Sources上传、Skill安装、Agent可访问和真实创作能力验证混为一谈。
- 不修改或覆盖其他Task的专业Skill、原始资料、Project Instructions或工作区。


## Latest new-chat handoff
- Use `NEW_CHAT_HANDOFF_R35.md` for a concise fresh-chat start.
- The cumulative full snapshot is `tasks/PERSONAL-AI-FOUNDATION-001/snapshots/HANDOFF_PERSONAL-AI-FOUNDATION-001_2026-12-06_R36.md` in the Task Hub branch.
