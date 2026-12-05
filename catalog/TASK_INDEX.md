# Task Index｜当前仓库任务导航 V1.6

- Task ID（索引维护）：GLOBAL-HANDOFF-OPS-001
- 仓库：`yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`
- 分支：`main`
- 索引日期：2026-12-05
- 文件树基线：`3cf95679bbc86fecf58c1bec7118fa647be0b5f9`（本次索引同步当前 main 的增量文件）
- 统计口径：仅统计 `tasks/<TASK-ID>/` 目录内的文件；不包含根目录旧档案、`jiangxintalk-os/`、其他仓库或 Project Sources。

## 1. 总览

| 指标 | 当前值 |
|---|---:|
| Task 目录 | 12 |
| Task 目录文件（本次更新后） | 543 |
| 有 Task README | 10 |
| 缺少 Task README | 2 |
| 在权威 `PROJECT_REGISTRY.md` 中找到记录 | 10/12 |
| 在影子 `registry.json` 中找到记录 | 6/12 |

权威注册表为 `PROJECT_REGISTRY.md`（当前版本 1.4.65，2026-12-05）。`PROJECTS.md` 和 `registry.json` 明确属于影子/过渡导航，不得替代权威注册表。

## 2. Task 目录清单

| Task ID | 项目/任务 | 文件数 | README | 权威注册表 | 入口 |
|---|---|---:|---|---|---|
| `AI-SKILL-COMMERCE-001` | AI Skill 产品商业化与创新研发 | 23 | 有 | NOT FOUND | [Task README](../tasks/AI-SKILL-COMMERCE-001/README.md)；REGISTRY_ENTRY_MISSING |
| `COMMERCIAL-FILM-CONTENT-001` | 商业短片内容框架、商业目标、故事策划与文案创作 | 81 | 有 | FOUND | [Task README](../tasks/COMMERCIAL-FILM-CONTENT-001/README.md)；REGISTERED |
| `GLOBAL-HANDOFF-OPS-001` | 全局任务交接中枢运行能力审计与闭环完善 | 112 | 有 | FOUND | [Task README](../tasks/GLOBAL-HANDOFF-OPS-001/README.md)；REGISTERED |
| `IP-CONTENT-SYSTEM-001` | 个人IP与企业IP短视频内容系统建设 | 157 | 有 | FOUND | [Task README](../tasks/IP-CONTENT-SYSTEM-001/README.md)；REGISTERED |
| `JCH-CULTURE-CONTENT-SYSTEM-001` | 匠仓文化非遗故事化内容系统建设 | 76 | 有 | FOUND | [Task README](../tasks/JCH-CULTURE-CONTENT-SYSTEM-001/README.md)；REGISTERED |
| `JITAJI-DIRECTOR-IP-001` | 《吉他吉导演》个人IP阶段交接（候选 Task） | 1 | 缺少 | NOT FOUND | [目录](../tasks/JITAJI-DIRECTOR-IP-001/)；PROVISIONAL / NOT REGISTERED |
| `JT-GUEST-LX-001` | 雷旭第三位嘉宾采访与人物内容制作 | 40 | 有 | FOUND | [Task README](../tasks/JT-GUEST-LX-001/README.md)；REGISTERED |
| `JT-METHOD-INTERVIEW-001` | 匠心Talk栏目采访方法体系升级 | 10 | 有 | FOUND | [Task README](../tasks/JT-METHOD-INTERVIEW-001/README.md)；REGISTERED |
| `JT-METHOD-PRODUCT-001` | 匠心Talk三类内容产品定义与GPT专业制作方法 | 14 | 有 | FOUND | [Task README](../tasks/JT-METHOD-PRODUCT-001/README.md)；REGISTERED |
| `JT-SYSTEM-CHALLENGER-001` | 匠心Talk AI内容生产系统·挑战者版 | 12 | 有 | FOUND | [Task README](../tasks/JT-SYSTEM-CHALLENGER-001/README.md)；REGISTERED |
| `NARRATIVEFLOW-STUDIO-001` | 吉他吉叙事工坊 NarrativeFlow Studio 系统优化 | 4 | 有 | FOUND | [Task README](../tasks/NARRATIVEFLOW-STUDIO-001/README.md)；REGISTERED |
| `RSM-FOUNDER-IP-001` | 汝山明｜李可明创始人IP与商业增长 | 13 | 缺少 | FOUND | [目录](../tasks/RSM-FOUNDER-IP-001/)；REGISTERED |

## 3. 各 Task 目录内部结构

