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

## 7. 最终归档与回读（VERIFIED）

- 软件功能分支报告：`coordination/ANTIGRAVITY_TO_GPT/2026-12-06_JT-OS-APP-001_SOURCE_AUTO_SYNC_REPORT.md`；Commit `987609a8ab228d4efb803014e7504ec0132d6aa7`；Blob `295b22fe145b7fec0abe5a74c1afecdbb15570c9`。
- 软件功能分支最终 HEAD：`987609a8ab228d4efb803014e7504ec0132d6aa7`；相对当时 main ahead 8 / behind 3（main 后续新增项目状态/治理文档提交；功能分支未合并）。
- Task README 更新 Commit：`606467703bc691fbf62e0d0387014e25899b59dc`；Blob `d0047acd2f133dfe9d741a826acf56811b4c83cb`。
- PROJECT_REGISTRY V1.4.78 Commit：`d92bca41529e2a52f1b363bcf6d03f2ad78eff3b`；Blob `3fdb3a56670a6c1835066eb0498aa308ab116f92`。
- CHANGELOG 1.50.49 Commit：`37840bf979b7c31b12725ac51739f49ccd47d272`；Blob `b4024b3bd760ee3b24389ec4ed5632300c8cdc0c`。
- 软件仓库 `coordination/PROJECT_STATUS.md` 更新 Commit：`bba813dcd38bbee3597a8e66efc03972c4626f9c`；Blob `eb7270c496644233c66749fa1967b0506633d94e`。
- 本记录初始 Commit：`c63a7c43b8c16818d4887b5986d77a3caae27977`；初始 Blob：`74ce12c628630a55b460442b7c89c84e016dc68a`。本次补充后重新回读核验。

- Task README final branch/report reference correction Commit：`ed71f544ae29238eba0518fbdf3514060e72cbf9`；Blob：`ef71c69c9ea23f5abaf782eeb6b9585975267d57`。

- 软件仓库 `coordination/PROJECT_STATUS.md` 最终补充源码自动上传报告 Commit/HEAD 的更新 Commit：`b6d1da64325d524b933b464529fd6d7c393abc23`；Blob：`e25d83ded150d702997d5b3e23e2c4705ddce390`。
- Task Hub 本记录最后一次回读 Blob：`fdc1e41b2f49adbdbab6f2d8640ea484816bc7af`（后续本次补充后会生成新 Blob）。

- 本轮最后一次 Mac Remote 本地分支/工作区回读因设备无响应超时（`BLOCKED`）；GitHub 远程功能分支 HEAD、报告文件、Commit 与 Blob 已独立回读验证。由于未重启应用服务，当前运行实例未确认加载新 watcher；生产开关仍未更改。
