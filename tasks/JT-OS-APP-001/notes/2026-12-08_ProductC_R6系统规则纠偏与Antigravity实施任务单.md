# JT-OS-APP-001｜Product C R6 系统规则纠偏与实施任务单发布记录

- Task ID：`JT-OS-APP-001`
- 所属 ChatGPT Project：全领域专家
- 日期：2026-12-08
- 状态：`USER_DECISION_RECORDED / SOURCE_BASELINE_VERIFIED / WORK_ORDER_PUBLISHED / WAITING_ANTIGRAVITY_EXECUTION`
- 软件仓库：`yixiaotian-123/jiangxintalk-os-app`（PRIVATE）
- 当前main基线：`d392eed6d845f7819f3a456f84f4506fb6f11371`

## 1. 用户本轮明确决定

- 不再重复制作雷旭内容；雷旭既有成果和档案保留。
- 当前优先级改为完善栏目制片操作系统。
- 个人高端名片片时长采用最新要求。
- 已无作用的旧规则、提示词和文档文字可以清理，以免误导系统。

## 2. 最新产品要求来源核验

已实际读取用户Library文件：
`个人高端名片片通用创作需求_V0.2-R1_确认执行版.md`（2026-12-04，`USER_CONFIRMED / ACTIVE_BASELINE / NOT_FROZEN`）。

其时长条款明确：常规预估3–4分钟；不是固定下限或硬性上限；短于3分钟或长于4分钟只要有充分内容和叙事理由均可成立；偏离时在本期Brief说明理由，不设置机械时长审批门槛；不得注水或为压时长删减必要故事/价值证明/情绪回报。时长由人物故事、旁白节奏、视觉叙事与情绪完整度决定。

同一来源还明确：正式Product C叙述旁白必须由嘉宾本人后期录制；前期采访原始人声不直接作为成片旁白，也不默认作为成片声音素材；采访中的好句可以吸收进脚本，由嘉宾重新录制。

当前用户本轮直接要求将最新标准用于本栏目制片操作系统。该决定只更新本软件的活动运行规则，不自动修改或合并独立Task的原始知识文件。

## 3. 当前main中的冲突已核验

静态检查发现：
- `server/productCKnowledgeBase.ts`：R5仍写2–3分钟、520–760字。
- `server/geminiService.ts`：system prompt、Stage 3B、Stage 3C、Brief默认文案和最终输出仍硬编码2–3分钟、520–740字、02:05–02:55及120–185秒。
- `src/lib/editorialQuality.ts`：Product C仍按120–188秒和460字做时长通过判断。
- `src/lib/trackBDirector.ts`：仍按440/920字扣分，并在二次精修时应用旧字数底线。
- `src/components/PostInterviewView.tsx`、`GrowthHubView.tsx`、`App.tsx`：UI文案仍写2–3分钟。
- `server.ts`、`src/defaults/studioSeed.ts`：新建嘉宾默认150秒。
- `server/knowledgeBase.ts`、`src/defaults/studioSeed.ts`：V1.0原件仍被显示为当前2–3分钟时长依据。
- Stage 3C仍允许把前期采访原始人声直接列为KEEP_ORIGINAL_SYNC/ON_CAMERA_SYNC。

注意：Track A账号流量视频自身的时长规则不属于本次Product C修订范围，必须保留。

## 4. 专业处理决定

- Product C活动运行知识升级到R6，吸收V0.2-R1的3–4分钟弹性时长与嘉宾本人后期录制旁白要求。
- Stage 3A为每位嘉宾给出本期目标秒数与时长理由；210秒可作为默认预估中点，但不是硬性上下限。
- Stage 3B按本期Brief与实际故事生成正文，不再有固定字数要求。
- Stage 3C按最终脚本生成连续时间范围，不再套固定02:05–02:55。
- 时长估算保留为信息提示，不作为机械通过/失败门槛。
- 二次精修不再因旧字数底线拒绝有效改写；仍检查非空、核心事实、锚点与叙事完整性。
- 采访原话可以作为文案素材，但正式旁白由嘉宾本人后期重录；不直接使用前期采访原始人声。
- 新建嘉宾默认值改为210秒；已有嘉宾档案不批量迁移。
- 原V1.0文件仍有其他有用方法，保留原件；仅标记为历史方法参考，不让其旧时长条款参与当前生成决策。
- 不改真实Store、last-good、原始嘉宾资料；不调用Gemini；不启用任何同步。

## 5. 执行边界

软件仓库 `coordination/README.md` 规定：GPT新增任务单，Antigravity执行源码修改，GPT独立审查。故本轮未直接修改软件源码。

已发布独立实施任务单：
`coordination/GPT_TO_ANTIGRAVITY/2026-12-08_JT-OS-APP-001_ProductC_R6时长与旁白规范同步任务单.md`

要求Antigravity从main `d392eed6d845f7819f3a456f84f4506fb6f11371` 创建独立分支：
`feat/jt-product-c-r6-duration-alignment-2026-12-08`

待执行后验收：Product C定向测试、短于3分钟/3–4分钟/长于4分钟边界测试、Track A回归、lint、全量测试、build、diff-check、全局旧规则检索；Gemini调用必须为0；不合并、不部署、不重启当前服务。

## 6. 当前状态

`SOURCE_BASELINE_VERIFIED / WORK_ORDER_PUBLISHED / SOURCE_CODE_NOT_YET_MODIFIED / WAITING_ANTIGRAVITY_EXECUTION / NO_GEMINI_CALL / STORE_UNCHANGED`
