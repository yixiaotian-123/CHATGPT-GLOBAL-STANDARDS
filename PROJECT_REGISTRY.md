# 项目与任务注册表

**版本：** 1.3.4  
**更新日期：** 2026-11-24

本文件只登记已知且有证据的项目。未确认的仓库、Task ID、目录不作推断。

| 项目 | Project / Repository | Task ID | 用途 | 当前状态 |
|---|---|---|---|---|
| 全局任务交接中枢｜GLOBAL-HANDOFF-OPS | ChatGPT Project；沿用共享治理仓库，不代表项目专属仓库 | `GLOBAL-HANDOFF-OPS-001` | 全局交接中枢运行能力审计与闭环完善；与 `CHATGPT-GLOBAL-001` 关联但独立 | STAGE31_HANDOFF_ACCEPTANCE_CONDITIONAL（2026-11-24）：当前 Project 为「全局任务交接中枢｜GLOBAL-HANDOFF-OPS」；R28/Stage29 历史归属「全领域专家」保留。用户回传独立新聊天动态接管验收 PASS（SOURCE_REPORTED）。用户报告审计时 Project Sources 共15份、14/15 SHA匹配，唯一旧版为 PROJECT_REGISTRY；该结果为报告时状态，不能替代本轮 Sources 更新后的回读验收。当前 GitHub main Registry 1.3.3 已动态读取，本次以该版本为基础增量更新本 Task 记录；R30、Stage31、R30新聊天包均已建立并回读。Mac 根目录与 Task 目录 Registry/README/CHANGELOG、R30、Stage31、R30包及本地索引已同步并回读 SHA 匹配（VERIFIED）。Project Sources 管理界面尚未刷新 Registry/README/CHANGELOG，且尚未添加 R30/Stage31/R30包；整体迁移仍 CONDITIONAL。GitHub+Mac 显式归档 MVP 可用；Codex MCP P2/P3 沿用 Stage29 历史证据（本阶段未复测）；n8n 暂停上线依赖，既有资产保留。最新快照：`GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-24_R30.md`；最新阶段记录：`STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-24_31_FINAL_NEW_PROJECT_HANDOFF_ACCEPTANCE.md`；完整新聊天包：`GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-24_R30.md` |
| AIVP｜AI电影导演与跨平台视觉制作总监 | `yixiaotian-123/AIFILM-SKILL-001` | `AIVP-AGENT-001` | 电影创作、视觉制作、模型适配与评估 | 六模块治理与九份原始专业文件已导入；ChatGPT Project Sources部署待验收 |
| 匠心Talk｜Bot与n8n团队建设与能力升级 |
| 匠心Talk｜张超元（张校）第一位嘉宾采访与人物内容制作 | ChatGPT Project：匠心Talk｜Grok Bot团队建设与能力升级 | `JT-GUEST-ZCY-001` | 第一位嘉宾独立任务；人物研究、正式采访、拍摄执行、拍后素材与成片策划 | HANDOFF_R01_CREATED：2026-11-19；采访大纲V1.0-R2于2026-11-08正式冻结（以冻结文件为准）；执行准备包V0.1状态PREPARING；四份嘉宾沟通文件及四份独立单页PPT已制作，发送话术与实际采访排期需新对话核实。最新快照：`GLOBAL_HANDOFF_JT-GUEST-ZCY-001_2026-11-19_R01.md`。 |
| 匠心Talk｜雷旭第三位嘉宾采访与人物内容制作 | ChatGPT Project：匠心Talk｜Grok Bot团队建设与能力升级 | `JT-GUEST-LX-001` | 第三位嘉宾独立任务；人物研究、事实核验、故事发现与采访策划 | TARGETED_INTERVIEW_EXECUTION_PACKAGE_READY：2026-11-24；定向深访执行包V0.1及记录模板V0.1已写入GitHub/Mac并回读；实际联系嘉宾、安排访谈、开展深访尚未执行。最新快照：`GLOBAL_HANDOFF_JT-GUEST-LX-001_2026-11-24_R04.md`；阶段记录：`STAGE_RECORD_JT-GUEST-LX-001_2026-11-24_04_INTERVIEW_EXECUTION_PACKAGE.md`；执行包：`雷旭定向深访执行包_V0.1.md`；记录模板：`雷旭定向深访记录模板_V0.1.md`。 |
| 汝山明｜李可明创始人IP与商业增长 | ChatGPT Project：当前可读取Project-backed Sources（本轮已读取02/03/04/05核心文件；完整Sources清单未审计）；Library：`/汝山明｜李可明创始人IP与商业增长`；暂无独立项目仓库 | `RSM-FOUNDER-IP-001` | 李可明真实人物价值、汝山明品牌、客户信任与多业务商业转化研究 | 第二阶段北京市场与「汝醉」案例研究V0.1-R1已完成；创始人深度访谈提纲V0.1-R1已创建并回读，实际访谈尚未进行；当前客户购买路径与经营数据待验证。最新交接：Library `RSM-FOUNDER-IP-001_交接快照_2026-11-15_R1.md`；最新阶段报告：Library `RSM-FOUNDER-IP-001_第二阶段_北京市场与汝醉商业案例研究_V0.1-R1(1).md`；访谈提纲：Library `RSM-FOUNDER-IP-001_李可明创始人深度访谈提纲_V0.1-R1.md` |

## 注册规则

1. 一个项目可包含多个独立任务。
2. Task ID 必须唯一稳定；新任务先查询现有索引，避免重复。
3. 任务登记应包含目标、所属项目、状态、交接路径和最后验证时间。
4. 不因同一 Project 中的多个聊天而合并任务。
5. 不因仓库创建而推断 ChatGPT Project Sources 已部署。
