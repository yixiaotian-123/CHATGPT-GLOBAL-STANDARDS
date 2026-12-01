# JCH本机接管核验与MVP Alpha安全审计记录

- Task ID：`JCH-CULTURE-CONTENT-SYSTEM-001`
- 日期：2026-12-01（Asia/Shanghai）
- 记录状态：现场核验与隔离测试已完成；应用代码未修改

## 本机最新状态（Mac Remote现场VERIFIED）

- 本地分支：`feat/jch-mvp-alpha-2026-12-01`
- 本地HEAD：`8580317244be1de8901c9f7e33f46d8d6f7194b2`
- 本地`app/`仍为未跟踪、未提交、未同步GitHub的成果。
- 正式服务监听`127.0.0.1:4310)，健康接口HTTP 200。
- 健康响应：`setupRequired=false`，`database=sqlite`，`aiConnected=false`。
- 正式数据库只读检查：完整性`ok`，`user_version=2`。
- 只读计数：users=1、active_sessions=1、projects=0；唯一用户角色为`SYSTEM_ADMIN`与`PROJECT_OWNER`。
- 结论：首次管理员初始化已完成；尚未建立业务项目。旧R04中“尚未创建管理员”的状态已过时。
- 数据库文件由`app/.gitignore`排除；本轮未读取用户姓名、邮箱、密码哈希或业务数据正文。

## 测试状态

- `npm test`：9/9通过，0失败。
- 全部`.mjs`和`.js`语法检查通过。
- 测试夹具使用`:memory:`数据库；正式数据库未用于测试写入。
- 测试后Git状态未变化，`app/`仍保持未跟踪。

## 当前安全与完整性问题

### F1｜跨项目关系校验缺口（高优先级）

`sources.dossier_id`、`claims.dossier_id`和`cast_assignments.script_version_id`缺少同项目一致性验证。当前代码检查确认缺失；此前隔离测试复现记录保留在项目PRIVATE仓库。

### F2｜冻结后对象仍可修改（高优先级）

`createUserApproval()`会创建不可变冻结快照，但`updateResource()`没有阻止已冻结ProductionPlan与Shots继续PATCH。需要冻结后只读/新版本/supersedes/重新审批策略，不能覆盖历史。

### F3-A｜首次管理员并发初始化竞争（本轮隔离复现VERIFIED）

在独立内存数据库中同时发送两次分块请求，两个`POST /api/setup`均返回201，最终创建2个用户和4条角色关联。需要将首次空库检查、用户/角色、审计和初始会话创建放入原子事务，并增加并发回归测试。

### F3-B｜缺少请求来源头时状态变更请求放行（本轮隔离复现VERIFIED）

在独立内存数据库中，已认证POST同时缺少Origin、Referer和Sec-Fetch-Site，仍返回201并成功创建临时项目。确认来源校验策略不完整；浏览器实际可利用性仍需结合SameSite、CORS与浏览器行为评估。

## 其他未完成验证

- 系统性XSS测试：UNVERIFIED；静态检查发现多个innerHTML点并看到esc()，尚未逐一验证。
- 字段类型/长度边界、浏览器完整CSRF边界、数据库备份恢复、迁移、审计日志原子性、完整浏览器端到端流程：UNVERIFIED。
- 9/9现有测试通过不代表上述安全问题已解决。

## 执行边界

本轮仅执行读取、只读状态检查、健康GET、正式数据库只读计数、内存数据库隔离测试、语法检查和GitHub资料读取。没有修改应用代码、没有写入正式数据库、没有创建业务项目、没有再次初始化账号、没有提交或同步本地Alpha代码。

## 下一步建议

1. F3-A：原子化首次管理员初始化并补充并发回归测试（仅内存数据库）。
2. F3-B：明确并严格执行状态变更请求来源策略，保留Chrome loopback兼容。
3. F1：补齐三类跨项目关联校验与拒绝测试。
4. F2：落实冻结目标不可变和新版本审批机制。
5. 补齐XSS、输入边界、备份恢复、日志原子性与浏览器端到端验收。
6. 完成审计和用户确认后，再讨论受控同步本地Alpha。
