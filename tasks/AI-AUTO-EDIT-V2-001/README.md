# AI自动剪辑项目｜Task 导航

- **Task ID：** AI-AUTO-EDIT-V2-001（PROVISIONAL；沿用既有编号，待用户确认）
- **ChatGPT Project：** AI自动剪辑项目
- **任务名称：** AI自动剪辑专业 Skill 与真实商业影片实战验证
- **归档仓库：** yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（PUBLIC；仅登记与非敏感交接，不存原始媒体）
- **本地工作区：** 用户授权 Mac 上的 AI自动剪辑项目工作区；具体绝对路径留在本地，不在公共 Task Hub 扩散
- **唯一主线：** 建设自主导演型 AI 剪辑 Skill，使具备可用工具的 Agent 能从商业目标、素材和制作要求出发，自主完成导演判断、剪辑、后期、质量检查、定向修复及完整交付；GPT 是可选的系统顾问/疑难支持/独立审片，不是每条视频的强制前置环节。

## 当前状态（2026-12-09）

**用户已确认转向“自主导演型 AI 剪辑系统”：不再要求每条视频必须先经 GPT 形成导演任务包；导演思维内置 Skill，由具备工具能力的 Agent 自主完成端到端制作。2026-12-08 主 Skill 与口播模块升级至 V1.0；2026-12-09 三处文档修正经 ChatGPT 本机回读及 SHA-256 核验，均 VERIFIED。2026-12-09 Antigravity 报告称 Codex CLI v0.167.0 在一次自然语言只读会话中自动加载主 Skill、口播 Skill 和相关 References，并调用 ChatCut 两个只读接口；原始日志尚未由 ChatGPT 独立读取，故记为 OBSERVED_ONCE / SOURCE_REPORTED。实际剪辑、工程往返、完整成片及长视频断点续做仍未验证。用户已明确排除 C0004：不得再对 C0004 重剪、返工、包装、升级或修改；既有 V5/V6/V7 和工程保持原样。下一项实战样本尚未选定。**

- 主 Skill 与口播专项 Skill 当前活动文件均为 V1.0；两份修改前归档已实际存在并回读。
- 2026-12-09 三处文档修正已由 ChatGPT 独立回读并核验 SHA-256：Reference 13 的 EDP 更新改为条件性要求；README 改为 Agent 无关调用、组件验证仅针对首次引入/升级，并纠正 templates 历史；Reference 03 删除无持久化证据支持的抖音安全区实机声明。详见最新 Note。
- Mac 本机 Codex CLI `0.167.0` 与 `codex exec --help` 已验证可用。Antigravity 随后报告一次自然语言只读会话成功读取主 Skill、口播 Skill、Reference 13/02/12，并调用 ChatCut `list_projects`、`get_active_project`；单次运行记为 OBSERVED_ONCE / SOURCE_REPORTED。ChatGPT 尝试读取原始日志时被 Remote 路径白名单阻止，尚未独立回读日志。报告给出的 token usage 为 44,702，统计口径未核验。
- 本轮 Codex 没有目标素材或活动工程，明确未转录、未编辑时间线、未保存工程、未渲染导出、未播放听审。ChatCut 实际剪辑、工程往返、完整成片及长视频断点续做仍为 UNVERIFIED。
- C0004 V5 MP4 已存在并通过此前记录的 ffprobe、完整解码和 EBU R128 检查；用户已明确禁止后续再剪辑或修改 C0004。
- Antigravity 报告称 ChatCut 独立工程已保存、重开并回读；本聊天未能直接读取 ChatCut 私有工程包，故该项保留 SOURCE_REPORTED。
- C0004 历史审查中记录的公式事实用语及 BGM/SFX 授权问题不再列入当前执行计划；仅保留为历史记录，除非用户未来明确重新授权。

## 最新记录

- 最新经济商业口播补充拉片与模板批次审查：`notes/2026-12-09-economic-commercial-reference-deep-review-and-template-batch.md`
- 最新剪辑 Skill / Reference 独立审查：`notes/2026-12-09-latest-skill-reference-update-review.md`
- 最新决策：C0004 从后续剪辑实战验证中排除：`notes/2026-12-09-c0004-excluded-from-future-editing-tests.md`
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

1. 保留本轮新增五套商业模板及此前已有四套，不重做已完成内容；当前新增帧分析、音频听审、187切点统计和模板语法检查均为 Antigravity 报告，ChatGPT 尚未独立回读本地文件，按 SOURCE_REPORTED 处理。
2. 只读检查五套模板源码，建立“模板—视觉技法—参数—渲染能力—验证状态”映射；当前报告中五套模板只有 KPI 竖卡直接对应本轮新发现的五种核心技法，其余四种尚未显示有专用组件。
3. 如源码确认尚无实现，补四种最小组件：财富占比图、人物抠像/标签墙组合、六节点因果闭环、金融走势折线图+人物小窗。数据值必须外部参数化并由业务原始来源提供，不得复用参考片数字作为默认事实。
4. 同步核对前次遗留项：SOURCE_INDEX 的运行状态和日期、Reference 08 样片数量命名、ChatCut 技术映射证据等级、08/09 按需加载、旧 C0004 任务包 SUPERSEDED / DO NOT EXECUTE 标记。
5. 首次真实 ChatCut 渲染必须读取当前 Skill 和实时工具 Schema；语法检查不等于渲染兼容。记录输出帧、字体、透明边缘、时间线 Item 回读和参数变化。
6. 选择与 C0004 完全独立、授权明确的新实战样本；C0004 已排除，不得重新剪辑、返工、包装、升级或修改。
