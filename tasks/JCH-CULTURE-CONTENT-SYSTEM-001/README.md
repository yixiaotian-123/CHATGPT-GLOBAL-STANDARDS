# JCH-CULTURE-CONTENT-SYSTEM-001｜匠仓文化非遗故事化内容系统建设

- **Task ID：** JCH-CULTURE-CONTENT-SYSTEM-001
- **所属 ChatGPT Project：** 匠仓文化｜独立商业影像品牌与AI制作体系建设
- **任务名称：** 匠仓文化非遗故事化内容系统建设
- **Task Hub：** yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（PUBLIC，仅治理、登记及非敏感交接）
- **项目专属仓库：** [yixiaotian-123/jiangcang-heritage-content-system](https://github.com/yixiaotian-123/jiangcang-heritage-content-system)（PRIVATE）
- **MVP Alpha源码分支：** [feat/jch-mvp-alpha-source-sync-2026-12-02](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/tree/feat/jch-mvp-alpha-source-sync-2026-12-02)（未合并main）
- **当前状态：** ACTIVE / FIX01_ACCEPTED / FIX02_ACCEPTED / FIX03_ACCEPTED / FIX04_ACCEPTED / FIX05_AUDIT_COMPLETE / FIX05_DESIGN_PROPOSED / WAITING_USER_DECISION / NO_CODE_CHANGES / NO_DATABASE_ACCESS / SOURCE_UNCOMMITTED_NOT_PUSHED / HTTPS_PROXY_DEPLOYMENT_BLOCKED / BROWSER_E2E_PENDING / NO_PRODUCTION_DEPLOYMENT / AI_NOT_CONNECTED / NO_CASE_PRODUCTION
- **最后核验：** 2026-12-03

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
- **MVP Alpha 0.1：** Fix-01至Fix-04均已用户接受。Fix-04完整npm test 22/22、定向领域19/19、HTTP 4/4、并发6/6、语法3/3、diff check均PASS。Fix-05已完成数据库迁移与成片—导演冻结版本关联审计，设计提案等待用户批准，尚未实施。
- **真实案例生产：** NOT_STARTED。

## 项目私有仓库与接入状态

- PRIVATE仓库：https://github.com/yixiaotian-123/jiangcang-heritage-content-system
- MVP Alpha分支：`feat/jch-mvp-alpha-source-sync-2026-12-02`。
- Mac本地三个未提交源码文件：app/src/domain.mjs、app/src/resources.mjs、app/test/domain.test.mjs；未暂存、未提交、未推送。
- PUBLIC Task Hub不保存源码Diff或完整文件哈希；详细技术证据保存在PRIVATE仓库。
- 正式SQLite未访问；4310旧服务未重启；未部署。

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

## 下一步优先级

1. 等待用户批准Fix-05设计。
2. 批准后先实现并测试版本化迁移执行器，不访问真实数据库。
3. 再实施v2→v3精确冻结版本关联、应用校验和legacy人工补链。
4. 完成独立SQLite与完整回归后申请验收。
5. 真实数据库迁移、服务重启和部署另行授权。
6. 保护Fix-01至Fix-04本地未提交源码，不得擅自提交/推送。

## 新对话接管指令

继续Task ID JCH-CULTURE-CONTENT-SYSTEM-001。Fix-01至Fix-04已用户验收。Fix-05仅完成迁移机制与版本关联审计，设计提案等待用户批准；推荐director_production_freeze_id精确引用freezes.id，先建立PRAGMA user_version版本迁移器，再做v2→v3迁移。真实数据库未访问，源码/Schema未修改。PRIVATE R13和Fix-05审计记录为接管依据。保护三个Mac本地未提交源码文件；不重启4310 PID 55688、不访问正式SQLite、不部署、不擅自提交或推送源码。
