# AI自动剪辑项目｜Task 导航

- **Task ID：** AI-AUTO-EDIT-V2-001（PROVISIONAL；沿用既有编号，待用户确认）
- **ChatGPT Project：** AI自动剪辑项目
- **任务名称：** AI自动剪辑专业 Skill 与真实商业影片实战验证
- **归档仓库：** yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（PUBLIC；仅登记与非敏感交接，不存原始媒体）
- **本地工作区：** 用户授权 Mac 上的 AI自动剪辑项目工作区；具体绝对路径留在本地，不在公共 Task Hub 扩散
- **唯一主线：** 建设自主导演型 AI 剪辑 Skill，使具备可用工具的 Agent 能从商业目标、素材和制作要求出发，自主完成导演判断、剪辑、后期、质量检查、定向修复及完整交付；GPT 是可选的系统顾问/疑难支持/独立审片，不是每条视频的强制前置环节。

## 当前状态（2026-12-09）

**用户已确认转向“自主导演型 AI 剪辑系统”：不再要求每条视频必须先经 GPT 形成导演任务包；导演思维内置 Skill，由具备工具能力的 Agent 自主完成端到端制作。2026-12-08 本地活动主 Skill 与口播模块已升级至 V1.0，并经 ChatGPT 独立回读；2026-12-09 再次回读确认 Reference 13、口播知识库 README、Reference 03 的三处文档问题仍未全部修复。Codex CLI Runtime 自动发现、ChatCut 真实剪辑和长视频断点续做仍未验证。C0004 V5/V6/V7 为 Skill 升级前已存在的输出，不作为本轮 Skill 运行能力证据。**

- 主 Skill 与口播专项 Skill 当前活动文件均为 V1.0；两份修改前归档已实际存在并回读。
- 口播知识库 README 顶部版本标记为 V1.0，但仍残留 Codex 唯一调用方措辞、组件验证规则口径不清和错误的 templates 新增历史记录；V0.3.1 修改前归档已列出 templates/ 及四个模板文件。
- Reference 13 末尾仍无条件要求更新 EDP，与前文短任务不强制 EDP 的规则不一致。
- Reference 03 的抖音 iOS 截图示例没有找到可追溯截图文件路径、设备/客户端版本或核验记录；具体比例及已实机核验措辞暂属 UNVERIFIED。
- 2026-12-09 本机回读确认以上三处问题仍未全部修复；详见最新 Note。
- C0004 V5 MP4 已存在并通过本轮 ffprobe、完整解码和 EBU R128 检查。
- Antigravity 报告称 ChatCut 独立工程已保存、重开并回读；本聊天未能直接读取 ChatCut 私有工程包，故该项保留 SOURCE_REPORTED。
- 公式包装存在一处事实用语需修正：“百万盈利公式”应改为“百万销售额/营收计算”；单价乘购买人数是销售额，不等于利润。

## 最新记录

- 最新本机复核：`notes/2026-12-09-local-recheck-of-three-document-fixes.md`
- 前次独立复核：`notes/2026-12-08-autonomous-director-skill-independent-review.md`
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
- 本地 Antigravity 任务单：`项目文档/Antigravity_自主导演型Skill升级任务单_20261208_V1.0.md`（76行，已写入并完整回读；Antigravity 已执行；ChatGPT 已独立回读活动文件并记录三处残余问题）。

## 下一步

1. 最小修复三处文档问题：Reference 13 的 EDP 条件、知识库 README 的 Agent 中立口径/组件验证规则/templates 历史、Reference 03 截图证据声明。
2. 修复后逐文件回读；没有截图证据时撤回未经证实的具体比例与实机核验措辞。
3. 在 Codex CLI Runtime 中用自然语言执行一次只读自动发现/路由测试，记录实际加载证据；配置存在不能替代运行验证。
4. Runtime 通过后，再用真实任务验证 ChatCut 编辑、工程保存重开、长视频分块恢复与完整交付。
5. C0004 V5 的公式事实用语与 BGM/SFX 授权仍按既有记录单独处理，不与 Skill Runtime 验证混为一项。
