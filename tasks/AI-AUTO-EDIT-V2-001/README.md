# AI自动剪辑项目｜Task 导航

- **Task ID：** AI-AUTO-EDIT-V2-001（PROVISIONAL；沿用既有编号，待用户确认）
- **ChatGPT Project：** AI自动剪辑项目
- **任务名称：** AI自动剪辑专业 Skill 与真实商业影片实战验证
- **归档仓库：** yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（PUBLIC；仅登记与非敏感交接，不存原始媒体）
- **本地工作区：** 用户授权 Mac 上的 AI自动剪辑项目工作区；具体绝对路径留在本地，不在公共 Task Hub 扩散
- **唯一主线：** 复用成熟专业剪辑方法与现有工具，优化 Codex 可调用 Skill，以真实素材完成端到端剪辑，交付可编辑工程和成片，并经 GPT 实际审片。

## 当前状态（2026-12-08）

**当前 Skill V0.3.1 未验收，架构复核发现与 Project GPT/Codex 职责冲突及多项机械硬规则；待重构。C0004 V5 已导出，媒体技术检查通过，但公式文案需修正、艺术审片与音频授权待完成。**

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

## 下一步

1. 修正公式图形中“盈利”与“精准成交”等不严谨标签。
2. 用户/GPT完整观看 V5，形成带时间码的集中审片意见。
3. 如需公开发布，先核验或替换 BGM/SFX 授权。
4. 通过实际 Codex 自然语言任务验证 Skill 自动发现、ChatCut 编辑、工程重开与交付闭环。
