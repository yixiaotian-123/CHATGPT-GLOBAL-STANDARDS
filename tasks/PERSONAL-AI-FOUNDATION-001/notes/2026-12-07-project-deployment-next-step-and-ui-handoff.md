# PERSONAL-AI-FOUNDATION-001｜Project 部署下一步与 UI 接管记录

- 日期：2026-12-07
- Task ID：PERSONAL-AI-FOUNDATION-001
- ChatGPT Project：个人AI上下文与创作资产基础系统
- 分支：`feat/personal-ai-foundation-001-2026-12-05`
- 写前分支 HEAD：`c99ba57f961c62c12d3dc2e1628adcc6aa9fccb3`
- 最新正式快照：R38，Commit `f05aae0d01140e48f4ca854c65301e5808b64eb7`，Blob `98301555233b307228cd0908f8ef5cad4032e1a1`

## 本轮核验

- VERIFIED：读取账号治理文件 AGENTS.md、CHATGPT_HANDOFF_POLICY.md、PROJECTS.md、registry.json，以及权威 PROJECT_REGISTRY.md；读取 Task README、R38、Project Bootstrap README、Project Instructions V0.1、项目章程、Agent 协作协议、Sources 索引和部署清单。
- VERIFIED：任务分支 HEAD 为 `c99ba57f961c62c12d3dc2e1628adcc6aa9fccb3`。该提交相对 R38 提交仅增加 Task README 的 R38 导航指针；R38 仍是最新完整快照。分支保持独立。
- VERIFIED：Mac Remote 设备在线；本轮只读列出部署暂存目录，确认 9 份 Bootstrap 文件及 verified-local-originals 下四个资料目录存在。
- VERIFIED：本轮可见的本地原件文件名包括：个人上下文库原件；个人素材资产库 README、候选素材目录清单、正式资产索引；专业知识来源登记规则、登记表；个人创作素材总库 README。仅验证目录与文件存在，没有在本轮重新读取个人上下文正文。
- SOURCE_REPORTED（R38）：上述 7 份本地原件此前已逐份回读验证；个人上下文 V0.2-R3 为 APPROVED / FROZEN、正文 437 行；正式素材索引为 0 条数据记录。
- BLOCKED（继承 R38）：Work 浏览器对 ChatGPT Project 页面访问受阻；现有 Project Instructions 无法读取；Project Sources 上传 0 份；项目内读取验收未执行。本轮没有对 ChatGPT Project 产生任何写入。
- VERIFIED：权威 main 的 PROJECT_REGISTRY.md 仍保留旧状态“当前 Project：全领域专家、目标独立 Project 创建待验收”，与 R38 所记录的独立 Project 已存在状态不一致。该主注册表尚未更新；不在本轮擅自修改 main。
- VERIFIED：Task README 的顶部 Project 字段仍写“全领域专家”；R38 记录的目标独立 Project 已存在。该导航元数据待 Project UI 验收后单独纠正，避免在实际 Project 身份尚未完成 UI 回读前提前改写。

## 专业判断与下一步

1. 目前不需要重复恢复原件或重新整理 Mac 暂存目录。下一步应在 ChatGPT 原生 UI 中完成 Project 部署。
2. 先由用户打开目标 Project 的设置，复制现有 Instructions 内容供 GPT 对照；在检查前不得覆盖。GPT 对比现有规则与 `PROJECT_INSTRUCTIONS_V0.1.md`，输出保留原有有效条款的合并稿。
3. 用户保存合并后的 Project Instructions 后，重新打开设置并回读确认；保存动作和回读动作分别记录。
4. 建议首批 Project Sources 先部署 7 份核心资料：项目章程与总体架构 V0.1、Agent 协作协议 V0.1、冻结个人上下文 V0.2-R3、专业知识来源登记规则 V0.1、专业知识来源登记表 V0.1、个人素材资产库 README、候选素材目录清单。物理素材库 README 可作为第二批补充；正式资产索引当前 0 条数据记录，可暂缓；747 条候选知识清单及重复报告暂不批量上传，待用户决定。
5. 不建议把过时的 `PROJECT_SOURCES_INDEX_V0.1.md`、旧 `NEW_CHAT_HANDOFF_R34/R35.md` 或含有“Project 未创建/个人上下文未找到”旧状态的 Bootstrap README 当作当前 Sources 上传。它们保留为历史部署证据即可。
6. `AGENTS.md` 属于 Antigravity/Codex 工作区规则入口，不等同于 ChatGPT Project Source；须在实际工作区打开后单独验证加载。
7. Project Sources 上传后，在该 Project 的新聊天中逐项抽读章程、个人上下文版本、专业来源登记和素材目录清单；未抽读成功前不得标记 PROJECT_SOURCE_VERIFIED。
8. UI 部署验收完成后，再受控更新 Task README 和 main 的权威 PROJECT_REGISTRY.md，记录新 Project 身份；保留分支隔离，不合并/变基/强推。

## 当前状态

- Project Instructions：BLOCKED / NOT_DEPLOYED
- Project Sources：BLOCKED / 0 uploaded
- Project 内读取测试：NOT RUN
- Mac 暂存材料：本轮目录存在性 VERIFIED；原件内容完整性沿用 R38 的 SOURCE_REPORTED / VERIFIED_LOCAL 记录
- GitHub Task Hub：本轮增量记录待写后回读
