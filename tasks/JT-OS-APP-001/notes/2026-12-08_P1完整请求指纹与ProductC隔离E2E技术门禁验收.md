# JT-OS-APP-001｜P1 完整请求指纹与 Product C 隔离 E2E 技术门禁验收

- Task ID：`JT-OS-APP-001`
- 所属 ChatGPT Project：全领域专家
- 日期：2026-12-08
- 最后现场核验：2026-12-08 09:35–10:08 +08:00
- 状态：`P1_TECHNICAL_GATES_PASS / SDK_REQUEST_SHA256_VERIFIED / ISOLATED_API_E2E_PASS / BROWSER_PRODUCT_C_E2E_PASS / 91_OF_91 / PR_OPEN / NOT_MERGED / NOT_DEPLOYED`
- 软件仓库：`yixiaotian-123/jiangxintalk-os-app`（PRIVATE）
- Task Hub：`yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`（PUBLIC；仅记录非敏感工程状态）

## 一、本轮目标与最终结论

用户要求压缩对话并一次性完成当前 P1 剩余工作。本轮延续原 Task ID，不新建任务，不将本任务与 `JT-SYSTEM-CHALLENGER-001` 合并。

**结论：P1 软件技术门禁中此前阻断的完整 Gemini SDK 请求指纹、当前发布分支隔离 API E2E 和 Product C 浏览器回填 E2E 均已完成并通过；代码已提交、推送并创建 PR #2。PR 尚未合并，软件尚未部署。真实 Gemini 生成与真实嘉宾成片质量仍未验证，因此不把“技术门禁通过”扩大为“真实业务验收完成”。**

## 二、现场 Git 与分支核验（VERIFIED）

软件工作目录：

`/Users/jitaji/antigravity/匠心Talk｜栏目制片操作系统`

- 当前分支：`feat/product-c-master-kb-upgrade`
- 本轮开始 HEAD：`fd2bf3f689239f17d09f676b57d46d550c454f19`
- 本轮完成提交：`773319c39225515aea9e00b3449bdfab9cb08cd8`
- 提交信息：`fix(product-c): fingerprint final Gemini SDK requests`
- 本轮提交：6 个文件，262 insertions / 12 deletions。
- 提交后本地工作区：clean；本地分支与 `origin/feat/product-c-master-kb-upgrade` 一致。
- GitHub compare：`main...feat/product-c-master-kb-upgrade` 为 ahead 3 / behind 0；base main 为 `c26628649778e921c533b2986bbac85800a57306)。
- 第二个 P1 发布 worktree `/Users/jitaji/antigravity/JT-OS-APP-001-P1-Release-2026-12-07` 本轮只读观察仍停留在 main 基线 `c266286`，未修改。
- PR #2：`https://github.com/yixiaotian-123/jiangxintalk-os-app/pull/2`，状态 OPEN、非 Draft、未合并；GitHub 返回 `mergeable=true`。本轮没有合并或部署。

## 三、完整 Gemini SDK 请求指纹修复（VERIFIED）

### 原问题

此前 `requestSystemInstructionSha256` 只覆盖最终请求中的 `systemInstruction`。Product C R5 主控知识正文位于 Gemini 请求 `contents`，因此 systemInstruction 哈希不能证明完整 Product C 请求内容。

### 本轮实现

新增：

- `server/geminiRequestFingerprint.ts`
- `server/geminiRequestFingerprint.test.ts`

核心实现：

1. `buildGeminiRequestForAttempt()` 在模型回退和 effective config 调整完成后，构造最终 SDK 请求对象。
2. `canonicalizeGeminiRequest()` 对完整 SDK 请求对象进行确定性规范化：对象键排序、遵循 JSON 对 undefined 的省略/数组 null 规则、处理数组/Date/ArrayBuffer/TypedArray，并拒绝循环对象与不支持的非 JSON 对象。
3. `computeGeminiRequestSha256()` 对规范化后的完整请求对象计算 SHA-256。
4. `callGeminiWithRetry()` 对同一个 `finalRequest` 先计算指纹，再将同一个对象传给 `ai.models.generateContent(finalRequest)`。哈希覆盖最终 model（包括 fallback 后模型）、完整 contents、最终 config 及其他请求字段。
5. 成功响应后通过既有 usage callback 记录 `requestSha256`，并继续单独记录 `requestSystemInstructionSha256`。
6. `GenerationStageUsage`、`ComputeUsageAccumulator` 和回执文案增加完整 SDK 请求指纹；旧 systemInstruction 指纹仍单独显示，避免概念混淆。

### 能力边界

- `requestSha256` 证明应用计算哈希时传给 GoogleGenAI SDK 的最终参数对象；不等于抓取 HTTP 线上字节，也不证明 Google 内部实际如何消费或遵循提示词。
- Product C 知识源文件 SHA-1 仍用于记录运行时 TypeScript provider 文件版本；完整请求 SHA-256 额外覆盖本次实际提交的 contents/config。
- 未对未启用 usage receipt 的调用新增持久化回执；Product C 3A/3B/3C 已有 usage callback，因而这些阶段可记录完整请求哈希。
- 不将 `PROPOSED` 的方法文件提升为冻结规范；本轮只补软件请求追踪，不改变专业方法治理状态。

## 四、测试与构建（本轮直接执行，VERIFIED）

在提交前、当前发布分支工作区执行：

- `npx tsx --test server/*.test.ts src/lib/*.test.ts`：**91/91 PASS**。
- `npm run lint`（`tsc --noEmit`）：PASS。
- `npm run build`（Vite production build）：PASS。
- `git diff --check`：PASS。

Build 仍有既存非阻断提示：
- Vite native config loader 对 `__dirname` 的兼容提示。
- 主 JS bundle 超过 500 kB 的体积提示。

