# JCH-CULTURE-CONTENT-SYSTEM-001｜MVP Alpha导航初始化故障修复与UI验收记录

- 日期：2026-12-05（Asia/Singapore，UTC+08:00）
- Task ID：JCH-CULTURE-CONTENT-SYSTEM-001
- 所属 ChatGPT Project：匠仓文化｜独立商业影像品牌与AI制作体系建设
- 当前主线：MVP Alpha工作台启动与真实浏览器导航验收
- 状态：ROOT_CAUSE_VERIFIED / FIX_IMPLEMENTED_LOCAL / SYNTAX_PASS / REGRESSION_43_OF_43_PASS / HEADLESS_CHROME_UI_E2E_7_OF_7_PASS / ZERO_UNCAUGHT_EXCEPTIONS / LOCAL_4310_HEALTH_200 / MANUAL_POINTER_CLICK_UNVERIFIED / LOCAL_SOURCE_UNCOMMITTED_9_FILES_PROTECTED / NOT_PUSHED / NOT_DEPLOYED

## 1. 故障与根因（VERIFIED）

现场接管时，Mac上的4310端口没有监听进程，`curl http://127.0.0.1:4310/api/health` 返回连接拒绝。此前R21记录中的服务运行状态与本次现场不一致；本次以现场检查为准。

恢复服务后，Chrome可访问工作台，但初始化无法稳定进入业务界面。源码核对发现：

1. `app/web/app.js` 的 `refreshProjects()` 调用了 `refreshProjectAccess()`。
2. 整个前端文件中没有该函数定义。
3. `showApp()` 先执行并等待 `refreshProjects()`，之后才调用 `bindShell()`。
4. 因此缺失函数触发ReferenceError，导致导航事件监听器未完成绑定。
5. `init()` 的异常捕获范围包含整个 `showApp()`，初始化异常会被误处理为重新显示登录页；这会让有效登录会话看起来像登录失败。

数据库会话元数据的只读检查显示有效会话的last_seen_at在页面访问后更新；问题不是简单的密码错误。

## 2. 最小修复（VERIFIED）

仅在本机未提交的 `app/web/app.js` 中补充 `refreshProjectAccess()`：

- 无当前项目或无当前用户时，将 `state.projectAccess` 设为null并返回。
- 有当前项目时，读取现有 `GET /api/projects/:id/members` 接口。
- 找到当前用户且仍启用的成员记录，将其access_level写入 `state.projectAccess`。
- 未找到有效成员记录时设为null。
- 未新增API、数据库字段、迁移或业务表。
- 原文件中的既有未提交改动完整保留；仅增加缺失的前端函数。

## 3. 验证证据（VERIFIED）

### 本机原工作区

- `node --check app/web/app.js`：PASS。
- 完整 `npm test`：43/43 PASS，0失败。
- `git diff --check`：PASS。
- 4310服务通过既有 `npm start` 启动，`GET /api/health` 返回HTTP 200。
- 正式活动SQLite只读检查：`PRAGMA integrity_check=ok`；`PRAGMA foreign_key_check`无异常行；`PRAGMA user_version=3`。
- 未创建或修改项目、内容单元、研究、资产、剧本、制作、审批或交付业务记录。应用正常启动和认证流程会更新认证会话元数据。

### 隔离Chrome UI端到端测试

使用独立临时SQLite、独立临时Chrome headless profile及4311/9223临时端口，不连接正式数据库：

- 首次管理员设置与登录：PASS。
- 六个主导航页（项目总览、选题与研究、创意故事、导演制作、质量审批、交付复盘）：逐一触发DOM click，并等待面包屑和页面主标题完成渲染，6/6 PASS。
- 团队与权限页：PASS。
- 合计7/7页面通过，未捕获运行时异常0。
- 临时Chrome、服务进程、测试profile清理后，复查4311/9223无监听，临时测试进程无残留。

### 正式Chrome页面观察

