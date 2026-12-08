# JT-OS-APP-001｜Product C R6 PR预审独立复核与P1阻断

- Task ID：`JT-OS-APP-001`
- 所属 ChatGPT Project（Task Hub权威登记）：`全领域专家`
- 当前对话Project上下文：`匠心Talk｜Grok Bot团队建设与能力升级`（与任务登记归属不一致；本轮未迁移Task、未修改Project Instructions/Sources）
- 日期：2026-12-08
- 复核状态：`PR_REVIEW_P1_BLOCKER / NOT_READY_FOR_PR / NOT_MERGED / NOT_DEPLOYED`
- 复核性质：只读独立代码审查、分支/工作区核验和回归验证；未修改软件源码、Store、Main或远端功能分支。

## 一、接管依据与资料

本轮已读取并交叉核对：
1. Task Hub `AGENTS.md`、`CHATGPT_HANDOFF_POLICY.md`、`PROJECTS.md`、`PROJECT_REGISTRY.md`、`registry.json`。
2. `tasks/JT-OS-APP-001/README.md`、R6系统规则纠偏记录、首轮独立审查阻断记录、二轮复审通过记录、用户授权提交推送记录。
3. 软件仓库 `coordination/README.md`、R6实施任务单、R6 GPT独立审查修正要求、Antigravity执行报告。
4. Library原始需求《个人高端名片片通用创作需求_V0.2-R1_确认执行版.md》（USER_CONFIRMED / ACTIVE_BASELINE / NOT_FROZEN）。

旧聊天原始逐字记录未在本轮可访问资料中完整提供；本记录仅归档已读取的任务文件、历史上下文摘要、GitHub现场和Remote现场证据，不声称恢复了完整原生聊天全文。

## 二、当前Git现场（VERIFIED）

- 软件仓库：`yixiaotian-123/jiangxintalk-os-app`（PRIVATE）
- 功能分支：`feat/jt-product-c-r6-duration-alignment-2026-12-08`
- R6代码提交：`2abeb334822a800d64c90fbc647825189420f0be`
- 推送核验提交 / 分支HEAD：`4e633fe4712c6b0e4f9b5fa384476b327f1268ba`
- GitHub当前 `origin/main`：`91beee7d5e57e7fa6a240ca8b49c8675b887f61c`
- 分支相对当前 `origin/main`：ahead 2 / behind 0；分支以当前远端Main为祖先。
- 本地 `main`：`d392eed6d845f7819f3a456f84f4506fb6f11371`（未被本轮修改；本地main与当前origin/main不是同一HEAD，不能混写）。
- 本地功能分支HEAD与远端功能分支HEAD一致；工作区干净。
- GitHub PR搜索未找到该功能分支对应的PR；当前PR尚未创建。

## 三、重新执行验证（VERIFIED）

- `npx tsx --test server/*.test.ts src/lib/*.test.ts`：101/101通过，0失败。
- `npm run lint`：通过（`tsc --noEmit`）。
- `npm run build`：通过；保留既有Vite `__dirname` 提示和大于500kB chunk提示，均为非阻断warning。
- `git diff --check origin/main...HEAD`：通过。
- 功能分支工作区复核：干净。
- `data/store.json` SHA-256：`6bcc348463bd17b299885c51197c4d77d2db09ecc43a107b4dd148f542348fba`。
- `data/store.last-good.json` SHA-256：`48c54905307839d13b440cf12d56a3cfa47a5b615a2b1332059cecc45b33ec00`。
- 未调用Gemini；未部署；未重启服务；未创建PR；未合并Main。

## 四、独立审查发现

### P1｜Product C AV分镜丢失逐句采访文本来源追溯

