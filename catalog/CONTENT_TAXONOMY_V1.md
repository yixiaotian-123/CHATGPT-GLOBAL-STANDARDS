# 个人 AI 知识资产分类与索引规则 V1.0

- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属 Project：全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- 版本：V1.0
- 日期：2026-12-04
- 状态：已作为本仓库导航分类规则启用；尚未对其他私有仓库实施物理迁移。
- 范围：先覆盖 `yixiaotian-123/CHATGPT-GLOBAL-STANDARDS` 当前 main；其他仓库只保留来源指针，不因本文件自动迁移或复制。

## 1. 总原则：Task 身份优先，内容分类其次

本体系采用两条互相独立的轴：

1. **第一轴：归属边界。** 每份资料先确定唯一 Task ID；跨 Task 共用的治理资料标记为共享资料。无法根据路径、文件名或权威登记确认归属时，不猜测，进入待核对。
2. **第二轴：内容类型。** 在不改变 Task 归属的前提下，为资料标注内容类别，例如资源、知识、技能、素材或归档。

生命周期状态和证据状态是第三、第四个独立字段，不得用“归档”“已完成”或“已验证”替代内容类别。

因此，资料可以同时是：
- Task：`JT-GUEST-LX-001`
- 内容类型：`A｜素材`
- 生命周期：`ACTIVE`
- 证据状态：`VERIFIED`

**分类只增加检索入口，不改变原文件路径、所有权、访问权限或项目边界。**

## 2. 内容分类代码

以下采用用户参考图中的 P/A/R/Archive 核心思路，并补充治理、知识、灵感和个人经验类别。这是面向 AI 知识管理的扩展分类，不宣称是严格照搬某一种 PARA 软件实现。

| 代码 | 类别 | 收录内容 | 不应混入的内容 |
|---|---|---|---|
| P | Projects｜项目与任务 | 当前项目目标、任务入口、工作记录、方案、规格、执行过程与交付状态 | 已被明确取代的历史快照不应继续冒充当前版本 |
| A | Assets｜素材与资产 | 用户拥有或获授权使用的图片、视频、音频、图形、工程文件、可复用数字资产 | 未获授权的外部素材；仅有描述而没有实际资产的计划 |
| R | Resources｜来源资源 | 官方文档、标准、论文、原始来源、第三方资料、教程及可追溯外部来源 | AI 摘要不能冒充原始来源 |
| X | Archive｜历史归档 | 不可覆盖的交接快照、阶段记录、旧版本、已取代方案和已结束项目记录 | 当前生效的唯一入口和仍需执行的工作 |
| I | Inspiration｜灵感参考 | 创意案例、视觉参考、表达方式、参考作品、观察样本 | 灵感材料不能自动作为历史事实或专业结论的证据 |
| S | Skills｜技能与方法 | 可复用的 SOP、专业方法、提示词规范、工作流、可调用能力模块 | 未验证的候选方法不得标记为已验证能力 |
| K | Knowledge｜结构化知识 | 由来源或实战提炼的概念、规律、事实核验结果、经验总结和带条件的结论 | 没有来源、适用条件或证据等级的泛化判断 |
| G | Governance｜治理规范 | 账号/项目规则、注册表、权限边界、数据合同、Schema、版本政策和验收制度 | 单一项目的普通工作草稿 |
| M | Personal｜个人经验 | 用户明确希望长期保留的非敏感经验、偏好、审美判断和方法 | 密码、凭据、敏感个人资料及未经授权的隐私信息 |
| U | Unclassified｜待核对 | 归属、来源、类型或状态暂时不能确认的文件 | 不得为了填满分类而强行归类 |

## 3. 与现有目录的关系

### 3.1 保留现有 Task 目录

`tasks/<TASK-ID>/` 继续是每个任务的权威工作边界。其内部现有目录含义：

- `README.md`：Task 入口和权威指针。
- `notes/`：任务过程中的增量纪要、决策、研究和执行记录；默认仍归 P，只有经内容审查后才可另加 K/S 标签。
- `snapshots/`：不可覆盖的交接快照、阶段记录和新聊天接管包；归 X。
- `deliverables/`：任务交付物；默认保留在 Task 内，不能仅凭文件夹名称自动认定为可复用 Skill。
- `specs/`：该 Task 的需求、规格和约束；默认归 P。

### 3.2 现有 catalog 子目录保留

