# GLOBAL HANDOFF｜JCH-CULTURE-CONTENT-SYSTEM-001｜R04

- Task ID：JCH-CULTURE-CONTENT-SYSTEM-001
- ChatGPT Project：匠仓文化｜独立商业影像品牌与AI制作体系建设
- 任务名称：匠仓文化非遗故事化内容系统建设
- 原对话标题：继续测试09娱乐主管（SOURCE_REPORTED）
- 日期：2026-12-01
- 状态：ACTIVE / LOCAL_MVP_ALPHA_PRESENT_UNCOMMITTED / INITIAL_TESTS_8_OF_8_PASS / GITHUB_APP_SOURCE_NOT_SYNCED / BROWSER_VISUAL_QA_PENDING / NO_PRODUCTION_DEPLOYMENT
- 最后核验：2026-12-01

## 最终目标
建设匠仓文化专属、可实际运行的中国文化与非遗故事化内容生产系统，覆盖选题研究、证据溯源、故事、动态IP、导演制作、AI/实拍素材、真实性审核、版本归档、交付和发布复盘。以真实软件能力和真实项目结果验收。

## 关键状态修正
此前交接称“无后端/无MVP”。2026-12-01通过授权Mac Remote现场检查发现，本地已有Node.js + SQLite MVP Alpha代码。该代码目前是未跟踪成果，未提交、未同步GitHub。必须以现场状态修正此前判断。

## 阶段状态
- 阶段一：V1.1有条件通过（SOURCE_REPORTED），原片直看和一手资料缺口保留。
- 阶段二：V1.0-R1.1.1工作基线，NOT_APPROVED / NOT_FROZEN。
- 阶段三：架构蓝图与MVP验收草案仍为DRAFT；五工作区纯HTML交互原型V0.1在独立分支保留。
- 本地MVP Alpha：OBSERVED_ONCE；测试8/8通过，语法检查通过，基础HTTP烟雾测试通过。
- 浏览器视觉/人工交互验收：UNVERIFIED。
- GitHub app源码同步：NOT SYNCED。
- 正式部署：NOT STARTED；AI模型/平台发布尚未接入。

## 本地现场与保护
- Mac Remote授权设备上的本地项目仓库；完整绝对路径仅保留在项目PRIVATE仓库交接中。
- 当前本地分支：feat/jch-mvp-alpha-2026-12-01。
- HEAD：8580317244be1de8901c9f7e33f46d8d6f7194b2（当时与origin/main一致）。
- Git状态：?? app/，整个app目录未跟踪。
- app含Node服务端、SQLite schema/本地DB、认证/会话、HC权限、领域逻辑、资源API、六工作区前端和测试。
- 本地SQLite数据库及WAL/SHM未读取业务内容，严禁删除、覆盖、迁移。
- 未对app执行add/commit/stash/reset/clean；未上传app至GitHub。
- 本轮测试使用独立临时数据库，测试服务停止，临时DB删除。

## 验证证据
- `npm test`：8 tests / 8 pass / 0 fail。
- 对server.mjs、src/*.mjs、web/app.js、test/*.mjs执行node --check，全部通过。
- 临时数据库启动服务，127.0.0.1:4319启动成功；/api/health、/、/styles.css、/app.js均HTTP 200；未登录/api/me返回401；安全响应头存在。
- 服务已停止，4319端口不再监听。
- 测试覆盖认证、项目持久化、HC-A1事实签发、剧本Claim关联、G2三岗位签核、项目负责人审批冻结、视觉来源/表达用途区分、唯一OWNER/HC-00六态、项目成员隔离。

## 保护约束
1. 未跟踪app/和本地数据库是现有成果，未经明确授权不得覆盖、删除、清理或提交。
2. 不触碰现有app/data/jch.sqlite业务数据；所有测试使用临时数据库。
3. 不对公网/局域网开放；默认只监听127.0.0.1。
4. AI尚未接入，不宣称自动研究、生成或发布已实现。
5. 纯HTML原型与Node+SQLite Alpha是不同成果，不混为一谈。
6. HC-A1事实核查四态与HC-00任务六态分离；AI无事实签发/用户审批权；G1-G4与四个用户冻结节点独立。
7. 未读取的HC-B2配置不得臆造。

## 下一步主线
由助手继续接管和审计本地MVP Alpha，而非要求用户自行做产品评审：
1. 安全审计认证、会话、CSRF、XSS、项目隔离、输入验证和审计日志。
2. 逐工作区核对前端、API与数据模型，发现假交互/未闭环功能。
3. 用独立临时SQLite数据库做端到端测试。
4. 按风险排序小步修复并回归，保护本地未提交成果。
5. 完成验收后再受控同步GitHub项目分支；正式部署前完成备份恢复、HTTPS、权限和并发审计。

## 新聊天接管
继续使用JCH-CULTURE-CONTENT-SYSTEM-001。先读取R04和其后notes，核对Mac本地分支/status/HEAD和未跟踪app；核对GitHub私有仓库main与原型分支。不得覆盖、提交或清理app/及SQLite数据。主线是由助手继续安全审计、业务闭环审计与隔离数据库端到端测试。
