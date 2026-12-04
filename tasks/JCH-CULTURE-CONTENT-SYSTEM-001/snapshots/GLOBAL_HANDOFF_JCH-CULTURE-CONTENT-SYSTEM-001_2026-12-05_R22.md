# GLOBAL HANDOFF｜JCH-CULTURE-CONTENT-SYSTEM-001｜R22

- Task ID：JCH-CULTURE-CONTENT-SYSTEM-001
- 所属 ChatGPT Project：匠仓文化｜独立商业影像品牌与AI制作体系建设
- 任务名称：匠仓文化非遗故事化内容系统建设
- 日期：2026-12-05（Asia/Singapore，UTC+08:00）
- 当前主线：MVP Alpha工作台启动、导航初始化修复与浏览器验收
- 当前状态：ROOT_CAUSE_VERIFIED / FIX_IMPLEMENTED_LOCAL / SYNTAX_PASS / REGRESSION_43_OF_43_PASS / HEADLESS_CHROME_UI_E2E_7_OF_7_PASS / ZERO_UNCAUGHT_EXCEPTIONS / LOCAL_4310_HEALTH_200 / FORMAL_SQLITE_V3_READONLY_CHECK_PASS / REAL_CHROME_DASHBOARD_RENDERED / MANUAL_POINTER_CLICK_UNVERIFIED / TEMP_TEST_CLEANUP_VERIFIED / LOCAL_SOURCE_UNCOMMITTED_9_FILES_PROTECTED / PRIVATE_SOURCE_NOT_SYNCED / NOT_DEPLOYED
- 本轮新增记录：[导航初始化故障修复与UI验收](../notes/2026-12-05-mvp-alpha-ui-navigation-init-fix.md)

## 1. 背景、最终目标与当前主线

建立匠仓文化专属、可实际运行的中国文化与非遗故事化内容生产系统，连接选题研究、证据管理、故事创作、IP动态选角、导演制作、真实性审核、审批冻结、交付和发布复盘。系统能力必须通过真实软件运行和真实项目验证，不以制度文件或提示词数量替代。

当前主线为MVP Alpha 0.1既有Fix-01至Fix-05成果保护基础上的运行与UI验收。本轮只修复前端启动链中缺失的项目权限刷新函数，不重构整体架构、不新增业务模块。

## 2. 历史阶段状态（继承有效结论）

- 阶段一研究报告V1.1：有条件通过；原片直看和部分一手来源缺口仍保留。
- 阶段二系统制度V1.0-R1.1.1：工作基线，NOT_APPROVED / NOT_FROZEN。
- 阶段三总体架构、人机协作蓝图、MVP范围和五工作区原型仍为DRAFT/待评审，不因MVP代码运行而自动批准。
- Fix-01至Fix-04：已按此前用户验收状态保留。
- Fix-05A：按此前用户继续下一步指示视为接受；Fix-05B：用户明确验收；Fix-05C及完整Fix-05：独立全链路审计43/43测试通过。此前Fix-05整体验收状态不由本轮擅自改变。
- R19：正式活动SQLite通过项目实际openDatabase()入口完成V2→V3迁移；36表/63个非内部结构对象、integrity_check=ok、foreign_key_check=0，历史数据保护已记录。
- R20：历史记录中的4310服务重启和health 200保留。
- R21：真实管理员登录验证；独立SQLite内存数据库API集成测试101/101 PASS；8项负向权限/流程检查全部正确拒绝。R21测试未使用正式活动数据库。

## 3. 本轮故障根因与修复（VERIFIED）

Mac接管现场发现4310端口当时无监听进程，服务已停止；这与R21历史记录中的运行状态不一致。按既有npm start启动后health恢复HTTP 200。

前端根因：
1. app/web/app.js中的refreshProjects()调用refreshProjectAccess()，但文件中不存在该函数。
2. showApp()在refreshProjects()完成后才执行bindShell()。
3. ReferenceError导致初始化中断，导航监听器未绑定。
4. init()捕获showApp()的整体异常并重新显示登录界面，使有效会话表现为登录/页面启动异常。

本轮仅在本机app/web/app.js补入refreshProjectAccess()：
- 无当前项目或无当前用户时将state.projectAccess置null；
- 有项目时调用既有/api/projects/:id/members接口；
- 按当前user_id筛选仍启用的成员，写入access_level；
- 不新增API、数据库字段、迁移或业务表。
完整实施与证据见本轮Note。