**证据位置：**
- `server/geminiService.ts`：Stage 3C `alignedStoryboard` 使用 `resolveProductCStoryboardAudioMetadata`，将VO行的 `sourceSegmentId/sourceAssetId/inTc/outTc` 统一改为录音占位值，并将 `sourceVerbatimQuote` 置为`undefined`。
- `server/productCKnowledgeBase.ts`：`resolveProductCStoryboardAudioMetadata` 的VO返回值固定为 `VO_STUDIO / STUDIO_VO / 补录VO / 配实拍画面`，不接收或保留逐字稿来源引用。
- 旧版Stage 3C曾通过 `resolveTranscriptSegmentMatch(row.lineText, transcriptSegs)` 将旁白句与采访逐字稿片段、原话及时间码关联；本轮改动移除了该关联。
- `src/components/PostInterviewView.tsx` 仍显示“每一句成片旁白下方已自动锚定原始采访逐字稿的起止时间码与原话出处”，表格仍以“原始素材时间码 / 对应采访原话”展示。
- `src/lib/editorialQuality.ts` 的 `formatTrackBTimecodedScript` 仍尝试输出 `sourceVerbatimQuote`，但新生成VO行已无法提供该字段。

**影响：**
R6正确地阻止了前期采访音频资产和音频时间码被误当成成片VO，但同时丢失了旁白句对应的逐字稿文本来源、原话和源时间码。音轨隔离本身正确；文本事实溯源/剪辑素材定位能力却没有被独立保留，导致UI承诺与实际输出不一致。现有101项测试没有覆盖这一回归。

**建议修复：**
1. 将“成片音轨元数据”和“采访文本来源追溯”分成两组字段，不能继续共用 `sourceSegmentId/sourceAssetId/inTc/outTc`。
2. VO音轨字段继续严格使用 `VO_STUDIO / STUDIO_VO / 补录VO / 配实拍画面`，不得把前期采访音频资产或时间码写入成片音轨字段。
3. 另设可选文本来源字段，例如 `sourceTranscriptSegmentId`、`sourceTranscriptInTc`、`sourceTranscriptOutTc`、`sourceVerbatimQuote`；仅用于事实核验、文案溯源和剪辑定位，不作为音频来源。
4. 通过现有逐字稿匹配机制为可匹配的旁白句填入来源；匹配不到时明确标记未匹配，不得编造时间码。
5. 更新UI和剪辑交接文本，分别显示“成片VO录制状态”和“采访文本来源参考”。
6. 增加测试：VO音轨字段不得残留采访音频资产/时间码，同时已匹配的采访文本来源、原话和源时间码必须保留。

### P2｜旧规则清理正则存在过宽数字子串匹配

`src/defaults/studioSeed.ts` 的 `LEGACY_PRODUCT_C_RULE_PATTERN` 使用未加边界的 `520|740|760|440|460|920`，以及较宽泛的 `现场原声|沿用.*同期声`。这可能在旧R5历史规则中误删包含`1920`、`1440`等数字的非冲突技术规则，或误删语义上禁止沿用同期声的规则。

当前只是运行时展示/导出过滤，原Store未被修改；属于可逆的显示/导出风险。建议改为边界明确、针对已知过期条款的精确规则，并增加保留非冲突数字/否定句的测试。

## 五、审查结论与权限边界

- R6原实现与提交推送状态仍然有效；本轮没有发现Store/Main/工作区被改动。
- 101/101、lint、build、diff-check通过，证明当前测试与构建门禁通过；不覆盖上述未被测试捕获的来源追溯问题。
- **当前结论：`NOT_READY_FOR_PR`。P1来源追溯问题修复并复审通过前，不建议创建PR或合并Main。**
- 此前用户明确授权的是当前功能分支Git Commit + Push；未授权PR创建、合并Main、部署、服务重启或真实Gemini调用。本轮没有执行这些动作。
- 本轮未修改软件源码或远端功能分支。Task Hub本记录仅归档独立审查结果。

## 六、下一步优先级

1. 取得用户对新增Antigravity修正任务单及后续功能分支提交/推送的明确授权。
2. 在原功能分支最小修复P1：分离音轨元数据与采访文本来源追溯；同时修正P2正则并补测试。
3. 重新执行定向测试、全量测试、lint、build、diff-check；核验Store/last-good/Main未变。
4. GPT独立复审通过后，再另行请求PR创建授权；PR创建后重新核对mergeability、CI和最新diff。
5. 合并Main、部署、重启服务、Gemini真实调用均须分别获得授权，不由此前Commit/Push授权自动延伸。