- 正式Chrome对4310页面执行硬刷新后，成功显示登录用户的「项目与内容总览」工作区，页面统计和空项目状态正常显示。
- 当前账号下项目、内容单元、任务和资产均为0；这是当前数据库的实际空状态，不代表数据丢失。
- **真实Chrome中人工鼠标逐项点击的独立验收仍标记UNVERIFIED**：Remote的UI输入在本轮多次将焦点切换至其他已打开标签页，未将该输入过程当作可靠的人工点击证据。隔离Chrome的DOM click E2E为PASS，不把它冒充为人工鼠标测试。

## 4. 当前代码与数据保护（VERIFIED）

- 本地路径：`/Users/jitaji/Documents/GitHub/jiangcang-heritage-content-system`
- 分支：`feat/jch-mvp-alpha-source-sync-2026-12-02`
- 本轮接管时HEAD：`475bbfc17e958473f1a611a40a16112a07252436`
- 当前仍为9个未提交文件，文件集合与接管时一致：
  - M `app/server.mjs`
  - M `app/src/db.mjs`
  - M `app/src/domain.mjs`
  - M `app/src/resources.mjs`
  - M `app/test/domain.test.mjs`
  - M `app/web/app.js`
  - ?? `app/migrations/003_deliverables_director_freeze_binding.sql`
  - ?? `app/src/migrations.mjs`
  - ?? `app/test/migrations.test.mjs`
- 本次新增的导航初始化修复保留在第六个文件 `app/web/app.js` 内。
- 未执行reset、clean、stash、commit、push、merge、rebase或部署。
- PRIVATE源码仓库未同步；PUBLIC Task Hub仅归档非敏感状态与交接，不上传源码Diff或凭证。

## 5. 服务与正式数据状态

- 本次接管时4310服务已停止；按既有 `npm start` 正常启动后，当前4310 health为HTTP 200。
- 活动SQLite的只读结构检查为V3，完整性检查通过。
- 正式数据库没有新增业务项目或内容数据；认证会话元数据由正常登录/访问流程更新。
- AI连接仍未启用。
- HTTPS可信代理边界、远程托管生产数据库是否存在、真实业务案例端到端生产均未验证。

## 6. 与历史阶段的关系

- Fix-01至Fix-04：已验收。
- Fix-05A：按用户继续下一步指示视为接受。
- Fix-05B：用户明确验收。
- Fix-05C及Fix-05全链路：历史独立审计43/43通过，等待/遵循此前用户验收状态；本次没有重开或改变其冻结结论。
- R21：真实管理员登录与101/101隔离API集成测试记录保留；本次补充真实浏览器导航初始化修复和7/7 headless Chrome UI E2E证据。

## 7. 下一步优先级

1. 用户在当前正式Chrome工作台手动点选「选题与研究」，确认真实鼠标交互；若通过，人工点击状态再升级为VERIFIED。
2. 用户确认后，在项目总览建立第一个正式内容项目；不要为UI测试创建正式业务数据。
3. 后续继续HTTPS可信代理边界核验与远程生产数据库存在性核验。
4. 真实业务案例验证须单独立项推进。
5. 9个未提交源码文件继续保护；源码提交、推送、合并、部署及Project Sources更新分别等待明确授权。

## 8. 新对话接管指令

继续Task ID JCH-CULTURE-CONTENT-SYSTEM-001。先读取本记录、R21状态和PRIVATE Fix-05全链路审计，再核对Mac现场。当前已修复 `refreshProjectAccess()` 缺失导致的showApp初始化失败和导航未绑定问题；语法检查PASS、完整npm test 43/43 PASS、隔离Chrome UI E2E 7/7 PASS且无未捕获异常；正式Chrome硬刷新后已显示项目总览。正式Chrome人工鼠标点击仍UNVERIFIED，需由用户在当前页面确认。4310服务当前health 200；正式SQLite V3只读完整性检查通过。9个本地未提交文件和原HEAD继续保护，不得reset/clean/stash/commit/push/merge/rebase/deploy。不得把0个项目误判为数据丢失；用户确认后再建立第一个正式项目。