## 4. 本轮验证证据（VERIFIED）

### 本机与回归
- node --check app/web/app.js：PASS。
- 完整npm test：43/43 PASS，0失败。
- git diff --check：PASS。
- 本机4310通过既有npm start启动，GET /api/health HTTP 200。
- 正式活动SQLite只读检查：PRAGMA integrity_check=ok；PRAGMA foreign_key_check无异常行；PRAGMA user_version=3。
- 正式数据库未新增或修改项目、内容、研究、剧本、制作、资产、审批、交付等业务记录；正常应用认证流程会更新认证会话元数据。

### 隔离Chrome UI E2E
- 使用独立临时SQLite、独立Chrome headless profile、4311和9223临时端口。
- 管理员首次设置和登录PASS。
- 六个主导航页全部执行click并等待面包屑及页面主标题完成渲染：6/6 PASS。
- 团队与权限页PASS。
- 总计7/7页面通过，Runtime未捕获异常0。
- 清理后确认4311/9223无监听、临时测试进程/profile无残留。

### 正式Chrome观察
- 正式Chrome硬刷新后成功显示项目与内容总览工作区。
- 当前数据库显示项目、内容单元、任务、资产数量均为0；这是当前空业务状态，不表示数据丢失。
- 正式Chrome人工鼠标逐项点击仍UNVERIFIED。Remote UI输入在本轮多次改变了焦点/活动标签，未将不可靠的输入动作作为人工点击证据。隔离Chrome DOM click测试为PASS，不冒充人工鼠标验收。

## 5. 当前现场、文件与Git保护

- 本地路径：/Users/jitaji/Documents/GitHub/jiangcang-heritage-content-system
- 分支：feat/jch-mvp-alpha-source-sync-2026-12-02
- 本轮接管时HEAD：475bbfc17e958473f1a611a40a16112a07252436
- 当前仍为9个未提交文件：
  - M app/server.mjs
  - M app/src/db.mjs
  - M app/src/domain.mjs
  - M app/src/resources.mjs
  - M app/test/domain.test.mjs
  - M app/web/app.js
  - ?? app/migrations/003_deliverables_director_freeze_binding.sql
  - ?? app/src/migrations.mjs
  - ?? app/test/migrations.test.mjs
- 本轮修复增加在既有未提交app/web/app.js内；9文件集合保持不变。
- 未执行reset、clean、stash、commit、push、merge、rebase或部署。
- PRIVATE仓库源码未同步；PUBLIC Task Hub只归档非敏感记录，不保存源码Diff、密码、Token、Cookie或商业秘密。

## 6. 未完成事项与能力边界

- 正式Chrome人工鼠标导航点击：UNVERIFIED，需用户在当前页面确认。
- HTTPS反向代理可信边界：PENDING。
- 是否存在独立远程托管生产数据库：UNKNOWN。
- AI接入：未连接。
- 真实文化/非遗案例端到端生产：NOT_STARTED。
- 研究报告、制度、架构和原型仍按此前DRAFT/待审批状态管理；代码测试通过不等于这些文档已批准。
- 用户尚未授权本轮提交、推送、合并、部署或Project Sources更新。

## 7. 下一阶段优先级

1. 用户在正式Chrome当前工作台点击「选题与研究」，确认真实鼠标交互；若通过，再升级为VERIFIED。
2. 用户确认后建立第一个正式内容项目；不得为UI测试创建正式业务数据。
3. 继续HTTPS可信代理边界核验。
4. 核实远程托管生产数据库是否存在。
5. 规划真实文化/非遗案例端到端验证。
6. 保护9个未提交文件；任何commit/push/merge/deploy/Project Sources更新分别等待明确授权。

## 8. 新对话接管指令

继续Task ID JCH-CULTURE-CONTENT-SYSTEM-001。先读取本R22、2026-12-05导航修复Note、Task README及PRIVATE Fix-05全链路审计，再核对Mac现场。导航初始化根因已定位并修复；语法PASS、完整npm test 43/43 PASS、隔离Chrome UI E2E 7/7 PASS、未捕获异常0；正式Chrome硬刷新后显示项目总览。正式Chrome人工鼠标点击仍UNVERIFIED，需用户确认。4310 health 200；正式SQLite V3只读完整性检查通过。9个本地未提交文件和HEAD继续保护，不得reset/clean/stash/commit/push/merge/rebase/deploy。当前0项目为实际空状态，不是数据丢失。用户确认后再创建首个正式项目。