- `AI-SKILL-COMMERCE-001`：README.md=1；notes=22
- `COMMERCIAL-FILM-CONTENT-001`：README.md=1；notes=46；snapshots=34
- `GLOBAL-HANDOFF-OPS-001`：README.md=1；notes=47；snapshots=61；artifacts=3
- `IP-CONTENT-SYSTEM-001`：README.md=1；notes=93；snapshots=63
- `JCH-CULTURE-CONTENT-SYSTEM-001`：README.md=1；notes=48；snapshots=27
- `JITAJI-DIRECTOR-IP-001`：snapshots=1
- `JT-GUEST-LX-001`：README.md=1；notes=39
- `JT-METHOD-INTERVIEW-001`：README.md=1；deliverables=1；notes=2；snapshots=6
- `JT-METHOD-PRODUCT-001`：README.md=1；notes=13
- `JT-SYSTEM-CHALLENGER-001`：README.md=1；notes=9；specs=2
- `NARRATIVEFLOW-STUDIO-001`：README.md=1；notes=3
- `RSM-FOUNDER-IP-001`：notes=13

## 4. 需要注意的注册与入口缺口

1. **AI-SKILL-COMMERCE-001**：Task README 和目录存在，但当前权威 `PROJECT_REGISTRY.md` 未检索到该 Task ID。标记为 `REGISTRY_ENTRY_MISSING`；本轮不擅自补登记。
2. **JITAJI-DIRECTOR-IP-001**：目录只有一份阶段交接；该交接明确写明“既有候选，尚未正式登记”。无 Task README，也未在权威注册表中找到。保持 `PROVISIONAL / NOT REGISTERED`，不提升为正式 Task。
3. **RSM-FOUNDER-IP-001**：权威注册表有登记，但 Task 目录缺少 README；本轮只标注缺口，不代替该 Task 补写入口。
4. **registry.json**：当前只覆盖本清单中的 6/12 个 Task 目录；它仍是影子注册表，不能据此改写权威注册表。

## 5. 内容级分类试点

首个试点：`JT-METHOD-PRODUCT-001`。已建立 14 条文档元数据记录与 11 个主题级知识指针；专业原件位于 PRIVATE 仓库，只向本仓库登记路径、Blob SHA、分类、版本与证据状态，不复制原文。

- [内容级分类试点登记 JSON](content-registers/JT-METHOD-PRODUCT-001_V0.1.json)
- [本轮实施纪要](../tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-12-04-l4-l5-content-classification-pilot-jt-method-product-001.md)
- [L5检索验收纪要](../tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-12-04-l5-retrieval-acceptance-jt-method-product-001.md)：六类问题均正确定位来源并区分证据状态；人工L5试点通过（有限制），不代表L6已实现。
- [L5反向与对抗性检索验收纪要](../tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-12-04-l5-adversarial-negative-retrieval-jt-method-product-001.md)：14类错误前提/未知信息挑战全部正确拒绝或保留限定；人工测试通过（有限制），不代表自动语义检索或L6部署。
- [COMMERCIAL-FILM-CONTENT-001内容级登记 JSON](content-registers/COMMERCIAL-FILM-CONTENT-001_V0.1.json)：第二个专业Task的17份来源元数据与12个主题指针。
- [L5第二个专业Task试点验收纪要](../tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-12-04-l5-second-task-pilot-commercial-film-content-001.md)：12/12正向检索、18/18对抗挑战、17/17 Blob核验通过；仅为人工元数据引导L5试点。
- [BM25自动检索基线测试](../tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-12-05-bm25-retrieval-baseline-benchmark-commercial-film-content-001.md)：17份精确版本文档，11个可回答问题和1个无证据问题；Recall@5 81.1%、Precision@5 43.6%、MRR 89.4%、Recall@10 100%；开发集基线，非L6。
- [Stage56权威性约束混合检索原型](../tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-12-05-stage56-hybrid-retrieval-prototype-benchmark.md)：同一开发集Recall@5 91.0%→100.0%、Precision@3 69.4%→86.1%；修复权威排序与实证拒答；单Task有限试点，非L6。

## 6. 使用顺序

1. 先从 `PROJECT_REGISTRY.md` 确认 Task ID 与项目归属。
2. 再从本索引进入对应 `tasks/<TASK-ID>/README.md`。
3. 从 Task README 读取最新快照、阶段记录和后续 notes 指针。
4. 按 `CONTENT_TAXONOMY_V1.md` 区分项目工作、素材、来源资源、知识、技能和历史归档。
5. 使用 `REPOSITORY_FILE_INDEX.json` 按准确路径和 Git Blob SHA 定位本仓库文件。
6. 对 PRIVATE 外部仓库，使用内容级登记 JSON 中的精确仓库、路径、版本与 Blob SHA；不得把公开索引当作私有正文副本。

本索引只覆盖当前仓库内的 Task 目录；不代表账号所有 Project、所有 Task 或其他私有仓库均已完成注册和索引。
