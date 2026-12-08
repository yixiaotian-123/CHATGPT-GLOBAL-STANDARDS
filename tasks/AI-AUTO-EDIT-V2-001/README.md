# AI自动剪辑项目｜Task 导航

- **Task ID：** AI-AUTO-EDIT-V2-001（PROVISIONAL；沿用既有编号，待用户确认）
- **ChatGPT Project：** AI自动剪辑项目
- **任务名称：** AI自动剪辑专业 Skill 与真实商业影片实战验证
- **归档仓库：** yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（PUBLIC；仅登记与非敏感交接，不存原始媒体）
- **本地工作区：** 用户授权 Mac 上的 AI自动剪辑项目工作区；具体绝对路径留在本地，不在公共 Task Hub 扩散
- **唯一主线：** 建设自主导演型 AI 剪辑 Skill，使具备可用工具的 Agent 能从商业目标、素材和制作要求出发，自主完成导演判断、剪辑、后期、质量检查、定向修复及完整交付；GPT 是可选的系统顾问/疑难支持/独立审片，不是每条视频的强制前置环节。

## 当前状态（2026-12-08）

**用户已确认转向“自主导演型 AI 剪辑系统”：不再要求每条视频必须先经 GPT 形成导演任务包；导演思维内置 Skill，由具备工具能力的 Agent 自主完成端到端制作。当前 Skill V0.3.1 未验收；C0004 V5 已导出，媒体技术检查通过，但公式文案需修正、艺术审片与音频授权待完成。**

- 主 Skill、口播专项 Skill、Reference 13 与知识库 README 已有本地更新。
- 口播专项知识库 README 当前标记 V0.3.1。
- 两个 Skill 的 `agents/openai.yaml` 均配置 `allow_implicit_invocation: true`；Codex 本轮实际自然语言自动选择/调用仍未独立测试。
- C0004 V5 MP4 已存在并通过本轮 ffprobe、完整解码和 EBU R128 检查。
- Antigravity 报告称 ChatCut 独立工程已保存、重开并回读；本聊天未能直接读取 ChatCut 私有工程包，故该项保留 SOURCE_REPORTED。
- 公式包装存在一处事实用语需修正：“百万盈利公式”应改为“百万销售额/营收计算”；单价乘购买人数是销售额，不等于利润。

## 最新记录

- 最新增量记录：`notes/2026-12-08-antigravity-skill-upgrade-review.md`
- 前一轮架构问题审查：`notes/2026-12-08-skill-architecture-critical-review-after-user-feedback.md`
- C0004 V5独立复核：`notes/2026-12-08-c0004-v5-antigravity-execution-and-independent-review.md`
- 前序导演方案：`notes/2026-12-08-c0004-wild-horse-first-video-director-package.md`
- 历史快照：R01（保留，不覆盖）；本 Task 尚未建立新的完整快照。

## 固定边界

- 原始素材、参考样片、V1–V4 工程和输出只读保护；新版本另存。
- 当前剪辑主路径为 ChatCut；不主动引入 DaVinci Resolve。
- 不上传原始媒体、联系表或敏感素材；不调用付费服务、不公开发布。
- 未经授权不执行 Git 初始化/提交/Remote 配置、清理、重置或删除。
- 不修改其他 Project/Task，尤其是独立的匠心Talk栏目制片操作系统。
- 任何能力和交付均区分 VERIFIED、SOURCE_REPORTED、OBSERVED_ONCE、UNVERIFIED、BLOCKED。

## 最新方向确认

- 用户已明确：GPT 不再是每条视频制作的必经导演节点；长视频不应依赖 GPT 多轮接力。
- Skill 应内置商业判断、创意、叙事、镜头语言、剪辑节奏、视觉包装、声音、后期和质量控制等导演能力。
- 谁能在实际工具环境中产出最佳成片，谁就负责自主执行；不按 GPT/Codex 身份强制划分导演/执行角色。
- GPT 可选承担系统审计、疑难支持和独立审片。
- 需要明确的是专业能力、工具权限、安全边界和验收标准，而不是僵化的模型接力职责。
- 最新方向记录：`notes/2026-12-08-autonomous-director-skill-direction-confirmed.md`。
- 最新执行准备：`notes/2026-12-08-autonomous-director-skill-upgrade-task-prepared.md`。
- 本地 Antigravity 任务单：`项目文档/Antigravity_自主导演型Skill升级任务单_20261208_V1.0.md`（76行，已写入并完整回读；尚未执行）。

## 下一步

1. 依据新方向重新审查现有 Skill/Reference/ChatCut能力，设计最小自主导演结构；保留有效内容，不先重建全库。
2. 修正 C0004 V5 公式图形的事实用语；艺术审片可由用户或 GPT 作为可选独立评估，不能成为系统每次制作的强制依赖。
3. 如需公开发布，先核验或替换 BGM/SFX 授权。
4. 用真实 Agent 任务验证自主导演、ChatCut编辑、工程重开、长视频分层执行与完整交付。
