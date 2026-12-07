# JT-OS-APP-001｜F01-G GPT 独立复审：Collector 通过与 Watcher 集成边界

- **Task ID**：`JT-OS-APP-001`
- **所属 ChatGPT Project**：全领域专家
- **任务名称**：匠心Talk栏目制片操作系统维护与专业知识接入
- **日期**：2026-12-07
- **复审状态**：`R2_CORE_FILTER_COLLECTOR_REVIEW_PASS / WATCHER_INTEGRATION_FOLLOWUP_REQUIRED / NOT_MERGED`
- **证据通道**：Mac Remote 本地命令执行；ChatGPT GitHub Connector 对软件仓库及 Task Hub 当前 main 的读取；用户提供的 Antigravity 执行记录作为来源报告。

## 一、当前版本与现场状态（VERIFIED）

软件仓库：`yixiaotian-123/jiangxintalk-os-app`（PRIVATE）

- R2 分支：`fix/jt-os-source-sync-filter-r2-2026-12-06`
- R2 远程 HEAD：`11fc384ffda3bd0a4dffa11c73357c00f5b95ed7`
- 本地 Mac Remote 当前分支与 HEAD：同上；`git status --short --branch` 显示工作区干净，且与 `origin` 跟踪分支一致。
- F01-G 代码提交：`a483a45c0af9cafc4f152f108b31c4f0d341bdf2`
- F01-G 执行报告提交 / R2 当前 HEAD：`11fc384ffda3bd0a4dffa11c73357c00f5b95ed7`
- `src/lib/sourceSyncFilter.ts` Blob：`3fd8ca81ca03ada58c72f0c25a6fa1b0369697a1`
- `src/lib/sourceSyncFilter.test.ts` Blob：`94011cc59ab70dcfaadf81a8fcc9b7554b76c37c`
- 执行报告 Blob：`1f8706d6eef0e843a655a1236ea224ad474ab47d`
- 本轮独立复审未修改软件仓库文件、分支或提交。

分支对照：

- 软件仓库 `main` HEAD：`4226d1ff58c6b97f6fba142f69dc95c449c5f2bc`
- R2 HEAD：`11fc384ffda3bd0a4dffa11c73357c00f5b95ed7`
- 源码自动上传功能分支 HEAD：`987609a8ab228d4efb803014e7504ec0132d6aa7`
- GitHub Compare 显示 R2 相对 main ahead 10 / behind 7；反向比较确认 main 独有的 7 个提交只修改 `coordination/PROJECT_STATUS.md`。未执行合并、rebase 或 cherry-pick。

## 二、F01-G 共享过滤器与 Collector 复审（VERIFIED / PASS）

实际读取 R2 分支代码与测试，确认：

1. 原 `EXCLUDED_DIRS` 14 项完整保留。
2. 新增模块私有、不可变更导出的 `SENSITIVE_DIRS` 集合，覆盖 `secret`、`secrets`、点前缀变体、`credential`、`credentials`、`.ssh`、`.aws`、`.azure`、`.gcloud`、`.kube`、`.docker`、`.gnupg`。
3. `isExcludedSourceDir()` 对目录名统一小写比较，并拒绝 `.env` 与所有 `.env.*` 目录段。
4. `classifyWorkspaceRelativePath()` 对父目录段调用同一 `isExcludedSourceDir()`；文件名本身继续走文件白名单/敏感文件名规则。
5. 根目录精确文件 `.env.example` 仍通过 `ALLOWED_EXACT_FILES`；作为父目录时，其子文件被拒绝。
6. `private`、`config`、`auth`、`src`、`public` 等正常目录未被泛化屏蔽。
7. `collectWorkspaceSourceFiles()` 的真实递归入口直接调用共享 `isExcludedSourceDir(entry.name)`，敏感目录在递归前进入 `skipped`。

本轮在 Mac Remote 对当前 R2 工作区重新执行：

| 检查 | 命令 | 实际结果 |
|---|---|---|
| 定向过滤器与 Collector 临时目录测试 | `node --import tsx --test src/lib/sourceSyncFilter.test.ts` | `VERIFIED / PASS`，12/12 |
| 全部 lib 单元测试 | `node --import tsx --test src/lib/*.test.ts` | `VERIFIED / PASS`，71/71，14 个测试文件 |
| TypeScript 类型检查 | `npm run lint` | 退出码 0 |
| 差异格式检查 | `git diff --check` | 退出码 0 |

