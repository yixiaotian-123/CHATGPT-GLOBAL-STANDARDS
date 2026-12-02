# JCH-CULTURE-CONTENT-SYSTEM-001｜匠仓文化非遗故事化内容系统建设

- **Task ID：** JCH-CULTURE-CONTENT-SYSTEM-001
- **所属 ChatGPT Project：** 匠仓文化｜独立商业影像品牌与AI制作体系建设
- **截图所示对话标题：** 匠仓文化商业影视公司建设｜战略与执行…（OBSERVED_ONCE，截图尾部截断）；既有记录“继续测试09娱乐主管”（SOURCE_REPORTED），两者是否同一对话尚未核实
- **任务名称：** 匠仓文化非遗故事化内容系统建设
- **Task Hub：** yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（PUBLIC；仅任务登记、治理与非敏感交接）
- **项目专属仓库：** [yixiaotian-123/jiangcang-heritage-content-system](https://github.com/yixiaotian-123/jiangcang-heritage-content-system)（PRIVATE）
- **MVP Alpha源码分支：** [feat/jch-mvp-alpha-source-sync-2026-12-02](https://github.com/yixiaotian-123/jiangcang-heritage-content-system/tree/feat/jch-mvp-alpha-source-sync-2026-12-02)（未合并main）
- **项目正式基线分支：** main（当前 HEAD：516dbb9355303344c4402d3d423b49693478efb4；仅包含项目文档与任务状态更新，不含MVP Alpha应用源码）
- **原型分支：** prototype/jch-content-workbench-v0.1（HEAD：f6beb52e97c614a3d17d99cbd51ff845b69d66d6；待评审，不合并）
- **核心资料导入 Commit：** 6d6be333e2b388f8ce09d3dbdb0202944fd5cf08
- **当前状态：** ACTIVE / STAGE1_CONDITIONAL_PASS_SOURCE_REPORTED / STAGE2_METHOD_R1.1.1_WORKING_BASELINE_NOT_APPROVED_NOT_FROZEN / STAGE3_ARCHITECTURE_DRAFT_IN_PROGRESS / PROTOTYPE_V0.1_NOT_APPROVED_NOT_FROZEN / MVP_ALPHA_0.1_SOURCE_SYNCED_TO_PRIVATE_FEATURE_BRANCH / MVP_ALPHA_SECOND_BATCH_GAP_AUDIT_VERIFIED / REGRESSION_14_OF_14_PASS / SYNTAX_8_OF_8_PASS / TARGETED_MEMORY_DB_PROBES_10 / CODE_UNCHANGED / AI_STUDIO_BUILD_SOURCE_SEPARATE / CANONICAL_TARGET_CONFIRMATION_PENDING / HTTPS_PROXY_DEPLOYMENT_BLOCKED / BROWSER_E2E_PENDING / NO_PRODUCTION_DEPLOYMENT / AI_NOT_CONNECTED / NO_CASE_PRODUCTION / PRIVATE_REPO_CREATED_VERIFIED / CHATGPT_CONNECTOR_READ_WRITE_VERIFIED / MAC_REMOTE_LOCAL_STATE_VERIFIED / GEMINI_ACCESS_UNVERIFIED
- **最后核验：** 2026-12-02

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

- **阶段一：** V1.1研究报告已获“有条件通过”（SOURCE_REPORTED）；V1.0、V1.1和勘误均已归档；原片直看及部分一手资料缺口保留。
- **阶段二：** V1.0-R1.1.1为当前工作基线，NOT_APPROVED / NOT_FROZEN；不再因非关键文档细节启动全面修订。
- **阶段三：** 总体架构与人机协作蓝图 V1.0-DRAFT、MVP范围与验收标准 V0.1-DRAFT均未批准、未冻结；五工作区交互原型V0.1已在独立原型分支创建，待用户评审。原型不是MVP。
- **MVP Alpha 0.1：** Mac本地Node.js + SQLite应用源码已同步到PRIVATE仓库功能分支`feat/jch-mvp-alpha-source-sync-2026-12-02`，当前HEAD`2597eaef140d0977c32f3ff4a73258e17ae684f3`；本地自动回归14/14、语法检查8/8通过。第二批核心业务功能差距审计已完成，10项内存SQLite专项探针发现冻结完整性、真实性阻断、资产元数据和OWNER成员约束缺口；本轮未修改代码或正式数据库。AI Studio Build MVP V1.0是另一套独立代码来源，尚未与Mac Alpha建立源码对应关系；开发前需确认唯一基线。
- **真实案例生产：** NOT_STARTED。

## 项目私有仓库与接入状态

- 仓库：https://github.com/yixiaotian-123/jiangcang-heritage-content-system
- Private / main HEAD：`516dbb9355303344c4402d3d423b49693478efb4`；应用源码不直接写入main。
- MVP Alpha源码分支：`feat/jch-mvp-alpha-source-sync-2026-12-02`；最新HEAD：`2597eaef140d0977c32f3ff4a73258e17ae684f3`；Mac本机与origin一致，工作区clean。
- 14/14自动测试、8/8语法检查通过；10项专项探针结果及详细缺口保存在PRIVATE仓库。
- 正式SQLite数据库、WAL/SHM、真实.env及凭证未上传。
- AI Studio Build V1.0与Mac Alpha是两套独立实现，本轮只审计Mac Alpha。
- ChatGPT GitHub Connector读写、Mac Remote本地状态已验证；Gemini私有仓库访问仍UNVERIFIED。
- PUBLIC Task Hub只保存非敏感状态与指针；详细代码审计仅保存在PRIVATE仓库。

## 关键交接文件

- 私有仓库任务入口：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/README.md
- 私有仓库最新快照R08（功能分支）：https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-02_R08.md
- 私有仓库第二批核心业务功能差距审计：https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-02-mvp-alpha-second-batch-gap-audit.md
- 私有仓库上一快照R07（历史保留）：https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-02_R07.md
- 私有仓库源码同步记录（功能分支）：https://github.com/yixiaotian-123/jiangcang-heritage-content-system/blob/feat/jch-mvp-alpha-source-sync-2026-12-02/tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-02-mvp-alpha-source-sync.md
- 私有仓库上一快照R06（历史保留）：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-02_R06.md
- 私有仓库上一快照R04（历史保留）：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-01_R04.md
- 私有仓库最新现场核验与安全审计：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-01-live-takeover-and-security-audit.md
- 私有仓库阶段三架构：docs/03_系统架构/总体架构与人机协作蓝图_V1.0-DRAFT.md
- 原型分支：prototype/jch-content-workbench-v0.1（prototype/index.html、prototype/README.md；待用户评审）
- 本Task Hub最新快照R07：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-02_R07.md
- 本Task Hub上一快照R06（历史保留）：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-02_R06.md
- 本Task Hub上一快照R05（历史保留）：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-01_R05.md
- 本Task Hub最新增量交接（2026-12-02）：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-02-new-chat-takeover-and-mvp-v1.0-test-handoff.md
- 本Task Hub最新测试复核状态（2026-12-02）：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-02-mvp-v1.0-first-round-review.md（详细安全与业务缺陷复核保存在项目 PRIVATE 仓库）
- 本Task Hub最新修复前源码盘点状态（2026-12-02）：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-02-mvp-v1.0-pre-repair-source-inventory.md
- 本Task Hub最新GitHub同步安全状态（2026-12-02）：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-02-mvp-v1.0-github-sync-safety-status.md
- 本Task Hub最新.gitignore修改状态（2026-12-02）：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-02-mvp-v1.0-gitignore-change-status.md
- 本Task Hub最新本地工作副本状态（2026-12-02）：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-02-mvp-v1.0-local-workcopy-status.md
- 本Task Hub最新AI Studio优先开发路线（2026-12-02）：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-02-mvp-v1.0-ai-studio-first-route-status.md
- 本Task Hub最新本地工作区位置状态（2026-12-02）：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-02-local-workspace-location-status.md
- 本Task Hub第一批安全修复独立审核R1（历史保留）：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-02-first-batch-independent-review-status.md（12/12复测后发现F1更新路径缺口）
- 本Task Hub最新第一批安全修复最终审核状态（2026-12-02）：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-02-first-batch-security-repair-final-review-status.md（14/14独立复测；本地修复接受；HTTPS代理部署阻断）
- 本Task Hub最新MVP Alpha源码同步状态（2026-12-02）：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-02-mvp-alpha-source-sync-status.md
- 本Task Hub上一快照R04（历史保留）：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-01_R04.md
- 本Task Hub最新现场核验与安全审计：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-01-live-takeover-and-security-audit.md
- 本Task Hub最新记录：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-01-first-admin-setup-login-diagnosis.md
- 最新状态补充：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-01-main-status-pointer-update.md
- 新聊天接管包：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/JCH-CULTURE-CONTENT-SYSTEM-001_NEW_CHAT_PACKAGE_2026-12-01_R04.md
- Gemini接入研究：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-11-30-Gemini-GitHub-access-research.md
- 原始阶段二评审记录：notes/2026-11-30-methodology-review.md

## 下一步优先级

1. 用户确认唯一开发源代码基线；推荐继续使用Mac Node.js + SQLite MVP Alpha功能分支，AI Studio Build V1.0保持独立来源快照。
2. 确认后第一项只修复D风险Claim不得关联为FACTUAL_ASSERTION，并增加回归测试。
3. 随后分批补齐Script、Character/Distribution、Final Cut冻结完整性。
4. 修复资产依据字段持久化、任务OWNER项目成员校验。
5. 读取HC-A1正式原件后再实现完整证据门槛；不得猜测HC-B2权限。
6. 六工作区UI闭环和数据库迁移按依赖顺序补齐。
7. HTTPS可信代理与真实Chrome E2E仍是发布门禁；不合并main、不生产部署。

## 新对话接管指令

继续Task ID JCH-CULTURE-CONTENT-SYSTEM-001。先读取PRIVATE仓库R08差距审计与R08 snapshot，再核对Mac本地分支。当前推荐工程基线为`feat/jch-mvp-alpha-source-sync-2026-12-02`，HEAD`2597eaef140d0977c32f3ff4a73258e17ae684f3`，14/14自动测试与8/8语法检查通过，10项内存SQLite探针复现业务缺口。本轮没有修改代码。AI Studio Build V1.0为独立来源，未与Mac Alpha对齐；用户确认唯一开发基线后，第一项只修复D风险Claim不得进入FACTUAL_ASSERTION。不得修改正式SQLite、重启4310、部署或合并main/原型分支。
