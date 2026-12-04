# JCH-CULTURE-CONTENT-SYSTEM-001｜匠仓文化非遗故事化内容系统建设

- **Task ID：** JCH-CULTURE-CONTENT-SYSTEM-001
- **所属 ChatGPT Project：** 匠仓文化｜独立商业影像品牌与AI制作体系建设
- **任务名称：** 匠仓文化非遗故事化内容系统建设
- **Task Hub：** yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（PUBLIC，仅治理、登记及非敏感交接）
- **项目专属仓库：** [yixiaotian-123/jiangcang-heritage-content-system](https://github.com/yixiaotian-123/jiangcang-heritage-content-system)（PRIVATE）
- **MVP Alpha源码分支：** [feat/jch-mvp-alpha-source-sync-2026-12-02](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/tree/feat/jch-mvp-alpha-source-sync-2026-12-02)（未合并main）
- **当前状态：** ACTIVE / FIX01_ACCEPTED / FIX02_ACCEPTED / FIX03_ACCEPTED / FIX04_ACCEPTED / FIX05A_ACCEPTED / FIX05B_ACCEPTED / FIX05C_IMPLEMENTED_LOCAL / FIX05_FULL_CHAIN_AUDIT_PASS / 43_OF_43_TESTS_PASS / WAITING_USER_ACCEPTANCE / LIVE_DB_V3_FORMAL_MIGRATION_VERIFIED / PRE_MIGRATION_V2_BACKUP_VERIFIED / DATA_UNCHANGED_36_OF_36_TABLES / SERVICE_STOPPED_WAITING_SEPARATE_RESTART_AUTHORIZATION / REMOTE_PRODUCTION_DB_UNKNOWN / LOCAL_SOURCE_UNCOMMITTED_9_FILES_PROTECTED / PRIVATE_SOURCE_NOT_SYNCED / NO_PRODUCTION_DEPLOYMENT / UI_E2E_PENDING / HTTPS_TRUST_BOUNDARY_PENDING / AI_NOT_CONNECTED / NO_CASE_PRODUCTION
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
- **MVP Alpha 0.1：** Fix-01至Fix-04已验收，Fix-05A按用户继续指示视为接受，Fix-05B已验收，Fix-05全链路43/43通过。本机4310活动服务PID 55688实际打开的SQLite已完成只读盘点：WAL-aware有效版本V2，36表/60结构对象与schema.sql完全匹配，integrity_check=ok、foreign_key_check=0。业务数据仅users1、roles11、user_roles2、sessions1、audit_log1；项目/内容/成片/冻结/审批均0。V2备份和独立恢复演练通过；真实备份副本使用Node SQLite 3.53.0完成V2→V3迁移演练，记录数量和数据摘要不变。正式活动库仍V2，未迁移；4310仍运行。等待用户授权维护窗口（停止服务+正式迁移），重启另行授权。远程托管生产库是否存在未知。
- **真实案例生产：** NOT_STARTED。

## 项目私有仓库与接入状态

- PRIVATE仓库：https://github.com/yixiaotian-123/jiangcang-heritage-content-system
- MVP Alpha分支：`feat/jch-mvp-alpha-source-sync-2026-12-02`。
- Mac本地9个未提交文件：app/server.mjs、app/src/db.mjs、app/src/domain.mjs、app/src/resources.mjs、app/test/domain.test.mjs、app/web/app.js、app/migrations/003_deliverables_director_freeze_binding.sql、app/src/migrations.mjs、app/test/migrations.test.mjs；Fix-01至Fix-05B历史成果均保留，未reset/clean/stash/commit/push。
- PUBLIC Task Hub不保存源码Diff或完整文件哈希；详细技术证据保存在PRIVATE仓库。
- 本机活动SQLite已只读盘点，正式活动库仍V2未迁移；V2备份SHA-256 364dc260eb62c5972a18070282e2233681290af9537a261a51e5859088a28202，恢复演练及隔离V2→V3迁移演练通过。备份保存在本机项目仓库外的受限目录，未上传。4310 PID 55688未停止/重启，未部署。Mac HEAD 475bbfc17e958473f1a611a40a16112a07252436；PRIVATE分支README更新后HEAD 1480daa8fc8e9aab5a44befd45cf37969f69c43b（仅文档提交，不含源码）；9个本地未提交源码文件受保护，Mac HTTPS fetch未完成，源码未同步/提交/推送。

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

## 最新正式迁移记录（R19）

- 2026-12-04，本机4310活动SQLite已通过项目实际`openDatabase()`入口正式从V2迁移到V3。
- 迁移后：36张表、63个非内部结构对象；`integrity_check=ok`、`foreign_key_check=0`；全部36张表记录数及逐表数据摘要与迁移前即时V2备份一致。
- 新增nullable TEXT字段`deliverables.director_production_freeze_id`，外键关联`freezes(id)`并使用`ON DELETE RESTRICT`；索引和两个业务触发器均通过检查，原有不可变触发器仍存在。
- 停机后即时V2备份已在本机受限目录创建并核验；SHA-256 `364dc260eb62c5972a18070282e2233681290af9537a261a51e5859088a28202`。备份未上传公共仓库。
- 正式迁移完成后4310服务保持停止；服务重启另行授权。
- Mac分支`feat/jch-mvp-alpha-source-sync-2026-12-02`；本地HEAD `475bbfc17e958473f1a611a40a16112a07252436`；9个未提交源码文件受保护，未commit/push/merge/deploy。
- PRIVATE实施记录：[R19正式迁移实施与验收](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/notes/2026-12-04-mvp-alpha-live-v2-to-v3-formal-migration.md)
- PUBLIC实施记录：[R19正式迁移实施与验收](notes/2026-12-04-mvp-alpha-live-v2-to-v3-formal-migration.md)
- PUBLIC最新交接快照：[R19](snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-04_R19.md)

## 下一步优先级

1. 等待用户另行明确授权重启4310服务；未授权前保持停机。
2. 获授权后启动V3服务，核验启动幂等性、user_version、integrity_check、foreign_key_check、端口及HTTP健康状态。
3. 完成真实Chrome UI E2E与HTTPS反向代理信任边界验证。
4. 核实是否存在独立远程托管生产数据库；当前只核验本机4310活动数据库。
5. 源码同步/提交/推送、合并、生产部署及Project Sources更新分别授权。
6. 保护9个本地未提交源码文件，不得擅自覆盖或清理。


## 新对话接管指令

继续Task ID JCH-CULTURE-CONTENT-SYSTEM-001。Fix-01至Fix-04已验收，Fix-05A按用户继续指示视为接受，Fix-05B已验收，Fix-05全链路43/43通过。本机4310活动服务PID 55688实际打开的SQLite已只读盘点：WAL-aware有效user_version2，36表/60对象与schema.sql完全匹配，完整性ok、外键异常0；数据仅users1、roles11、user_roles2、sessions1、audit_log1，项目/内容/成片/冻结/审批均0。V2备份已创建并通过独立恢复演练，SHA-256 364dc260eb62c5972a18070282e2233681290af9537a261a51e5859088a28202。真实备份副本使用Node SQLite 3.53.0完成V2→V3迁移演练，所有数据摘要不变。正式活动库仍V2，未迁移；4310 PID 55688仍运行。Mac分支feat/jch-mvp-alpha-source-sync-2026-12-02，HEAD 475bbfc17e958473f1a611a40a16112a07252436，9个未提交文件受保护。PRIVATE README更新后HEAD 1480daa8fc8e9aab5a44befd45cf37969f69c43b，文档不含源码。下一步等待用户授权维护窗口（停止服务+正式迁移）；迁移后保持服务停止，重启另行授权。远程托管生产库是否存在UNKNOWN。源码提交/推送、部署和Project Sources更新分别授权。