Collector 集成测试使用系统临时目录和合成占位内容，实际断言敏感目录全部进入 `skipped`，`files` 仅含 `.env.example` 与 `src/allowed.ts`。测试执行结束后在 `finally` 中清理临时目录。

本轮没有重新执行 `npm run build`；不把此前报告中的构建结果冒充为本轮独立验证。

## 三、发现的 Watcher 集成边界（STATIC_CODE_REVIEWED / INFERRED）

源码自动上传功能分支：

- 分支：`feat/jt-source-auto-sync-2026-12-06`
- HEAD：`987609a8ab228d4efb803014e7504ec0132d6aa7`
- `server/sourceAutoSync.ts` Blob：`dea8452fefe7d2c3cef6106c9924153d3d169574`
- `server/sourceAutoSync.test.ts` Blob：`d09fa9c9b9d2a36e9c5d8daab19e8110a272ae34`

静态复审发现：

- `isEligibleSourceWatchPath()` 当前对 `normalized.split('/')` 的**每一段**调用 `isExcludedSourceDir()`，包含最后一段文件名。
- R2 新规则使 `isExcludedSourceDir('.env.example')` 返回 `true`，因为它属于 `.env.*`。
- 但 Collector 的分类器明确允许根目录精确文件 `.env.example`。
- Watcher 的 `onSourceEvent()` 只有在 `isEligibleSourceWatchPath(relativePath)` 返回 true 时才调度同步。因此，R2 共享过滤器合入功能分支后，根目录 `.env.example` 文件事件会被 Watcher 过滤；只修改该模板文件时，自动同步可能不会触发。

这是由已读取的两个分支代码组合得出的静态集成结论，不是实际 Watcher 运行测试结果。现有 `server/sourceAutoSync.test.ts` 尚未覆盖根目录 `.env.example` 这一正向用例。

### 后续最小修复建议（PROPOSED）

在后续源码自动上传功能分支更新至包含 R2 修复的版本后：

1. `isEligibleSourceWatchPath()` 仅对 `segments.slice(0, -1)` 的父目录段应用 `isExcludedSourceDir()`。
2. 最后一段文件名交由 `classifyWorkspaceRelativePath()` 判断，让根目录 `.env.example` 继续允许，同时由分类器拒绝最终文件名为真实环境文件或凭据文件的路径。
3. 为 Watcher 增加正反向测试：根目录 `.env.example` 允许；`.env/secret.ts`、`.env.local/credentials.md`、`.ENV/API_KEY.ts`、`secrets/token.ts` 等拒绝；正常 `README.md`、`src/App.tsx`、`public/assets/logo.png` 继续允许。
4. 实际运行 Watcher 单测及功能分支完整回归，再讨论合并/部署。

## 四、独立结论与安全边界

- F01-G 的 R2 共享目录规则、路径分类器和真实 Collector 临时目录集成测试：`VERIFIED / PASS`。
- R2 当前授权范围仅修改两个文件，代码 Commit 的文件清单与授权一致。
- Watcher 的敏感目录调用链已静态审查；实际 Watcher 单测仍为 `UNVERIFIED / DEFERRED`。
- 根目录 `.env.example` 的 Watcher 事件误拦截属于后续功能分支必须修复的集成问题。
- R2 尚未合并 main；源码自动上传功能分支尚未更新到 F01-G 修复后的共享过滤器。
- 未部署、未重启应用、未开启源码自动上传或档案自动同步。
- 未读取真实凭据、生产数据库、`data/store.json` 或真实嘉宾资料；未调用真实上传接口。

## 五、下一步

1. 将本复审结论作为 F01-G 当前阶段记录；R2 维持独立分支，不擅自合并。
2. 由用户决定是否授权将已通过 R2 复审的共享过滤器修复合并到 main。
3. 获得授权并更新源码自动上传功能分支后，先修复 `.env.example` Watcher 事件判断，再执行 Watcher 实际测试。
4. 在上述步骤完成前，保持生产源码自动上传和档案自动同步关闭。