新增 4 项 request fingerprint 测试覆盖：
- 模型 fallback + effective config 后构建最终 SDK 请求；
- 对象键插入顺序变化不改变指纹；
- model、contents 或 config 变化会改变指纹；
- JSON undefined/null 规则及循环 payload 拒绝。

## 五、隔离 API E2E（本轮直接执行，VERIFIED）

测试使用 Mac Remote 上的临时目录、合成 Store、合成嘉宾与独立服务端口 `127.0.0.1:4317)。

安全隔离：
- 使用 `env -i` 启动，仅保留 PATH/HOME/TMPDIR；在 Node 进程中设置 production、临时 PORT 和空 dotenv 文件。
- 未传入 `GEMINI_API_KEY`、`GITHUB_TOKEN`、`STUDIO_ACCESS_TOKEN` 或代理凭据。
- 合成 Store 中 `githubConfig.autoSyncEnabled=false)。
- 复制 7 个已登记知识源所需的公开资产及 TypeScript provider 到临时运行目录。
- 没有读取真实 `.env`、真实 Store 或任何 Token/API Key 值。

验证结果：
- 隔离生产模式服务启动：PASS。
- `GET /api/store`：返回合成嘉宾档案，PASS。
- 已完成任务按 taskId 从权威合成 Store 恢复 GuestArchive 与 Product C 脚本标记：PASS。
- RUNNING 任务重启后安全转为 FAILED，保留 42% 进度并说明服务重启：PASS。
- 已完成任务对应嘉宾缺失：HTTP 409，PASS。
- 未知 jobId：HTTP 404，PASS。
- 新建合成嘉宾：HTTP 201，后续 GET Store 确认持久化，PASS。
- 无逐字稿的真实生成路由负向请求：HTTP 400，正确拒绝；未调用模型。
- 7/7 登记知识源在隔离目录可解析：PASS。
- jobs cache 仅保存 metadata，不含 result/partialData 或脚本标记：PASS。
- `/api/github/status` 确认 serverTokenConfigured=false：PASS。
- 档案自动同步始终 false：PASS。

## 六、浏览器 Product C 回填 E2E（本轮直接执行，VERIFIED）

- 使用本机 Google Chrome 158 Headless + Chrome DevTools Protocol；没有新增项目依赖。
- 实际加载 production `dist/`，页面标题《匠心Talk｜栏目制片操作系统》。
- 浏览器真实导航：`嘉宾制片台 → 合成E2E嘉宾 → ② 07–08 拍后短视频与名片片 → ③ Product C｜个人高端名片片`。
- Product C 旁白编辑框实际显示从合成 Store 读取的 `E2E_RESTORED_SCRIPT_MARKER_20261208`。
- 浏览器断言：嘉宾选中、Product C Tab 可见、旁白 textarea 存在、恢复标记可见。
- Browser Console Error / Runtime exception：0。
- 浏览器没有发出 Gemini 网络请求。

## 七、数据与服务保护

- 隔离 API E2E 与浏览器 E2E 的临时目录均在进程退出时清理。
- 隔离端口 `4317` 测试结束后未观察到监听进程。
- 本轮未启动或重启生产服务；现场 `lsof` 未观察到 `127.0.0.1:3000) 监听（`OBSERVED_ONCE`，不据此推断此前历史进程状态）。
- 未读取或修改真实 `data/store.json`、真实嘉宾档案、`.env`、API Key、GitHub Token 值。
- 未发送真实 Gemini 请求，不产生模型调用费用。
- 未启用 `STUDIO_ACCESS_TOKEN`；浏览器会话认证未实现，应用仍按本地-only 边界处理。
- 未启用业务档案自动同步或源码自动上传 watcher。
- 未修改第二个 P1 worktree、其他 Task、原始知识文件或 Project Sources。

## 八、PR 与当前状态

- 软件分支：`feat/product-c-master-kb-upgrade)
- HEAD：`773319c39225515aea9e00b3449bdfab9cb08cd8)
- PR #2：`https://github.com/yixiaotian-123/jiangxintalk-os-app/pull/2)
- PR 状态：OPEN / mergeable=true / 未合并 / 未部署。
- Task Hub 本轮记录：本文件；README 与 PROJECT_REGISTRY 的当前状态摘要同步更新。
- 本轮结论：`P1_TECHNICAL_GATES_PASS / PR_OPEN / REAL_GEMINI_AND_GUEST_QUALITY_PENDING / NOT_MERGED / NOT_DEPLOYED)。

## 九、仍未完成的业务验收与下一步

1. PR #2 需要代码审查；合并与部署不在本轮执行范围，需用户明确授权。
2. 真实 Gemini 生成与真实嘉宾 Product C 输出质量未验证；涉及模型计费和真实业务资料，须在明确指定嘉宾/数据范围及授权后另行进行。
3. `STUDIO_ACCESS_TOKEN` 浏览器认证仍未实现；当前保持本地-only，不要仅设置 API Bearer token 破坏浏览器请求。
4. Product C R5 及关联方法的 `PROPOSED` 治理状态不因软件接入而变化。
5. 源码自动上传 watcher 的 `.env.example` 文件事件边界仍是独立功能分支后续项，不属于本轮 P1 请求指纹修复。

## 十、新对话接管指令

继续 `JT-OS-APP-001` 时先读取本记录与 Task README，再读取 GitHub 软件仓库 PR #2 当前状态、分支 HEAD 与 Task Hub main。不要重复执行 91 项测试或已通过的隔离 E2E；不要把本轮合成 E2E描述成真实 Gemini 生成；不要合并 PR、部署、重启生产服务或开启自动同步，除非用户另行明确授权。真实嘉宾质量验收须另行确定数据范围与模型调用授权。
