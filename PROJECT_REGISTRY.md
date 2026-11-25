# 项目与任务注册表

**版本：** 1.4.0  
**更新日期：** 2026-11-25

本文件只登记已知且有证据的项目。未确认的仓库、Task ID、目录不作推断。

| 项目 | Project / Repository | Task ID | 用途 | 当前状态 |
|---|---|---|---|---|
| 全局任务交接中枢｜GLOBAL-HANDOFF-OPS | ChatGPT Project；沿用共享治理仓库，不代表项目专属仓库 | `GLOBAL-HANDOFF-OPS-001` | 全局交接中枢运行能力审计与闭环完善；与 `CHATGPT-GLOBAL-001` 关联但独立 | STAGE32_SOURCES_AND_MAC_MIRROR_VERIFIED_CONDITIONAL（2026-11-24）：当前 Project 为「全局任务交接中枢｜GLOBAL-HANDOFF-OPS」；R28/Stage29 历史归属「全领域专家」保留。独立新聊天动态接管验收由用户回传 PASS（SOURCE_REPORTED），本阶段未在当前聊天重复执行。当前 Project Sources清理旧版后列出18份文件，逐项与 GitHub main 递归 Tree Blob SHA 比对为18/18匹配（VERIFIED；该审计点早于R34/Stage35及本轮导航文件更新）；旧版 Registry 1.2.8 Blob SHA `5681df88ea83d422013deda9370124c8bc03b66f` 已不在当前 Sources 清单及 main Tree 中。Mac 根目录与 Task 目录 Registry/README/CHANGELOG、R30、Stage31、R30新聊天包Registry/README/CHANGELOG及R31、Stage32、R31新聊天包共6份最新文件已在Mac根目录与Task目录对应位置完成镜像，逐项git hash-object回读与GitHub main Blob SHA一致（VERIFIED）；两份本地索引已更新并回读；根目录与 Task 本地索引已按当前 main 与最新 Stage32 更新并回读。整体状态保持 CONDITIONAL，仅因独立新聊天验收证据为 SOURCE_REPORTED，尚未在本轮直接复测。GitHub+Mac 显式归档 MVP 可用；Codex MCP P2/P3 沿用 Stage29 历史 VERIFIED（本阶段未复测）；n8n 暂停上线依赖，既有资产保留。最新快照：`tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-25_R34.md`；最新阶段记录：`tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-25_35_LAUNCHD_DIRTY_GUARD_VERIFICATION.md`；完整新聊天包：`tasks/GLOBAL-HANDOFF-OPS-001/snapshots/GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-25_R34.md`  R34 / Stage35（2026-11-25）：ChatGPT GitHub当前连接的create/update/commit/read-back已在独立测试分支VERIFIED；Mac GitHub CLI已登录，独立main镜像及launchd 900秒定时任务已部署，RunAtLoad与约15分钟后的一次定时运行已观察到；dirty-worktree保护实测退出码16且未修改镜像。新main Commit的定时自动拉取仍待批准合并后验收；全账号ChatGPT UI聊天后台捕获NOT IMPLEMENTED。Task Hub结构与R32–R34交接记录位于feature branch `feat/ai-task-hub-bootstrap-2026-11-25`，尚未合并main；`registry.json`仍为shadow，PROJECT_REGISTRY继续作为迁移期权威人工索引。最新快照、阶段记录和新聊天包见 `tasks/GLOBAL-HANDOFF-OPS-001/snapshots/`。 | |
| AIVP｜AI电影导演与跨平台视觉制作总监 | `yixiaotian-123/AIFILM-SKILL-001` | `AIVP-AGENT-001` | 电影创作、视觉制作、模型适配与评估 | 六模块治理与九份原始专业文件已导入；ChatGPT Project Sources部署待验收 |
| AI自动剪辑｜专业 Skill 与真实商业影片实战验证 | ChatGPT Project：AI自动剪辑项目；本地工作区：`/Users/jitaji/Documents/ChatGPT/AI自动剪辑项目`；共享治理归档仓库，不代表业务代码仓库 | `AI-AUTO-EDIT-V2-001`（PROVISIONAL，待用户确认） | 专业剪辑 Skill 整合、成熟方案复用、真实完整商业影片端到端实战验证 | HANDOFF_R01_CREATED：2026-11-24；Skill Professional Edition 1.0 文档已整合，尚未完成完整真实影片实战验收；十周年盛典素材为待授权分析的商业基准候选。快照：`GLOBAL_HANDOFF_AI-AUTO-EDIT-V2-001_2026-11-24_R01.md`；阶段：`STAGE_RECORD_AI-AUTO-EDIT-V2-001_2026-11-24_01_BASELINE_RESET_AND_COMMERCIAL_BENCHMARK_DISCOVERY.md`。 |
| 匠心Talk｜Bot与n8n团队建设与能力升级 |
| 匠心Talk｜张超元（张校）第一位嘉宾采访与人物内容制作 | ChatGPT Project：匠心Talk｜Grok Bot团队建设与能力升级 | `JT-GUEST-ZCY-001` | 第一位嘉宾独立任务；人物研究、正式采访、拍摄执行、拍后素材与成片策划 | HANDOFF_R01_CREATED：2026-11-19；采访大纲V1.0-R2于2026-11-08正式冻结（以冻结文件为准）；执行准备包V0.1状态PREPARING；四份嘉宾沟通文件及四份独立单页PPT已制作，发送话术与实际采访排期需新对话核实。最新快照：`GLOBAL_HANDOFF_JT-GUEST-ZCY-001_2026-11-19_R01.md`。 |
| 匠心Talk｜雷旭第三位嘉宾采访与人物内容制作 | ChatGPT Project：匠心Talk｜Grok Bot团队建设与能力升级 | `JT-GUEST-LX-001` | 第三位嘉宾独立任务；人物研究、事实核验、正式采访策划与拍摄筹备 | FORMAL_INTERVIEW_OUTLINE_V1_2_DRAFT_READY：2026-11-24；两份录音转写与人物故事策划编剧方法V0.1.2已用于V1.2专业审稿；14个主问题、三条候选故事路线；V1.2待用户审定。R08快照及阶段记录08已归档。拍摄安排仍待落实。 |
| 汝山明｜李可明创始人IP与商业增长 | ChatGPT Project：当前可读取Project-backed Sources（本轮已读取02/03/04/05核心文件；完整Sources清单未审计）；Library：`/汝山明｜李可明创始人IP与商业增长`；暂无独立项目仓库 | `RSM-FOUNDER-IP-001` | 李可明真实人物价值、汝山明品牌、客户信任与多业务商业转化研究 | 第二阶段北京市场与「汝醉」案例研究V0.1-R1已完成；创始人深度访谈提纲V0.1-R1已创建并回读，实际访谈尚未进行；当前客户购买路径与经营数据待验证。最新交接：Library `RSM-FOUNDER-IP-001_交接快照_2026-11-15_R1.md`；最新阶段报告：Library `RSM-FOUNDER-IP-001_第二阶段_北京市场与汝醉商业案例研究_V0.1-R1(1).md`；访谈提纲：Library `RSM-FOUNDER-IP-001_李可明创始人深度访谈提纲_V0.1-R1.md` 2026-11-24已完成GitHub显式增量归档（VERIFIED）：内容战略与制作兑现底线快照 `GLOBAL_HANDOFF_RSM-FOUNDER-IP-001_2026-11-24_R01.md`；阶段记录 `STAGE_RECORD_RSM-FOUNDER-IP-001_2026-11-24_01_CONTENT_STRATEGY_HANDOFF_AND_GITHUB_ARCHIVE.md`。当前优先品牌号内容差异化证据矩阵（PROPOSED/尚未完成）；2026-11-12历史交接仍保留。未验证Mac/Project Sources同步与实时后台同步。 |

## 注册规则

1. 一个项目可包含多个独立任务。
2. Task ID 必须唯一稳定；新任务先查询现有索引，避免重复。
3. 任务登记应包含目标、所属项目、状态、交接路径和最后验证时间。
4. 不因同一 Project 中的多个聊天而合并任务。
5. 不因仓库创建而推断 ChatGPT Project Sources 已部署。
