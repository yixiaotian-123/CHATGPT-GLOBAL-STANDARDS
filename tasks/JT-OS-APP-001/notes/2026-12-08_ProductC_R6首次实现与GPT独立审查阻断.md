# JT-OS-APP-001｜Product C R6 首次实现与 GPT 独立审查阻断

- Task ID：`JT-OS-APP-001`
- 子任务：`FIX-PRODUCT-C-R6-DURATION-ALIGNMENT`
- 日期：2026-12-08
- 状态：`IMPLEMENTED_LOCAL / 99_OF_99_TESTS_PASS / GPT_REVIEW_FOUND_2_FIXES / UNCOMMITTED / NOT_PUSHED / NO_GEMINI_CALL`
- 软件仓库：`yixiaotian-123/jiangxintalk-os-app`（PRIVATE）
- 本地工作目录：`/Users/jitaji/antigravity/匠心Talk｜栏目制片操作系统`

## 一、任务目标

用户明确将主线从雷旭真实嘉宾内容生成切换为栏目制片系统能力完善。雷旭既有档案和成果保留，不重复生成；Product C 最新规则按用户确认的 V0.2-R1 执行：常规3–4分钟预估、无机械上下限、偏离在本期Brief说明理由、正式旁白由嘉宾本人后期重录。

## 二、Antigravity 实际实现（SOURCE_REPORTED + 本轮现场 OBSERVED）

Antigravity 已在功能分支执行第一轮实现：

- 分支：`feat/jt-product-c-r6-duration-alignment-2026-12-08`
- 基线/当前 HEAD：`91beee7d5e57e7fa6a240ca8b49c8675b887f61c`（仅新增任务单文档的 origin/main 基线）
- 分支跟踪 origin/main；未提交、未推送、未创建 PR。
- 21个源码/测试文件有本地修改，新增1份 Antigravity 报告。
- Product C 主控知识由 R5 对齐为 R6；新增动态时长规划，210秒作为新建默认参考；移除2–3分钟、520–740字、固定分镜数量等运行硬门槛；旁白统一为嘉宾本人后期重录 RECORD_VO；旧 Store 的历史规范通过只读 resolver 标为历史参考；原始V1.0文件保留。
- Track A规则按任务要求保持不变。
- Store/last-good 哈希由 Antigravity 报告前后相同；本轮未修改真实嘉宾档案、未调用Gemini、未重启本机生产模式服务。

## 三、本轮独立复验结果（VERIFIED）

GPT 在同一功能分支现场重新执行：

- Product C定向测试：38/38 PASS。
- 全项目测试：99/99 PASS。
- `npm run lint`（TypeScript）：PASS。
- `npm run build`：PASS。
- `git diff --check`：PASS。
- Track A定向测试在全量测试中通过。
- 当前功能分支本地工作区仍为未提交状态；main未修改。
- Store与last-good文件本轮未修改。
- Gemini调用次数：0。

## 四、GPT独立审查发现的两个必须修正项（VERIFIED）

### R6-REVIEW-01：旧存量时长被UI冒充为当前R6规划

本机真实 Store 中仍有旧嘉宾档案的 `trackB.targetDurationSec=150`。保留既有Store不批量迁移是正确的；但 `PostInterviewView.tsx` 两处直接显示该字段为“本期预计时长”，在没有R6 Brief/新稿时会显示2:30，误导用户继续以旧规则为准。

要求 Antigravity：
- 不改真实Store、不批量迁移。
- 无R6 Brief/新稿时显示“本期时长待R6 Brief规划（默认参考3:30）”。
- 历史稿件旧值应明确标注历史记录，不能冒充当前目标。
- 新建默认210秒应与本期Brief最终规划区分。
- 增加UI/纯函数回归测试覆盖旧150秒、R6 Brief 210秒及偏离时长。

### R6-REVIEW-02：AMBIENT / BLACK_SILENCE 元数据被错误赋值为棚录VO

`server/geminiService.ts` 中 alignedStoryboard 后处理对所有无 transcript segment 的行无条件回退到 `sourceSegmentId='VO_STUDIO'` 和 `sourceAssetId='STUDIO_VO'`。因此 AMBIENT 行可能仍保留 AMBIENT 类型，却被赋予棚录VO资产；BLACK_SILENCE 也可能关联STUDIO_VO，元数据自相矛盾。

要求 Antigravity：
- VO使用 `VO_STUDIO/STUDIO_VO/补录VO/配实拍画面`。
- AMBIENT保留真实环境声来源；缺失时用明确的环境声待补占位。
- BLACK_SILENCE使用无音轨/静默占位，不绑定STUDIO_VO。
- 分别增加VO、AMBIENT、BLACK_SILENCE测试；ON_CAMERA_SYNC必须被规范化为VO且不得保留采访原声资产/时间码。

## 五、修正任务已发布（本地工作区）

GPT新增任务文件：

`coordination/GPT_TO_ANTIGRAVITY/2026-12-08_JT-OS-APP-001_ProductC_R6_GPT独立审查修正要求.md`

该文件已通过Remote写入并回读核验。要求只在原功能分支修正，不触碰main、不提交/推送、不调用Gemini、不修改Store或重启服务；修正后重新执行定向/全量测试、lint、build、diff-check，并更新执行报告。

当前 Antigravity 原执行报告尚未更新；两个问题修复前不批准提交。

## 六、下一步

1. Antigravity按本地GPT修正任务完成两项最小修复。
2. GPT独立审查新diff与测试结果。
3. 两项问题关闭后，再考虑批准commit/push和创建PR；未获用户授权不得合并main或重启本地服务。
4. 不重新生成雷旭内容，不调用真实Gemini模型。

最终状态：`R6_IMPLEMENTATION_MOSTLY_PASS / REVIEW_FIXES_PENDING / NOT_COMMITTED / NOT_PUSHED / MAIN_UNCHANGED / STORE_UNCHANGED / NO_GEMINI_CALL`。
