# 项目与任务注册表

**版本：** 1.0.7  
**更新日期：** 2026-11-11

本文件只登记已知且有证据的项目。未确认的仓库、Task ID、目录不作推断。

| 项目 | Project / Repository | Task ID | 用途 | 当前状态 |
|---|---|---|---|---|
| 全领域专家 | ChatGPT Project；本任务使用共享治理仓库，不代表项目专属仓库 | `GLOBAL-HANDOFF-OPS-001` | 全局交接中枢运行能力审计与闭环完善；与 `CHATGPT-GLOBAL-001` 关联但独立 | V1.0基础交接闭环保持FROZEN WITH LIMITATIONS。V1.5事件接收试点已建立独立n8n目录、Data Table和未发布工作流；单线程有效事件登记、无效事件拦截、重复事件抑制测试通过。OAuth2真实HTTP认证、并发原子幂等、人工审批及GitHub/Mac归档尚未实现。最新快照：`GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-11_R05.md`；最新阶段记录：`STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-11_04_V15_EVENT_INTAKE.md` |
| AIVP｜AI电影导演与跨平台视觉制作总监 | `yixiaotian-123/AIFILM-SKILL-001` | `AIVP-AGENT-001` | 电影创作、视觉制作、模型适配与评估 | 六模块治理与九份原始专业文件已导入；ChatGPT Project Sources部署待验收 |
| 匠心Talk｜Bot与n8n团队建设与能力升级 | `yixiaotian-123/jiangxintalk-grok-knowledge` | 具体任务按该仓库既有索引确认 | 独立知识与自动化工作流 | 已有知识库；保持独立，不混入AIVP |

## 注册规则

1. 一个项目可包含多个独立任务。
2. Task ID 必须唯一稳定；新任务先查询现有索引，避免重复。
3. 任务登记应包含目标、所属项目、状态、交接路径和最后验证时间。
4. 不因同一 Project 中的多个聊天而合并任务。
5. 不因仓库创建而推断 ChatGPT Project Sources 已部署。