现有 `G-governance`、`P-projects`、`K-knowledge`、`S-skills`、`A-assets`、`M-personal`、`U-review` 及其子索引全部保留。

特别说明：旧的 `P-01`（交接快照）和 `P-02`（阶段记录/对话纪要）是历史导航编号，不等同于本规则中的 PARA-like `P｜Projects`。其历史链接不搬迁、不重命名；后续由新的 Task Index 和文件索引提供统一入口。

### 3.3 新增类别按实际内容建立

R、X、I 不要求为了形式而创建空目录。先建立分类规则和索引字段；当出现真实、可核验的来源资源、灵感参考或归档资产时，再在对应目录或索引中登记。

## 4. 归类规则与禁止推断

1. 路径中出现明确 `tasks/<TASK-ID>/` 时，Task ID 以该路径为准。
2. 共享系统中出现明确 `guests/<TASK-ID>/` 时，可记录该 Task ID；不因此自动创建新的中央 Task 注册。
3. 根目录旧文件只有在路径或文件名中包含完整 Task ID 时才自动关联；仅凭人物名、品牌名或项目主题不能擅自分配 Task。
4. 根目录无法明确归属的旧文件先标记 U，并保留原路径。
5. snapshots 归 X；notes 默认归 P；notes 中的知识/技能候选只有经内容审查、来源追溯和适用条件确认后才能晋升 K/S。
6. 外部私有仓库的文件只登记指针、来源仓库和访问边界；不得复制进共享治理仓库来“补齐目录”。
7. 大型音视频原件不因索引建设而上传 Git；应记录受控存储位置、文件标识及 SHA-256（如已核验）。

## 5. L5 索引字段标准

后续对内容级资源建立记录时，至少采用：

| 字段 | 含义 |
|---|---|
| `resource_id` | 稳定资源编号；未分配时不编造 |
| `task_id` | 唯一 Task ID；共享资料可为空并标注共享范围 |
| `content_class` | P/A/R/X/I/S/K/G/M/U |
| `title` | 文件内真实标题；未读取内容时只能用文件名并标注 |
| `path` | 原始文件的准确路径或受控 URL |
| `source_type` | USER_ORIGINAL / OFFICIAL / THIRD_PARTY / AI_SYNTHESIS / EXECUTION_EVIDENCE 等 |
| `source_name` | 来源主体或仓库 |
| `source_version` | 原始版本或发布版本 |
| `source_date` | 来源日期或资料日期 |
| `evidence_status` | VERIFIED / SOURCE_REPORTED / OBSERVED_ONCE / INFERRED / PROPOSED / UNVERIFIED / BLOCKED |
| `lifecycle_status` | DRAFT / PROPOSED / ACTIVE / APPROVED / FROZEN / SUPERSEDED / ARCHIVED |
| `access_scope` | PUBLIC / PRIVATE / LOCAL_ONLY / PROJECT_SOURCE / UNKNOWN |
| `last_verified` | 最近实际核验日期 |
| `blob_sha` | GitHub Blob SHA；非 Git 文件可使用 SHA-256（仅在实际计算后） |
| `classification_basis` | PATH_RULE / CONTENT_REVIEW / USER_CONFIRMED / SOURCE_METADATA 等 |

## 6. 当前 L4/L5 部署边界

本轮已实施：
- Task-first 分类原则。
- 内容类别及证据/生命周期字段分离。
- 12 个 Task 目录的独立索引。
- 当前仓库文件级路径与 Blob SHA 清单。
- 现有旧索引保留，不做物理迁移。

本轮未实施：
- 对 506+ 个 Task 文件逐篇全文语义分类。
- 对其他私有仓库的文件进行全量索引。
- 将旧根目录文件移动到新目录。
- 建立向量数据库、Embedding 或语义检索服务。
- 自动同步 ChatGPT Project Sources。

当前仓库索引只根据 Git 树路径和 Blob SHA 建立；除明确读取核验的文件外，不能把路径分类说成全文内容审查。

## 7. 验收标准

- 所有现存 Task 目录均可从 Task Index 定位。
- 每个已登记 Task 与未登记候选明确区分。
- 文件索引路径与 Blob SHA 来自同一已核验 main 基线。
- 历史快照、其他 Task、私有来源和原始资产没有被移动、覆盖或删除。
- L6 开发前，先完成来源元数据与内容级分类抽样验收。
