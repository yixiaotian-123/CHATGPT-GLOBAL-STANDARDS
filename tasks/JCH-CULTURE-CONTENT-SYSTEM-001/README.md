# JCH-CULTURE-CONTENT-SYSTEM-001｜匠仓文化非遗故事化内容系统建设

- **Task ID：** JCH-CULTURE-CONTENT-SYSTEM-001
- **所属 ChatGPT Project：** 匠仓文化｜独立商业影像品牌与AI制作体系建设
- **截图所示对话标题：** 匠仓文化商业影视公司建设｜战略与执行…（OBSERVED_ONCE，截图尾部截断）；既有记录“继续测试09娱乐主管”（SOURCE_REPORTED），两者是否同一对话尚未核实
- **任务名称：** 匠仓文化非遗故事化内容系统建设
- **Task Hub：** yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（PUBLIC；仅任务登记、治理与非敏感交接）
- **项目专属仓库：** [yixiaotian-123/jiangcang-heritage-content-system](https://github.com/yixiaotian-123/jiangcang-heritage-content-system)（PRIVATE）
- **项目正式基线分支：** main（当前 HEAD：f9a322ef828e2526b676088b29348743b494110b；2026-12-01本轮核验）
- **原型分支：** prototype/jch-content-workbench-v0.1（HEAD：f6beb52e97c614a3d17d99cbd51ff845b69d66d6；待评审，不合并）
- **核心资料导入 Commit：** 6d6be333e2b388f8ce09d3dbdb0202944fd5cf08
- **当前状态：** ACTIVE / STAGE1_CONDITIONAL_PASS_SOURCE_REPORTED / STAGE2_METHOD_R1.1.1_WORKING_BASELINE_NOT_APPROVED_NOT_FROZEN / STAGE3_ARCHITECTURE_DRAFT_IN_PROGRESS / PROTOTYPE_V0.1_NOT_APPROVED_NOT_FROZEN / LOCAL_MVP_ALPHA_PRESENT_UNCOMMITTED / SECURITY_REGRESSION_14_OF_14_PASS_LOCAL_VERIFIED / FIRST_ADMIN_CREATED_VERIFIED_SETUP_REQUIRED_FALSE / ACTIVE_USERS_1 / ACTIVE_SESSIONS_1 / PROJECTS_0 / DB_VERSION_2 / FIRST_LOCAL_SECURITY_REMEDIATION_ACCEPTED_F1_F2_F3A_F3B_HTTP / HTTPS_PROXY_DEPLOYMENT_BLOCKED / BROWSER_E2E_PENDING / REMAINING_SECURITY_AUDIT_PENDING / GITHUB_APP_SOURCE_NOT_SYNCED / BROWSER_E2E_PENDING / NO_PRODUCTION_DEPLOYMENT / AI_NOT_CONNECTED / PRIVATE_REPO_CREATED_VERIFIED / CHATGPT_CONNECTOR_READ_WRITE_VERIFIED / MAC_REMOTE_LOCAL_STATE_VERIFIED / GEMINI_ACCESS_UNVERIFIED / NO_CASE_PRODUCTION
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
- **本地MVP Alpha：** Mac现场已重新核验：未跟踪/未提交/未同步代码；Node.js + SQLite；自动测试9/9通过、语法检查通过、健康接口HTTP 200。正式数据库只读状态：完整性ok、版本2、用户1、活动会话1、项目0；首次管理员已创建，setupRequired=false。AI未接入、未生产部署、浏览器完整端到端验收未完成。安全审计发现F1、F2、F3-A、F3-B四项问题，尚未修复。
- **真实案例生产：** NOT_STARTED。

## 项目私有仓库与接入状态

- 仓库：https://github.com/yixiaotian-123/jiangcang-heritage-content-system
- Private / main；本轮已通过ChatGPT GitHub Connector读取、写入和逐文件回读验证。
- Gemini / Google AI Studio对私有仓库的读取权限仍为UNVERIFIED。
- Mac Remote：本轮现场读取、Git状态、服务健康与正式数据库只读计数已核验；本地Alpha仍未同步GitHub。Project Sources本轮未检查、未部署。
- 完整阶段成果、架构草案和未来源码只放项目PRIVATE仓库；本PUBLIC Task Hub不存放完整内部架构或敏感业务资料。

## 关键交接文件

- 私有仓库任务入口：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/README.md
- 私有仓库最新快照R05：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-01_R05.md
- 私有仓库上一快照R04（历史保留）：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-01_R04.md
- 私有仓库最新现场核验与安全审计：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-01-live-takeover-and-security-audit.md
- 私有仓库阶段三架构：docs/03_系统架构/总体架构与人机协作蓝图_V1.0-DRAFT.md
- 原型分支：prototype/jch-content-workbench-v0.1（prototype/index.html、prototype/README.md；待用户评审）
- 本Task Hub最新快照R06：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-02_R06.md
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
- 本Task Hub上一快照R04（历史保留）：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-12-01_R04.md
- 本Task Hub最新现场核验与安全审计：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-01-live-takeover-and-security-audit.md
- 本Task Hub最新记录：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-01-first-admin-setup-login-diagnosis.md
- 最新状态补充：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-12-01-main-status-pointer-update.md
- 新聊天接管包：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/JCH-CULTURE-CONTENT-SYSTEM-001_NEW_CHAT_PACKAGE_2026-12-01_R04.md
- Gemini接入研究：tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-11-30-Gemini-GitHub-access-research.md
- 原始阶段二评审记录：notes/2026-11-30-methodology-review.md

## 下一步优先级

1. 第一批本地安全修复验收通过：14/14回归；F1/F2/F3-A及F3-B本地HTTP策略通过。
2. 用户确认后进入第二批核心业务功能开发。
3. HTTPS可信反向代理策略及真实Chrome浏览器E2E保留为发布前安全门禁。
4. 其余XSS、输入边界、备份恢复、迁移、审计原子性和完整业务E2E仍待验证。

## 新对话接管指令

继续使用Task ID JCH-CULTURE-CONTENT-SYSTEM-001。先读取R06 snapshot及其后notes，再核对PRIVATE仓库main当前HEAD与Mac现场。不要重做阶段一研究，不要重写阶段二方法论，不要把V1.0-R1.1.1描述为已批准或冻结。第一批本地安全修复已通过14/14独立回归；经用户确认后进入第二批核心业务功能开发；正式数据库首次管理员已经创建，项目数为0。保护未跟踪app/和正式SQLite数据库；测试只用隔离内存数据库。先处理F3-A、F3-B，再处理F1、F2。每个修改阶段执行测试、检查并等待用户确认；不得擅自提交/同步本地Alpha，不得合并原型分支，不得弱化真实性、HC权责、AI权限和用户审批边界。
