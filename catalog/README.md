# 个人 AI 资料总目录

- Task ID：GLOBAL-HANDOFF-OPS-001（仅维护共享导航，不改变原件归属）
- 更新日期：2026-12-05
- 当前导航版本：内容分类 V1.0｜Task Index V1.6｜仓库文件索引 V1.1.4

## 从这里开始

1. **先确定 Task ID：** 以 [PROJECT_REGISTRY.md](../PROJECT_REGISTRY.md) 为权威项目/任务注册表。
2. **定位 Task：** 使用 [TASK_INDEX.md](TASK_INDEX.md) 查看本仓库内全部 Task 目录、入口文件和登记缺口。
3. **确定内容类别：** 使用 [CONTENT_TAXONOMY_V1.md](CONTENT_TAXONOMY_V1.md) 区分项目、素材、来源资源、知识、技能、灵感与历史归档。
4. **定位具体文件：** 使用 [REPOSITORY_FILE_INDEX.json](REPOSITORY_FILE_INDEX.json) 按路径、Task ID、内容类别和 Git Blob SHA 查找。
5. **继续工作：** 进入对应 Task README，再读取最新交接指针和其后的 notes；不要把旧快照当作当前状态。

## 当前仓库盘点

| 指标 | 数量 |
|---|---:|
| Task 目录 | 12 |
| Task 目录文件（本次更新后） | 543 |
| Task README | 10 |
| 权威 PROJECT_REGISTRY 中可匹配的 Task 目录 | 10/12 |
| registry.json 影子索引可匹配的 Task 目录 | 6/12 |

- 权威注册表：`PROJECT_REGISTRY.md`（本次读取版本 1.4.65，2026-12-05）。
- `PROJECTS.md` 与 `registry.json`：仓库明确标注为影子/过渡导航，不能替代权威注册表。
- 两个 Task 目录尚未出现在权威注册表：`AI-SKILL-COMMERCE-001`（目录和README存在，登记缺口）及 `JITAJI-DIRECTOR-IP-001`（其交接明确标注候选、尚未正式登记）。
- `RSM-FOUNDER-IP-001` 已在权威注册表，但目录缺少 Task README。

## 内容分类入口

| 类别 | 用途 |
|---|---|
| G｜治理 | 账号/项目规范、注册表、Schema、权限和操作规则 |
| P｜项目 | Task 入口、当前工作、方案、规格和执行记录 |
| A｜资产 | 原始/授权素材、媒体、工程文件和可复用数字资产 |
| R｜资源 | 官方文档、论文、原始来源、教程和外部资料 |
| X｜归档 | 历史快照、阶段记录、旧版本和已取代成果 |
| I｜灵感 | 创意参考、案例、视觉和表达样本 |
| S｜技能 | 可复用专业方法、SOP、Skill 和工作流 |
| K｜知识 | 有来源、有条件、有证据状态的结构化结论 |
| M｜个人 | 用户明确希望保留的非敏感经验与偏好 |
| U｜待核对 | 归属或内容类别尚未确认的资料 |

分类不改变 Task 归属。详见 [分类规则](CONTENT_TAXONOMY_V1.md)。

## 内容级分类试点

首个内容级试点已完成文档级分类与主题级知识指针登记，目标 Task 为 `JT-METHOD-PRODUCT-001`。其专业原件保存在 PRIVATE 仓库；本公开仓库只保存路径、Blob SHA、版本、分类和证据状态，不复制私有正文。

- [JT-METHOD-PRODUCT-001 内容登记 JSON](content-registers/JT-METHOD-PRODUCT-001_V0.1.json)
- [试点实施纪要](../tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-12-04-l4-l5-content-classification-pilot-jt-method-product-001.md)
- [L5检索验收纪要](../tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-12-04-l5-retrieval-acceptance-jt-method-product-001.md)：六类问题定位与证据边界均通过，仍属人工元数据引导检索，不代表L6部署。
- [L5反向与对抗性检索验收纪要](../tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-12-04-l5-adversarial-negative-retrieval-jt-method-product-001.md)：14类错误前提与未知信息挑战均通过；人工测试，非L6自动检索。
- [COMMERCIAL-FILM-CONTENT-001内容登记 JSON](content-registers/COMMERCIAL-FILM-CONTENT-001_V0.1.json)：第二个专业Task的17份文档元数据与12个主题指针。
- [L5第二个专业Task试点验收](../tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-12-04-l5-second-task-pilot-commercial-film-content-001.md)：12/12正向查询、18/18反向挑战通过；人工L5，非L6。

## 旧版精选跨仓库导航（保留）

以下索引保留原有链接和历史结构，但它们是 2026-11-27 的精选跨仓库导航，不是当前仓库全量文件清单；其原件数和外部仓库 HEAD 未在本轮全部重验。

- [G-01｜治理规范与配置](G-governance/G-01/README.md)
- [G-02｜操作手册与教程](G-governance/G-02/README.md)
- [P-01｜交接快照与接管包](P-projects/P-01/README.md)
- [P-02｜阶段记录与对话纪要](P-projects/P-02/README.md)
- [P-03｜人物研究与事实核验](P-projects/P-03/README.md)
- [P-04｜采访策划与拍摄执行](P-projects/P-04/README.md)
- [P-05｜影视剧本、分镜与故事脚本](P-projects/P-05/README.md)
- [P-06｜商业文案与传播](P-projects/P-06/README.md)
- [K-01｜专业研究与知识](K-knowledge/K-01/README.md)
- [S-01｜专业技能、方法与标准](S-skills/S-01/README.md)
- [S-02｜AI提示词与质量检查](S-skills/S-02/README.md)
- [S-03｜程序脚本与自动化](S-skills/S-03/README.md)
- [A-01｜素材与视觉参考](A-assets/A-01/README.md)
- [M-01｜个人经验与审美](M-personal/M-01/README.md)
- [U-01｜待核对归类](U-review/U-01/README.md)

旧版目录只提供导航，不复制正文、不移动原件。后续逐项校验后再决定是否更新其条目；不得把 223 个历史精选路径当作当前全库规模。


## L5自动检索基线｜2026-12-05

- [BM25检索基线测试纪要](../tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-12-05-bm25-retrieval-baseline-benchmark-commercial-film-content-001.md)：17份精确Blob来源、12个测试问题；Top 5平均召回率81.1%，Top 10召回率100%。该测试为开发集基线，不是盲测或L6。
- [Stage55阶段记录](../tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-12-05_55_BM25_RETRIEVAL_BASELINE_BENCHMARK.md)：记录检索精度、来源权威排序、拒答缺口及GitHub/Mac检索基础设施限制。


## Stage56｜权威性约束混合检索原型（2026-12-05）

- [Stage56测试纪要](../tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-12-05-stage56-hybrid-retrieval-prototype-benchmark.md)：17份来源文档、BM25与混合检索同语料对照、开发集与修复后挑战集结果。
- [Stage56阶段记录](../tasks/GLOBAL-HANDOFF-OPS-001/snapshots/STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-12-05_56_AUTHORITY_AWARE_HYBRID_RETRIEVAL_PROTOTYPE.md)：明确单Task有限试点边界、拒答门、权威排序及后续Stage57验收门。
- [原型代码与运行说明](../tasks/GLOBAL-HANDOFF-OPS-001/artifacts/retrieval-prototype/README.md)：Python标准库原型；无本地持久写入、无向量数据库、非L6。
