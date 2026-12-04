# JCH-CULTURE-CONTENT-SYSTEM-001｜匠仓文化非遗故事化内容系统建设

- **Task ID：** JCH-CULTURE-CONTENT-SYSTEM-001
- **所属 ChatGPT Project：** 匠仓文化｜独立商业影像品牌与AI制作体系建设
- **任务名称：** 匠仓文化非遗故事化内容系统建设
- **Task Hub：** yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（PUBLIC，仅治理、登记及非敏感交接）
- **项目专属仓库：** [yixiaotian-123/jiangcang-heritage-content-system](https://github.com/yixiaotian-123/jiangcang-heritage-content-system)（PRIVATE）
- **MVP Alpha源码分支：** [feat/jch-mvp-alpha-source-sync-2026-12-02](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/tree/feat/jch-mvp-alpha-source-sync-2026-12-02)（未合并main）
- **当前状态：** ACTIVE / FIX01–FIX05_FULL_CHAIN_AUDIT_PASS / 43_OF_43_REGRESSION_TESTS_PASS / LIVE_DB_V3_FORMAL_MIGRATION_VERIFIED / SERVICE_RUNNING_LOCAL_4310 / HEALTH_200 / VALID_LOGIN_VERIFIED / API_IN_MEMORY_E2E_101_OF_101_PASS / AUTHZ_NEGATIVE_TESTS_8_OF_8_PASS / REAL_BROWSER_UI_NAVIGATION_UNVERIFIED / HEADLESS_UI_SMOKE_ABORTED_ASSERTION_MISMATCH / TEMP_BROWSER_CLEANUP_UNVERIFIED / HTTPS_TRUST_BOUNDARY_PENDING / REMOTE_PRODUCTION_DB_UNKNOWN / LOCAL_SOURCE_UNCOMMITTED_9_FILES_PROTECTED / PRIVATE_SOURCE_NOT_SYNCED / NO_PRODUCTION_DEPLOYMENT / AI_NOT_CONNECTED / NO_CASE_PRODUCTION
- **最后核验：** 2026-12-04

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
- **阶段二：** V1.0-R1.1.1为当前工作基线，NOT_APPROVED / NOT_FROZEN；PROPOSED/UNVERIFIED事项不自动升级为正式制度。
- **阶段三：** 总体架构与人机协作蓝图V1.0-DRAFT、MVP范围与验收标准V0.1-DRAFT未批准、未冻结；五工作区原型V0.1仍独立待评审。
- **MVP Alpha 0.1：** Fix-01至Fix-04已验收，Fix-05A按用户继续指示视为接受，Fix-05B已验收，Fix-05全链路43/43通过（R18阶段审计）。2026-12-04正式活动SQLite通过项目实际`openDatabase()`入口完成V2→V3迁移；R20重启后核验36表/63对象、integrity_check=ok、foreign_key_check=0。本机4310服务健康检查200。R21用户真实管理员登录VERIFIED；独立SQLite `:memory:` API业务集成测试101/101 PASS，8项负向权限/流程测试全部正确拒绝，正式活动数据库未被测试使用。真实Chrome逐页UI导航仍未验证；headless UI测试脚本角色标签断言不匹配而中止，临时进程/profile清理待Remote回读。
- **真实案例生产：** NOT_STARTED。

## 项目私有仓库与接入状态

- PRIVATE仓库：https://github.com/yixiaotian-123/jiangcang-heritage-content-system
- MVP Alpha分支：`feat/jch-mvp-alpha-source-sync-2026-12-02`。
- Mac本地9个未提交文件：app/server.mjs、app/src/db.mjs、app/src/domain.mjs、app/src/resources.mjs、app/test/domain.test.mjs、app/web/app.js、app/migrations/003_deliverables_director_freeze_binding.sql、app/src/migrations.mjs、app/test/migrations.test.mjs；Fix-01至Fix-05B历史成果均保留，未reset/clean/stash/commit/push。
- PUBLIC Task Hub不保存源码Diff或完整文件哈希；详细技术证据保存在PRIVATE仓库。
- Mac Remote / 本地工作区：分支 `feat/jch-mvp-alpha-source-sync-2026-12-02`；HEAD `475bbfc17e958473f1a611a40a16112a07252436`；9个未提交源码文件保持保护，未reset/clean/stash/commit/push；`git diff --check`通过。活动SQLite V3；4310服务Node PID 77799运行；HTTP health 200；npm test 43/43通过。真实管理员成功登录及Chrome UI E2E待验证；HTTPS代理边界待验证。远程托管生产库是否存在UNKNOWN。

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

## 下一步优先级

1. 核实并清理（若仍存在）R21 headless Chrome测试进程及临时profile，回读确认。
2. 完成真实Chrome逐页导航、页面视觉与表单交互验收；真实管理员会话已建立。
3. 验证HTTPS反向代理可信边界。
4. 核实是否存在独立远程托管生产数据库。
5. AI接入及真实题材案例验证。
6. 源码提交/推送、合并、部署和Project Sources更新分别授权；保护9个未提交源码文件。


## 新对话接管指令

继续JCH-CULTURE-CONTENT-SYSTEM-001。R21用户真实管理员登录已验证；独立SQLite :memory: API业务集成测试101/101 PASS，8项负向权限/流程测试全部正确拒绝，正式活动数据库未被测试使用。真实Chrome逐页导航/视觉UI验收仍未完成；headless UI脚本角色标签断言不匹配而中止，临时进程/profile清理待Remote回读。Mac最后完整现场核验为R20：分支`feat/jch-mvp-alpha-source-sync-2026-12-02`，HEAD `475bbfc17e958473f1a611a40a16112a07252436`，9个未提交源码文件受保护。下一步先核实headless临时资源，再完成真实浏览器逐页导航/表单交互；HTTPS代理边界和远程生产库存在性仍待验证。不得自行提交/推送/合并/部署或更新Project Sources。
