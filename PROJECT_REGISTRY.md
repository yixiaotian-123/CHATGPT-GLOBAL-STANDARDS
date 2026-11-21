# 项目与任务注册表

**版本：** 1.2.6  
**更新日期：** 2026-11-21

本文件只登记已知且有证据的项目。未确认的仓库、Task ID、目录不作推断。

| 项目 | Project / Repository | Task ID | 用途 | 当前状态 |
|---|---|---|---|---|
| 全领域专家 | ChatGPT Project；本任务使用共享治理仓库，不代表项目专属仓库 | `GLOBAL-HANDOFF-OPS-001` | 全局交接中枢运行能力审计与闭环完善；与 `CHATGPT-GLOBAL-001` 关联但独立 | ARCHITECTURE_ADJUSTED（2026-11-21）：ChatGPT GitHub工具 + Mac Remote显式双端归档；Codex负责工程实现，GitHub MCP为可选增强通道；n8n暂停作为上线依赖，既有个人实例和历史资产保留。Codex Desktop GitHub MCP只读连接验收于2026-11-19由用户回传通过（SOURCE_REPORTED）；本聊天GitHub连接器独立回读核心文件（VERIFIED）。ChatGPT GitHub连接器独立分支写入/回读于2026-11-20验证通过（VERIFIED）；Codex Desktop GitHub MCP运行时凭据继承、仓库访问与写入仍UNVERIFIED；Fine-grained PAT页面权限编辑未完成。n8n独立实例仍阻塞于缺少真正不同的注册邮箱；当前个人实例与现有工作流未在本阶段操作。当前可用范围：显式触发的GitHub + Mac双端归档MVP；后台全聊天监听未实现。Codex MCP独立复验和新聊天动态接管仍待验收。最新快照：`GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-21_R25.md`；最新阶段记录：`STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-21_26_P0_LOCAL_INDEX_RECONCILIATION_AND_HANDOFF.md`；完整新聊天包：`GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-21_R25.md` |
| AIVP｜AI电影导演与跨平台视觉制作总监 | `yixiaotian-123/AIFILM-SKILL-001` | `AIVP-AGENT-001` | 电影创作、视觉制作、模型适配与评估 | 六模块治理与九份原始专业文件已导入；ChatGPT Project Sources部署待验收 |
| 匠心Talk｜Bot与n8n团队建设与能力升级 |
| 匠心Talk｜张超元（张校）第一位嘉宾采访与人物内容制作 | ChatGPT Project：匠心Talk｜Grok Bot团队建设与能力升级 | `JT-GUEST-ZCY-001` | 第一位嘉宾独立任务；人物研究、正式采访、拍摄执行、拍后素材与成片策划 | HANDOFF_R01_CREATED：2026-11-19；采访大纲V1.0-R2于2026-11-08正式冻结（以冻结文件为准）；执行准备包V0.1状态PREPARING；四份嘉宾沟通文件及四份独立单页PPT已制作，发送话术与实际采访排期需新对话核实。最新快照：`GLOBAL_HANDOFF_JT-GUEST-ZCY-001_2026-11-19_R01.md`。 | `yixiaotian-123/jiangxintalk-grok-knowledge` | 具体任务按该仓库既有索引确认 | 独立知识与自动化工作流 | 已有知识库；保持独立，不混入AIVP |
| 汝山明｜李可明创始人IP与商业增长 | ChatGPT Project：当前可读取Project-backed Sources（本轮已读取02/03/04/05核心文件；完整Sources清单未审计）；Library：`/汝山明｜李可明创始人IP与商业增长`；暂无独立项目仓库 | `RSM-FOUNDER-IP-001` | 李可明真实人物价值、汝山明品牌、客户信任与多业务商业转化研究 | 第二阶段北京市场与「汝醉」案例研究V0.1-R1已完成；创始人深度访谈提纲V0.1-R1已创建并回读，实际访谈尚未进行；当前客户购买路径与经营数据待验证。最新交接：Library `RSM-FOUNDER-IP-001_交接快照_2026-11-15_R1.md`；最新阶段报告：Library `RSM-FOUNDER-IP-001_第二阶段_北京市场与汝醉商业案例研究_V0.1-R1(1).md`；访谈提纲：Library `RSM-FOUNDER-IP-001_李可明创始人深度访谈提纲_V0.1-R1.md` |

## 注册规则

1. 一个项目可包含多个独立任务。
2. Task ID 必须唯一稳定；新任务先查询现有索引，避免重复。
3. 任务登记应包含目标、所属项目、状态、交接路径和最后验证时间。
4. 不因同一 Project 中的多个聊天而合并任务。
5. 不因仓库创建而推断 ChatGPT Project Sources 已部署。
