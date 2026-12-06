# JT-OS-APP-001｜R2 合并前独立安全复审：敏感目录路径绕过

- 日期：2026-12-06
- Task ID：`JT-OS-APP-001`
- 所属 ChatGPT Project：全领域专家
- 复审范围：GitHub main/R2/源码自动上传分支、Mac 本地工作区、源码过滤器、自动上传 watcher、当前应用只读状态
- 最终状态：`R2_PREMERGE_REVIEW_CONDITIONAL_FAIL / DO_NOT_MERGE`
- 证据状态：本轮直接读取/执行的内容标记 `VERIFIED`；历史 E2E 与构建结果保留为 `SOURCE_REPORTED`，除非本轮重新执行

## 一、动态接管与当前版本（VERIFIED）

软件仓库：`yixiaotian-123/jiangxintalk-os-app`（PRIVATE）

- GitHub `main` HEAD：`b6d1da64325d524b933b464529fd6d7c393abc23`
- R2 分支 `fix/jt-os-source-sync-filter-r2-2026-12-06` HEAD：`52cf2509601555078179c8398c29138767f9f0e8`
- 源码自动上传分支 `feat/jt-source-auto-sync-2026-12-06` HEAD：`987609a8ab228d4efb803014e7504ec0132d6aa7`
- 两个开发分支相对当前 main 均为共同基线 `f60534c451d1e6ec73ca67ffb5a7932a45a8a665` 的后代；GitHub Compare：R2 ahead 6 / behind 4；自动上传 ahead 8 / behind 4。
- main 相对共同基线的4个提交仅修改 `coordination/PROJECT_STATUS.md`；R2分支修改源码过滤器、测试和报告；自动上传分支在R2代码基础上增加 watcher、配置、状态和UI。当前路径级比较未发现 main 与两个开发分支的同文件冲突。
- 自动上传分支最新报告提交为 `987609a8ab228d4efb803014e7504ec0132d6aa7`，其父提交为功能代码 Commit `7f6d81da2e8b7a12e5dd2b2ff82f5ee32d0c1b23`。
- Mac Remote `MacBook-Pro.local` 在线。本地工作区当前分支为 `feat/jt-source-auto-sync-2026-12-06`，HEAD `7f6d81da2e8b7a12e5dd2b2ff82f5ee32d0c1b23`，`git status --porcelain=v1` 为空；本地 auto 分支比 GitHub 最新分支少一个报告提交。本地 main 停留在 `f60534c451d1e6ec73ca67ffb5a7932a45a8a665`，本地 R2 为 `52cf2509601555078179c8398c29138767f9f0e8`。本轮未执行 fetch、切换分支或修改工作区。
- 本机应用首页只读请求返回 HTTP 200；`GET /api/github/status` 返回 `serverTokenConfigured=true`、档案自动同步关闭、源码目标为私有仓库 `main`。响应中 `sourceRepo.autoSyncEnabled` 字段未出现；代码/UI 对缺失值按 false 处理。未读取或输出任何凭据值。

## 二、敏感目录路径绕过（VERIFIED）

复审读取的代码：

- `src/lib/sourceSyncFilter.ts` Blob：`1ef7f28f500effa0fdcf571cdd49e0d0dbac03e5`
- `src/lib/sourceSyncFilter.test.ts` Blob：`9f7c25983adc0fbfeed64bb38422cc6d0159e182`
- `server/sourceAutoSync.ts` Blob：`dea8452fefe7d2c3cef6106c9924153d3d169574`
- `server/sourceAutoSync.test.ts` Blob：`d09fa9c9b9d2a36e9c5d8daab19e8110a272ae34`

### 2.1 路径分类器与 watcher 探针

在 Mac 本地直接调用当前分支实际 TypeScript 模块，结果如下：

