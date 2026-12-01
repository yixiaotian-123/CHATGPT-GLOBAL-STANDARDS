# JCH-CULTURE-CONTENT-SYSTEM-001｜2026-12-01 首次管理员初始化与登录故障定位

- Task ID：JCH-CULTURE-CONTENT-SYSTEM-001
- 记录类型：本地运行与账号初始化故障诊断
- 状态：ROOT_CAUSE_VERIFIED / FIRST_ADMIN_NOT_CREATED / USER_ACTION_REQUIRED
- 时间：2026-12-01 Asia/Shanghai

## 已核实现场

1. 浏览器中此前打开的 `http://127.0.0.1:4320/` 是临时测试端口，测试完成后已停止；该端口当前无服务。
2. 正式本地工作台服务已在 `127.0.0.1:4310` 运行，进程PID 49710，工作目录为项目的 `app/`。
3. 该服务打开的是项目正式本地SQLite数据库。
4. 对数据库执行只读检查：`PRAGMA integrity_check` 返回 `ok`；users=0、sessions=0、projects=0；user_version=1。
5. 正式工作台 `GET /api/health` 返回200，`setupRequired=true`。
6. Chrome已打开正确地址 `http://127.0.0.1:4310/`，页面显示FIRST-RUN SETUP/建立工作台管理员，而非普通登录页。
7. 未读取或记录用户密码；未提交管理员初始化表单；未创建账号；未更改或删除任何用户/项目数据。

## 根因

当前正式数据库没有任何用户账号，所以尚不具备可登录账号。首次使用必须通过 `POST /api/setup` 创建第一个管理员/项目决策者账号；系统没有默认密码。此前4320临时测试页面不可作为正式登录入口。

## 隔离测试

使用独立临时SQLite数据库验证初始化与认证流程：
- health.setupRequired=true；
- 首次setup返回201；
- 返回会话可通过/api/me验证（200）；
- 使用同一测试账号执行login返回200；
- 再次setup返回409 / SETUP_ALREADY_DONE。
测试账号和临时数据库仅用于测试，已清理；不涉及正式数据库。

## 用户下一步

在Chrome当前打开的正确页面 `http://127.0.0.1:4310/` 完成首次管理员初始化：
- 检查显示名称和邮箱；
- 设置自己掌握的强密码，至少12个字符；
- 点击“创建账号并进入工作台”一次。
不要在聊天中发送密码。初始化成功后系统会建立会话并进入工作台，之后才使用普通登录流程。

## 保护与状态

- 正式数据库完整性检查通过，未修改用户/项目数据。
- 不重置数据库、不删除SQLite/WAL/SHM、不创建默认密码。
- 正式工作台服务保持在127.0.0.1:4310本机监听。
- 账号创建状态：NOT_STARTED（等待用户本人提交初始化表单）。
- 登录功能隔离测试：VERIFIED；真实账号登录：NOT YET TESTED。
