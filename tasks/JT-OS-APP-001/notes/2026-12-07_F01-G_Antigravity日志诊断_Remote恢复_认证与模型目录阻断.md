# JT-OS-APP-001｜F01-G Antigravity 日志诊断、Remote 恢复与认证/模型目录阻断

- 日期：2026-12-07
- Task ID：JT-OS-APP-001
- 所属 ChatGPT Project：全领域专家
- 子任务：FIX01-R2-F01-G 敏感目录过滤修复
- 状态：REMOTE_RESTORED / LOCAL_BRANCH_SYNCED / ANTIGRAVITY_AUTH_AND_MODEL_CATALOG_BLOCKED / CODE_NOT_IMPLEMENTED
- 证据：本轮 Mac Remote 实际读取或官方公开文档；未读取或记录任何 token、API key、Cookie 或账号凭据。

## 一、Remote 恢复（VERIFIED）

- Desktop Commander 设备 192.168.2.220（MacBook-Pro.local）于 2026-12-07 09:46 显示 Online，Last seen 33s ago。
- 远程 start_process 成功执行 date、hostname。
- 先前的 Desktop Commander Remote 超时问题已恢复；其官方支持 case 已记录 resolved。

## 二、本机工程分支同步（VERIFIED）

工程：/Users/jitaji/antigravity/匠心Talk｜栏目制片操作系统

- 分支：fix/jt-os-source-sync-filter-r2-2026-12-06
- 任务单修正前本地 HEAD：df541182468b7c68c0de6198ee2aa0540b9765b0
- 远程 R2 HEAD：47f43fcb37b26a993e2e18a305a5130cb516b449
- 已执行 git fetch origin fix/jt-os-source-sync-filter-r2-2026-12-06 与 git merge --ff-only origin/fix/jt-os-source-sync-filter-r2-2026-12-06。
- Fast-forward 成功，本地 HEAD 更新至 47f43fcb37b26a993e2e18a305a5130cb516b449。
- 更新后 git status --short 为空，工作区 CLEAN。
- 本次仅快进任务单 21 行范围修正；未改代码、未合并 main。

## 三、Antigravity Agent 失败根因证据（VERIFIED）

截图错误：
Unknown: Agent execution terminated due to error.

实际读取：
- ~/Library/Logs/Antigravity/language_server.log
- ~/Library/Logs/Antigravity/main.log

Language server 日志在 09:42—09:46 多次记录：
- failed to construct executor: unknown model key MODEL_PLACEHOLDER_M437: model not found
- unknown model key MODEL_PLACEHOLDER_M437: model not found
- error getting token source: You are not logged into Antigravity.
- Cloud projects / summaries / model catalog polling failed due to token source unavailable。
- Auth mode is unspecified, skipping fetchAvailableModels and returning empty response。

以上说明当前本地 Antigravity 会话没有可用的登录 token source，且所选模型标识未能解析；Executor 因模型 key 无法识别而创建失败。不能把这一错误解释为 JT-OS 源码问题。

## 四、网络与代理验证（VERIFIED）

- Mac 通过直接 curl（未显式指定代理）访问 Google 服务超时；该直接请求没有走系统代理。
- macOS 系统代理设置：
  - HTTP/HTTPS proxy：127.0.0.1:21082
  - SOCKS proxy：127.0.0.1:21083
- 本地代理监听进程存在。
- Antigravity language_server 进程环境中 HTTP_PROXY / HTTPS_PROXY 均设置为 http://127.0.0.1:21082。
- 显式经本地 HTTP proxy 访问以下 HTTPS 端点，均成功完成 CONNECT 200 与 TLS 握手：
  - daily-cloudcode-pa.googleapis.com
  - generativelanguage.googleapis.com
  - oauth2.googleapis.com
  - github.com
- 根路径返回 HTTP 404（对这些 API host 的无路径探测属预期，不代表 TLS 失败）。
- 访问 GitHub HTTPS 返回 HTTP 200。
- 因此不是 Mac 全局断网，也不能简单归因为语言服务器未设置代理。当前可验证的直接阻断是 Antigravity auth token source 缺失及 model catalog / model key 解析失败；之前日志的 net::ERR_NETWORK_CHANGED 仍是可能的诱因之一，但其因果关系尚未验证。

## 五、Antigravity 安装状态（VERIFIED）

- 当前运行进程来自：/Volumes/Antigravity/Antigravity.app
- 当前运行版本：2.36.0
- 该路径位于挂载卷；main.log 多次记录 AutoUpdater 无法在只读卷更新：
  Cannot update while running on a read-only volume
- /Applications/Antigravity.app 另有旧版本 2.0.6。
- 本机为 Apple Silicon（uname -m = arm64）。
- Google 官方 Download 页面当前显示 Antigravity App v2.38.0，Apple Silicon 下载入口可用。
- 官方 v2.38.0 Changelog（2026-12-03）记录了多项桌面端修复；当前运行的 2.36.0 落后两个版本。
- 未替换 /Applications/Antigravity.app、未卸载或关闭运行中的应用；未清理缓存或认证数据。

官方来源：
- Download：https://antigravity.google/download/
- Changelog：https://antigravity.google/docs/changelog/
- Authenticate：https://antigravity.google/docs/install/

## 六、下一步建议

1. 先在 Antigravity 中重新完成 Google 账号登录（Settings > Account / Sign in），刷新本地 token source；不要清空整个用户数据目录。
2. 登录成功后，新建独立测试对话，从模型选择器中重新选择当前账号实际可用的模型；确认不再出现 MODEL_PLACEHOLDER_M437。
3. 建议将官方 v2.38.0 Apple Silicon 版本正确安装到 /Applications，替换现有旧版 2.0.6，并从 /Applications 启动；不要继续从只读挂载卷运行。替换旧应用前需用户确认。
4. 确认 Antigravity 能成功完成一个简单只读提示后，再恢复 F01-G 开发任务；继续严格按现有任务单执行。
5. F01-G 代码修改、测试、提交、推送目前均未完成，必须明确保持此状态。

## 七、保护边界

- 未修改 Antigravity 账号、Keychain、用户配置或缓存。
- 未替换应用、未重启 Antigravity。
- 未修改 JT-OS 业务代码或生产数据。
- 未合并 main、未部署、未开启源码自动上传或档案自动同步。