| 合成路径 | `classifyWorkspaceRelativePath` | `isEligibleSourceWatchPath` |
|---|---|---|
| `.env/secret.ts` | allowed=true | true |
| `.env.local/credentials.md` | allowed=true | true |
| `.ENV/API_KEY.ts` | allowed=true | true |
| `secrets/token.ts` | allowed=true | true |
| `private/.env.production` | allowed=false | false |
| `data/store.json` | allowed=false | false |

### 2.2 真实 collector 临时目录复现

在系统临时目录创建只含合成文本 `SYNTHETIC_ONLY` 的 `.env/secret.ts` 和 `.env.local/credentials.md`，直接调用真实 `collectWorkspaceSourceFiles(tempRoot)`：

```text
files:
  .env.local/credentials.md
  .env/secret.ts

skipped: []
```

测试目录在执行结束后清理；没有在项目目录创建文件，没有调用 GitHub 上传接口，没有读取真实凭据或生产数据。

### 2.3 根因与影响

- `BLOCKED_SECRET_PATTERNS` 只检查最终文件名。
- `EXCLUDED_DIRS` / `isExcludedSourceDir()` 没有拒绝 `.env`、`.env.local`、`.ENV` 等敏感目录名。
- `collectWorkspaceSourceFiles()` 递归进入未被目录规则排除的敏感目录，随后把其内部的 `.ts`、`.md` 等文件交给分类器并放行。
- 自动上传 watcher 的 `isEligibleSourceWatchPath()` 使用同一分类器和目录规则，因此也会把这些路径判定为可触发上传。
- 影响范围包括现有手动源码上传及新源码自动上传；本轮只复现分类、watcher资格与本地扫描收集，没有向任何 GitHub 分支上传这些合成文件。

## 三、对既有验收状态的修正

此前 R2 的定向测试10/10、全项目69/69、lint/build/diff check及真实 GitHub 合成 E2E 记录仍保留；这些结果不因本次复审而被抹除。但本次发现证明安全测试覆盖不完整，因此不能继续将 R2 标记为可合并。

- R2：`CONDITIONAL_FAIL / DO_NOT_MERGE`，等待敏感目录规则修复与复测。
- 源码自动上传功能：其独立 E2E 和70/70测试记录保留；由于共用过滤器存在绕过，合并/部署应阻塞在R2修复之后。
- 当前没有合并 main、没有部署/重启应用、没有开启源码自动上传或档案自动同步。
- 没有修改软件源码、生产 `data/store.json`、真实嘉宾资料或知识原件。

## 四、建议的最小修复与验收（PROPOSED，未执行）

1. 在目录段层级增加大小写不敏感的敏感目录拒绝规则，至少覆盖 `.env` 与 `.env.*`；评估并明确覆盖 `secrets`、`.secrets`、`credentials`、`.credentials`、`.ssh` 等常见敏感目录。
2. 让同一目录规则同时约束 collector 递归与 watcher 事件资格判断，避免两套逻辑出现差异。
3. 为 `.env`、`.env.local`、大写变体及常见敏感目录新增分类器与 watcher 负向测试。
4. 新增真实临时目录 collector 集成测试，确认这些目录及其子文件全部进入 `skipped`，不进入 `files`。
5. 使用合成数据复测源码上传 E2E，确认 GitHub Commit 仅包含允许文件，敏感目录文件不在变更清单中。
6. 修复后重新运行定向测试、全项目测试、lint、build、diff check，并由 GPT 独立复审；然后再重新计算分支差异。

## 五、授权边界与下一步

- 本轮仅进行只读审查和临时目录测试，没有修改代码或 GitHub 分支。
- 用户此前没有授权合并 main；本轮也未取得敏感目录新增修复的单独执行授权。
- 下一步应先请用户确认是否授权在现有 R2 分支上增加这一最小安全修复及测试。获得授权后，再通过 GPT → Antigravity 工作单执行；R2通过复审后才讨论合并，源码自动上传分支随后更新到最新 main 并重新验证。
- 禁止 reset、clean、force push、删除分支、修改生产数据、上传真实嘉宾资料、开启任何生产自动同步或未经授权合并 main。
