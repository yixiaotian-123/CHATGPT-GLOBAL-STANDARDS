# 项目与任务注册表

**版本：** 1.1.3  
**更新日期：** 2026-11-15

本文件只登记已知且有证据的项目。未确认的仓库、Task ID、目录不作推断。

| 项目 | Project / Repository | Task ID | 用途 | 当前状态 |
|---|---|---|---|---|
| 全领域专家 | ChatGPT Project；本任务使用共享治理仓库，不代表项目专属仓库 | `GLOBAL-HANDOFF-OPS-001` | 全局交接中枢运行能力审计与闭环完善；与 `CHATGPT-GLOBAL-001` 关联但独立 | V1.0基础闭环保持FROZEN WITH LIMITATIONS；Codex Desktop隔离MCP探针已建立，active=false。阶段10官方文档核验：Test URL仅在监听时注册，Production URL在发布时注册；Instance-level MCP客户端共享工作流集合，不能按客户端隔离。下一步需用户明确批准临时发布唯一只读探针，验证Production resource metadata及audience后立即停用。未注册OAuth客户端、未授权、未获取Token。最新快照：`GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-15_R11.md`；最新阶段记录：`STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-15_10_PRODUCTION_RESOURCE_DISCOVERY.md` |
| AIVP｜AI电影导演与跨平台视觉制作总监 | `yixiaotian-123/AIFILM-SKILL-001` | `AIVP-AGENT-001` | 电影创作、视觉制作、模型适配与评估 | 六模块治理与九份原始专业文件已导入；ChatGPT Project Sources部署待验收 |
| 匠心Talk｜Bot与n8n团队建设与能力升级 | `yixiaotian-123/jiangxintalk-grok-knowledge` | 具体任务按该仓库既有索引确认 | 独立知识与自动化工作流 | 已有知识库；保持独立，不混入AIVP |
| 汝山明｜李可明创始人IP与商业增长 | ChatGPT Project（待用户创建）；Library：`/汝山明｜李可明创始人IP与商业增长`；暂无独立项目仓库 | `RSM-FOUNDER-IP-001` | 李可明真实人物价值、汝山明品牌、客户信任与多业务商业转化研究 | 交接资料包已建立并回读；ChatGPT Project 与 Project Sources 尚待用户在界面创建/部署；最新交接：`RSM-FOUNDER-IP-001_HANDOFF_2026-11-12.md`；最新来源与交接文件位于Library专属目录 |

## 注册规则

1. 一个项目可包含多个独立任务。
2. Task ID 必须唯一稳定；新任务先查询现有索引，避免重复。
3. 任务登记应包含目标、所属项目、状态、交接路径和最后验证时间。
4. 不因同一 Project 中的多个聊天而合并任务。
5. 不因仓库创建而推断 ChatGPT Project Sources 已部署。
