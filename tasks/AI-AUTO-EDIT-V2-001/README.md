# AI自动剪辑项目｜Task 导航

- **Task ID：** AI-AUTO-EDIT-V2-001（PROVISIONAL；沿用既有编号，待用户确认）
- **ChatGPT Project：** AI自动剪辑项目
- **任务名称：** AI自动剪辑专业 Skill 与真实商业影片实战验证
- **归档仓库：** yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（PUBLIC；仅登记与非敏感交接，不存原始媒体）
- **本地工作区：** 用户授权 Mac 上的 AI自动剪辑项目工作区；具体绝对路径留在本地，不在公共 Task Hub 扩散
- **唯一主线：** 建设自主导演型 AI 剪辑 Skill，使具备可用工具的 Agent 能从商业目标、素材和制作要求出发，自主完成导演判断、剪辑、后期、质量检查、定向修复及完整交付；GPT 是可选的系统顾问/疑难支持/独立审片，不是每条视频的强制前置环节。

## 当前状态（2026-12-09）

**用户已确认转向“自主导演型 AI 剪辑系统”：不再要求每条视频必须先经 GPT 形成导演任务包；导演思维内置 Skill，由具备工具能力的 Agent 自主完成端到端制作。2026-12-08 主 Skill 与口播模块升级至 V1.0；2026-12-09 三处文档修正经 ChatGPT 本机回读及 SHA-256 核验，均 VERIFIED。2026-12-09 Antigravity 报告称 Codex CLI v0.167.0 已在一次自然语言只读会话中自动加载主 Skill、口播 Skill 和相关 References，并调用 ChatCut 两个只读接口；由于原始日志位于 Remote 访问白名单之外，当前记为 OBSERVED_ONCE / SOURCE_REPORTED，而非独立日志 VERIFIED。实际剪辑、工程往返、完整成片及长视频断点续做仍未验证。C0004 V5/V6/V7 为此前已存在的输出，不作为本轮 Skill 运行能力证据。**

- 主 Skill 与口播专项 Skill 当前活动文件均为 V1.0；两份修改前归档已实际存在并回读。
- 2026-12-09 三处文档修正已由 ChatGPT 独立回读并核验 SHA-256：Reference 13 的 EDP 更新改为条件性要求；README 改为 Agent 无关调用、组件验证仅针对首次引入/升级，并纠正 templates 历史；Reference 03 删除无持久化证据支持的抖音安全区实机声明。详见最新 Note。
- Mac 本机 Codex CLI `0.167.0` 与 `codex exec --help` 已验证可用。Antigravity 随后报告一次自然语言只读会话成功读取主 Skill、口播 Skill、Reference 13/02/12，并调用 ChatCut `list_projects`、`get_active_project`；单次运行记为 OBSERVED_ONCE / SOURCE_REPORTED。ChatGPT 尝试读取原始日志时被 Remote 路径白名单阻止，尚未独立回读日志。报告给出的 token usage 为 44,702，统计口径未核验。
- 本轮 Codex 没有目标素材或活动工程，明确未转录、未编辑时间线、未保存工程、未渲染导出、未播放听审。ChatCut 实际剪辑、工程往返、完整成片及长视频断点续做仍为 UNVERIFIED。
- C0004 V5 MP4 已存在并通过本轮 ffprobe、完整解码和 EBU R128 检查。
- Antigravity 报告称 ChatCut 独立工程已保存、重开并回读；本聊天未能直接读取 ChatCut 私有工程包，故该项保留 SOURCE_REPORTED。
- 公式包装存在一处事实用语需修正：“百万盈利公式”应改为“百万销售额/营收计算”；单价乘购买人数是销售额，不等于利润。

## 最新记录

- 最新 Codex Skill 自动发现测试报告：`notes/2026-12-09-codex-skill-discovery-success-reported.md`
- 前次 Codex Runtime 前置检查：`notes/2026-12-09-codex-cli-runtime-preflight.md`
- 最新文档修正验收：`notes/2026-12-09-three-document-fixes-verified.md`
- 前次本机复核：`notes/2026-12-09-local-recheck-of-three-document-fixes.md`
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

1. 不重复自然语言 Skill 自动发现测试；保留本次单次正向结果，并在原始日志可读前维持 OBSERVED_ONCE / SOURCE_REPORTED。
2. 以 C0004 现有口播素材为下一项真实执行候选。先由 Codex 在只读状态下识别准确的原始媒体、对应 ChatCut 工程及版本关系；不得把 V5/V6/V7 输出误认为原始素材。
3. 目标素材与工程唯一匹配后，再启动一个另存新版本的真实剪辑任务；原始素材、历史工程和旧输出保持只读保护。
4. 实际剪辑任务验收包括时间线修改、保存、关闭重开、导出及实际播放/听审。长视频章节分块、断点恢复另行验证。
5. 先确认本次报告所称 44,702 token 的统计口径和主要消耗，再决定是否需要优化 Skill/Reference 加载量；不要为节省 token 而牺牲剪辑质量。
6. C0004 V5 的公式事实用语与 BGM/SFX 授权仍按既有记录单独处理，不与 Skill Runtime 自动发现验证混为一项。
