# JCH-CULTURE-CONTENT-SYSTEM-001｜匠仓文化非遗故事化内容系统建设

- **Task ID：** JCH-CULTURE-CONTENT-SYSTEM-001
- **所属 ChatGPT Project：** 匠仓文化｜独立商业影像品牌与AI制作体系建设
- **任务名称：** 匠仓文化非遗故事化内容系统建设
- **Task Hub：** yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（PUBLIC，仅治理、登记及非敏感交接）
- **项目专属仓库：** [yixiaotian-123/jiangcang-heritage-content-system](https://github.com/yixiaotian-123/jiangcang-heritage-content-system)（PRIVATE）
- **MVP Alpha源码分支：** [feat/jch-mvp-alpha-source-sync-2026-12-02](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/tree/feat/jch-mvp-alpha-source-sync-2026-12-02)（未合并main）
- **当前状态：** ACTIVE / FIX01–FIX05_FULL_CHAIN_AUDIT_PASS / REGRESSION_43_OF_43_PASS / NAV_INIT_FIX_IMPLEMENTED_LOCAL / HEADLESS_CHROME_UI_E2E_7_OF_7_PASS / ZERO_UNCAUGHT_EXCEPTIONS / REAL_CHROME_NAVIGATION_USER_CONFIRMED_SOURCE_REPORTED / R24_ARCH_REVIEW_READONLY_COMPLETE / R25_ARCH_V1.0-R1_DRAFT_CREATED_READBACK_VERIFIED / R25_MVP_V0.2_DRAFT_CREATED_READBACK_VERIFIED / R26_STAGE2_REVIEW_PARTIAL / R1.1.2_UNREGISTERED_UNAPPROVED_CANDIDATE / HC00_B2_B3_FULL_TEXT_BLOCKED / OLD_STAGE3_R1_AND_STAGE4_V1_UNAPPROVED_HISTORICAL / AT01_16_8_IMPLEMENTED_8_PARTIAL_AS_BUILT / HC_ROLE_INDEX_11_OF_11_CONFIGURED / HC_BOTS_0_SKILLS_0_CAPABILITY_VALIDATION_0 / STAGE2_METHOD_NOT_APPROVED / ARCHITECTURE_NOT_APPROVED_NOT_FROZEN / MVP_NOT_APPROVED_NOT_FROZEN / FIRST_FORMAL_PROJECT_NOT_SELECTED / NO_CODE_CHANGE_R26 / NO_BUSINESS_DATA_CHANGE_R26 / LOCAL_SOURCE_UNCOMMITTED_9_FILES_PROTECTED / PRIVATE_REMOTE_DOCS_UPDATED_LOCAL_NOT_SYNCED / HTTPS_TRUST_BOUNDARY_PENDING / REMOTE_PRODUCTION_DB_UNKNOWN / NO_PRODUCTION_DEPLOYMENT / AI_NOT_CONNECTED / NO_CASE_PRODUCTION
- **最后核验：** 2026-12-05

## 最终目标

建设一套匠仓文化专属、可实际运行的软件内容生产系统，支持中国文化与非遗题材的选题研究、证据管理、故事创作、匠仓IP动态选角、影视制作策划、真实性审核、版本归档、交付和发布复盘。先建设可运行系统，再用真实题材项目进行端到端验证；不以提示词合集或大量制度文件替代软件能力。

## 已确认要求与保护边界

1. 系统先于案例；不先批量写案例。
2. 聚焦中国文化与非遗，不把本任务改造成商业品牌故事或产品广告系统。
3. 真人实拍与AI画面结合；实拍包含新拍与既有素材复用，具体镜头按内容需要选择。
4. 匠仓IP动态选角，不固定主演；不得虚构真实人物身份、经历、性格和能力。
5. 现有HC岗位配置保持独立，不覆盖、不重写、不擅自改变冻结状态。
6. HC-A1事实核查四态与HC-00任务执行六态严格分离。
7. AI只做辅助研究、草稿和预检，不得事实签发、替代真人专业审核或用户审批。
8. 每个具体任务必须有且只有一个OWNER。
9. G1–G4质量门禁与四个用户审批冻结节点分离。
10. Brief、方案、生成执行记录、实际资产、验收记录、正式冻结记录是不同业务对象。
11. 大型音视频不直接存Git；不保存凭证、Token、API Key、Cookie或密码。

## 当前阶段

- **阶段一：** V1.1研究报告已获“有条件通过”（SOURCE_REPORTED）；原片直看及部分一手资料缺口仍保留。
- **阶段二：** V1.0-R1.1.1仍为PRIVATE索引登记的当前工作基线，NOT_APPROVED / NOT_FROZEN。R26在个人Library发现V1.0-R1.1.2（2026-12-01）未登记候选稿，自身NOT_APPROVED / NOT_FROZEN，无实际用户批准证据，不替换R1.1.1。R1.1.2的真人签发、故事真实性边界、对白/行为、两阶段选题、视觉双维度和独立发布授权值得评审；HC-00/B2/B3正式原件当前全文读取受阻。
- **阶段三：** R25已在PRIVATE建设分支创建并回读验证总体架构V1.0-R1-DRAFT与MVP V0.2-DRAFT；两份均NOT_APPROVED / NOT_FROZEN，用户只同意形成草案。R26发现旧阶段三V1.0-R1与阶段四软件/数据/原型V1.0两份Library历史文件，均NOT_APPROVED / NOT_FROZEN；阶段四文件关于前置审批的说法没有实际用户批准证据，不作为当前基线。R25架构/MVP待方法论与HC原件核验后再最小对齐。
- **MVP Alpha 0.1：** Fix-01至Fix-04沿用此前验收状态；Fix-05全链路独立审计43/43通过。R19正式活动SQLite V2→V3迁移及数据保护记录保留；R21真实管理员登录与隔离SQLite API集成测试101/101 PASS、8项负向检查正确拒绝。R22修复refreshProjectAccess缺失导致的showApp初始化中断；语法检查、完整npm test 43/43、隔离Chrome导航E2E 7/7均通过。R23用户确认正式Chrome左侧「选题与研究」可以切换（SOURCE_REPORTED / USER_CONFIRMED）。R24只读评审当前Alpha：AT-01至AT-16中8项IMPLEMENTED、8项PARTIAL；Brief、段落编辑、生成执行、专业验收、审计UI及AI/存储等仍有差距。43/43工程回归不等于16项MVP验收全部通过。当前正式数据库无项目/内容业务记录，页面空状态为实际情况。
- **真实案例生产：** NOT_STARTED。

## 项目私有仓库与接入状态

- PRIVATE仓库：https://github.com/yixiaotian-123/jiangcang-heritage-content-system
- MVP Alpha分支：`feat/jch-mvp-alpha-source-sync-2026-12-02`。
- Mac本地9个未提交文件：app/server.mjs、app/src/db.mjs、app/src/domain.mjs、app/src/resources.mjs、app/test/domain.test.mjs、app/web/app.js、app/migrations/003_deliverables_director_freeze_binding.sql、app/src/migrations.mjs、app/test/migrations.test.mjs；Fix-01至Fix-05B历史成果均保留，未reset/clean/stash/commit/push。
- PUBLIC Task Hub不保存源码Diff或完整文件哈希；详细技术证据保存在PRIVATE仓库。
- Mac Remote / 本地工作区：分支 feat/jch-mvp-alpha-source-sync-2026-12-02；HEAD 475bbfc17e958473f1a611a40a16112a07252436；R24只读审查时仍有9个未提交文件，未reset/clean/stash/commit/push；本轮未修改源码或正式数据库。4310 health最近可引用的现场核验仍为R22 HTTP 200，R24 Remote复核未返回，不标记为本轮新验证。

## 关键交接文件

- **PRIVATE最新R12交接：** [HANDOFF R12](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-03_R12.md)
- **PRIVATE Fix-04实施记录：** [Fix-04记录](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-03-mvp-alpha-fix04-final-cut-freeze.md)
- PRIVATE R10历史快照：[R10](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-02_R10.md)
- PRIVATE Fix-02实施记录：[Fix-02](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-02-mvp-alpha-fix02-script-freeze-integrity.md)
- PRIVATE Fix-01审核记录：[Fix-01](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-02-mvp-alpha-fix01-independent-review.md)
- PRIVATE 第二批差距审计：[Gap Audit](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-02-mvp-alpha-second-batch-gap-audit.md)
- PRIVATE 阶段三架构草案：docs/03_系统架构/总体架构与人机协作蓝图_V1.0-DRAFT.md
- 原型分支：prototype/jch-content-workbench-v0.1（待评审）
- **Task Hub R11状态记录：** tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-03-mvp-alpha-fix03-character-distribution-freeze-status.md
- **Task Hub R11快照：** tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-03_R11.md
- Task Hub R10历史快照：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-02_R10.md

- **Task Hub R12状态记录：** tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-03-mvp-alpha-fix04-final-cut-freeze-status.md
- **Task Hub R12快照：** tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-03_R12.md

- **PRIVATE Fix-05设计审计：** [Fix-05记录](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-03-mvp-alpha-fix05-migration-and-version-binding-design.md)
- **PRIVATE R13交接快照：** [R13](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-03_R13.md)
- **Task Hub Fix-05状态记录：** tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-03-mvp-alpha-fix05-migration-and-version-binding-design-status.md
- **Task Hub R13交接快照：** tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-03_R13.md

- **PRIVATE Fix-05A实施记录：** [Fix-05A记录](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-03-mvp-alpha-fix05a-migration-executor.md)
- **PRIVATE R14交接快照：** [R14](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-03_R14.md)
- **Task Hub Fix-05A状态记录：** tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-03-mvp-alpha-fix05a-migration-executor-status.md
- **Task Hub R14交接快照：** tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-03_R14.md
- **PRIVATE Fix-05B实施记录：** [Fix-05B记录](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-03-mvp-alpha-fix05b-director-freeze-binding.md)
- **PRIVATE R15交接快照：** [R15](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-03_R15.md)
- **Task Hub Fix-05B状态记录：** tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-03-mvp-alpha-fix05b-director-freeze-binding-status.md
- **Task Hub R15交接快照：** tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-03_R15.md
- **PRIVATE Fix-05C实施记录：** [Fix-05C记录](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-04-mvp-alpha-fix05c-legacy-director-freeze-binding.md)
- **PRIVATE R16交接快照：** [R16](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-04_R16.md)
- **Task Hub Fix-05C状态记录：** tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-04-mvp-alpha-fix05c-legacy-director-freeze-binding-status.md
- **Task Hub R16交接快照：** tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-04_R16.md
- **PRIVATE Fix-05全链路审计记录：** [完整审计](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-04-mvp-alpha-fix05-full-chain-audit.md)
- **PRIVATE R17交接快照：** [R17](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-04_R17.md)
- **Task Hub Fix-05全链路状态记录：** tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-04-mvp-alpha-fix05-full-chain-audit-status.md
- **Task Hub R17快照：** tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-04_R17.md

- **PRIVATE R18活动SQLite盘点/备份/隔离迁移演练：** [R18实施记录](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-04-active-sqlite-v2-readonly-inventory-backup-restore-drill.md)
- **PRIVATE R18交接快照：** [HANDOFF R18](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-04_R18.md)
- **本轮新对话接管记录（2026-12-04 17:45 CST）：** tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-04-1745-new-chat-takeover-r18.md
- **Task Hub R18状态记录：** tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-04-active-sqlite-v2-readonly-inventory-backup-restore-drill.md
- **Task Hub R18交接快照：** tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-04_R18.md

## 历史正式迁移记录（R19；服务启动状态由R20更新）

- 2026-12-04，本机4310活动SQLite已通过项目实际`openDatabase()`入口正式从V2迁移到V3。
- 迁移后：36张表、63个非内部结构对象；`integrity_check=ok`、`foreign_key_check=0`；全部36张表记录数及逐表数据摘要与迁移前即时V2备份一致。
- 新增nullable TEXT字段`deliverables.director_production_freeze_id`，外键关联`freezes(id)`并使用`ON DELETE RESTRICT`；索引和两个业务触发器均通过检查，原有不可变触发器仍存在。
- 停机后即时V2备份已在本机受限目录创建并核验；SHA-256 `364dc260eb62c5972a18070282e2233681290af9537a261a51e5859088a28202`。备份未上传公共仓库。
- 正式迁移完成后4310服务保持停止；服务重启另行授权。
- Mac分支`feat/jch-mvp-alpha-source-sync-2026-12-02`；本地HEAD `475bbfc17e958473f1a611a40a16112a07252436`；9个未提交源码文件受保护，未commit/push/merge/deploy。
- PRIVATE实施记录：[R19正式迁移实施与验收](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/notes/2026-12-04-mvp-alpha-live-v2-to-v3-formal-migration.md)
- PUBLIC实施记录：[R19正式迁移实施与验收](notes/2026-12-04-mvp-alpha-live-v2-to-v3-formal-migration.md)
- PUBLIC最新交接快照：[R19](snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-04_R19.md)

## 历史服务启动记录（R20；登录与API集成状态由R21更新）

- 2026-12-04，本机4310服务通过现有`npm start`启动；Node PID 77799，监听`127.0.0.1:4310`。
- `GET /api/health` HTTP 200；`setupRequired=false`、`aiConnected=false`。首页、CSS、JS均HTTP 200。
- V3数据库复核：36张表/63个非内部结构对象；`integrity_check=ok`、`foreign_key_check=0`。
- 完整回归测试43/43通过，0失败。
- 未登录API访问及未登录项目创建正确返回401；无效测试身份登录返回401。未使用真实管理员凭证，未创建业务记录。
- 真实Chrome UI E2E、成功登录、HTTPS代理边界待验证；远程托管生产库是否存在UNKNOWN。
- PRIVATE实施记录：[R20服务重启与健康检查](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-04-mvp-alpha-v3-service-restart-health-check.md)
- PUBLIC实施记录：[R20服务重启与健康检查](tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-04-mvp-alpha-v3-service-restart-health-check.md)
- PUBLIC最新交接快照：[R20](tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-04_R20.md)

## 最新登录与业务集成测试记录（R21）

- 用户真实管理员登录：VERIFIED。
- 项目实际`createApp()` + `openDatabase(':memory:')`隔离API业务集成测试：101/101 PASS，0 FAIL。
- 8项负向权限/流程检查全部正确拒绝；内存数据库完整性检查通过，外键异常0。
- 覆盖账号、项目、内容、研究、证据、故事、剧本、人物、制作、资产、任务、质量门禁、审批冻结、交付、发布、指标和复盘。
- 正式活动数据库未被R21测试使用；未创建真实业务数据。
- 真实Chrome逐页导航/视觉UI验收仍UNVERIFIED。headless UI脚本在角色标签断言处中止，不能宣称UI通过；临时进程/profile清理待Remote回读。
- PRIVATE实施记录：[R21隔离内存数据库API集成测试](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-04-mvp-alpha-inmemory-api-e2e-101.md)
- PUBLIC实施记录：[R21隔离内存数据库API集成测试](tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-04-mvp-alpha-inmemory-api-e2e-101.md)
- PUBLIC最新交接快照：[R21](snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-04_R21.md)


## 最新UI导航初始化修复记录（R22）

## 正式Chrome导航人工验收确认（R23）

- 用户在正式Chrome工作台实际点击左侧「选题与研究」，明确回复“可以切换”。该人工导航验收记录为 **SOURCE_REPORTED / USER_CONFIRMED**，不冒充助手独立观察。
- 累计工程与自动化证据：语法PASS、完整npm test 43/43 PASS、隔离Chrome UI E2E 7/7 PASS、未捕获异常0；正式Chrome硬刷新后显示项目总览（OBSERVED_ONCE）。
- 重新读取PRIVATE阶段三架构蓝图：`docs/03_系统架构/总体架构与人机协作蓝图_V1.0-DRAFT.md`，Blob SHA `571befb33062cd7a22ae32301f455b0143c57fbf`；文件仍为DRAFT / NOT_APPROVED / NOT_FROZEN，MVP最终交付边界仍PROPOSED。
- 设计状态差异待评审：架构蓝图定义六个工作区；README历史记录称五工作区原型V0.1待评审；当前MVP Alpha界面显示六个主导航入口。必须对照现有实现与原型分支厘清as-built / to-be，再批准MVP范围。
- 首个正式内容项目题材、名称、编号和内容目标仍未选定。本轮没有创建任何项目或内容记录。不得因UI验收通过就跳过架构/MVP审批门槛。
- **R23人工验收记录：** `notes/2026-12-05-formal-chrome-navigation-user-confirmation.md`
- **R23交接快照：** `snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-05_R23.md`
- **R24阶段三只读评审记录：** notes/2026-12-05-stage3-architecture-and-mvp-scope-readonly-review.md
- **R24交接快照：** snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-05_R24.md
- **R25阶段三修订草案交付记录：** notes/2026-12-05-stage3-architecture-and-mvp-drafts-r25.md
- **R25交接快照：** snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-05_R25.md
- **R26阶段二方法论与HC原件审计：** notes/2026-12-05-stage2-methodology-version-and-hc-source-audit-r26.md
- **R26交接快照：** snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-05_R26.md


- 根因：`refreshProjects()`调用未定义的`refreshProjectAccess()`；异常发生在`bindShell()`之前，导致导航监听器没有绑定；`init()`将`showApp()`初始化异常误处理为重新显示登录页。
- 修复：在本地`app/web/app.js`补入项目成员权限刷新函数，使用现有`/api/projects/:id/members`接口，不新增API、Schema或业务表。
- 验证：语法检查PASS；完整npm test 43/43 PASS；git diff --check PASS；隔离Chrome UI E2E 7/7 PASS，未捕获异常0；4310 health 200；正式Chrome硬刷新后显示项目总览。
- 边界：正式Chrome人工鼠标点击仍UNVERIFIED；当前项目/内容统计为0属于数据库真实空状态，不代表数据丢失。正式SQLite仅做只读完整性/版本检查，应用正常认证流程会更新会话元数据。
- PRIVATE源码仍未同步；9个本地未提交文件受保护；未commit/push/merge/deploy。
- **R22实施记录：** `notes/2026-12-05-mvp-alpha-ui-navigation-init-fix.md`
- **R22交接快照：** `snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-05_R22.md`

## 下一步优先级
1. 用户提供 HC-00、HC-B2、HC-B3 三份正式批准/冻结 PDF；优先直接上传当前对话，不能用索引、交付总表或待审查草案替代。
2. 逐字读取三份正式原件，补齐11个HC岗位的来源等级与岗位责任映射。
3. 完成V1.0-R1.1.1与未登记候选V1.0-R1.1.2的差异评审并给出专业推荐；由用户决定方法论基线，不自动采纳R1.1.2。
4. 用户评审R25架构V1.0-R1-DRAFT与MVP V0.2-DRAFT；方法论与架构获用户批准后，再做最小必要修订。
5. 用户批准架构/MVP后，在隔离Demo数据库执行AT-01至AT-16。
6. 核心人工闭环与至少一个受控AI辅助流程均通过后，提交完整MVP验收报告。
7. 用户批准后再选择首个真实文化/非遗题材；此前不创建正式业务项目。
8. 保护9个本地未提交源码文件；远程文档与Mac工作树同步须单独计划，禁止直接pull/rebase或清理工作区。

## 新对话接管指令

继续Task ID JCH-CULTURE-CONTENT-SYSTEM-001。先读取R26交接快照与阶段记录，再读取R25架构/MVP草案、R1.1.1和R1.1.2方法论候选、HC-TEAM-BUILD-026/027索引。优先取得并直接读取HC-00、HC-B2、HC-B3正式PDF；当前Cursor Canvas登录墙和Remote /workspace允许目录限制导致正文BLOCKED，最小动作是用户上传三份正式PDF。R1.1.2未登记且未批准，不替换R1.1.1。旧阶段三R1和阶段四V1.0均未批准，不作为当前基线。用户批准R25架构/MVP前，不进入Demo验收或阶段四；9个本地未提交源码文件继续保护。
