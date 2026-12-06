# JT-OS-APP-001｜源码自动上传功能分支与真实 E2E

- 日期：2026-12-06
- Task ID：`JT-OS-APP-001`
- 所属 Project：全领域专家
- 状态：`SOURCE_AUTO_WATCH_IMPLEMENTED / REAL_GITHUB_E2E_PASS / NOT_MERGED / NOT_ENABLED_IN_PRODUCTION`

## 1. 用户需求

用户要求 GPT 不要只报告问题，而应主动利用已授权 Mac Remote 环境测试并解决。经检查发现，现有 `pushSourceToGithub()` 只有手动按钮/接口，原有 `autoSyncEnabled` 只控制档案/知识快照，并不监听源码变化。

## 2. 功能实现

在独立分支 `feat/jt-source-auto-sync-2026-12-06` 实现源码自动上传：

- Commit：`7f6d81da2e8b7a12e5dd2b2ff82f5ee32d0c1b23`
- 6个文件：`server/sourceAutoSync.ts`、对应测试、`server.ts`、`server/githubSync.ts`、`ConstitutionSyncView.tsx`、`src/types/studio.ts`。
- 文件监听只对 source filter 白名单路径响应。
- 10秒防抖；多文件修改合并为一次快照提交。
- SHA-256 内容指纹避免重复提交。
- 上传串行化；上传期间新变更排队。
- 状态持久化并由 UI 轮询展示。
- UI 增加独立“源码改动后自动上传”开关，默认关闭；显示错误与最近 Commit。
- UI 明确提示：自动上传直接提交到所选分支，不创建 PR；未经审核不要把目标分支设为 main。
- 服务器启动时注册 watcher，但只有 sourceRepo.autoSyncEnabled=true 且 GITHUB_TOKEN 可用时才会上传。

## 3. 真实 GitHub API E2E（VERIFIED）

- 使用临时目录和合成 store，guests=0。
- 测试分支：`test/source-auto-watch-e2e-2026-12-06`。
- basePath：`__source_auto_watch_e2e__`。
- 两个合成源码文件在 10 秒防抖后触发真实 watcher，实际 GitHub Commit：`ee0575a5f7b7141ea31520d82a29828ee84cc1e3`。
- GitHub 回读确认 Commit 恰好包含两个允许文件：`src/auto-a.ts`、`src/auto-b.ts`，内容和 Blob 均可读。
- 合成 `.env`、`coordination/`、`data/`、`node_modules/`、未审核 AI Studio 文件及 Windows drive-prefix 文件名均未进入提交。
- 首次同步后仅修改排除路径，再等待防抖，Commit SHA 未变化；证明排除路径变化不会触发上传。
- 测试 store 的 guests=0，没有读取真实生产 store 或嘉宾数据。

## 4. 验证结果（VERIFIED）

- 全项目：70/70测试通过。
- `npm run lint`：退出码0。
- `npm run build`：退出码0。
- `git diff --check`：退出码0。
- 仅存在既有非阻断 Vite 提示（`__dirname/configLoader=native`、JS chunk >500kB）。

## 5. 生产保护

- 生产 `sourceRepo.autoSyncEnabled` 未打开。
- 当前运行中的应用服务器没有重启，因此新 watcher 尚未加载到当前运行实例。
- 功能分支未合并 main。
- 未向 main 上传任何源码，未触碰生产 `data/store.json`，未读取或上传真实嘉宾资料，未读取 Token 值。
- R2 安全修复仍独立待合并；源码自动上传功能分支基于 R2 最终验证版本。

## 6. 下一步

1. 用户授权合并 R2 安全修复后，先将功能分支更新到最新 main。
2. 复审并合并源码自动上传功能。
3. 重启应用，确认 UI 开关和服务端 watcher 正常加载。
4. 由用户决定目标分支；建议先使用独立开发分支。
5. 生产源码自动上传保持关闭，直到用户明确开启。
