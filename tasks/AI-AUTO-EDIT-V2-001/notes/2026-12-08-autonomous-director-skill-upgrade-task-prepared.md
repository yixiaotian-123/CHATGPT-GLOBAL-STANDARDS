# AI-AUTO-EDIT-V2-001｜自主导演型 Skill 升级任务准备

- 日期：2026-12-08
- Task ID：AI-AUTO-EDIT-V2-001（PROVISIONAL）
- 所属 Project：AI自动剪辑项目
- 当前阶段：为 Antigravity 准备一次有限范围的主 Skill/口播 Skill 升级任务；尚未执行 Skill 修改。

## 本轮现场复核（VERIFIED）

Mac Remote 只读读取了：
- `.agents/skills/ai-video-editor/SKILL.md`、README、主 Skill 参考指南与全片验收标准；
- `.agents/skills/ai-talking-head-editor/SKILL.md`、README、SOURCE_INDEX、Reference 01/03/08/13；
- 两个 `agents/openai.yaml`；
- 既有 Antigravity 执行任务单。

发现的直接问题：
1. 主 Skill 已包含自主剪辑与素材驱动叙事，但口播 Skill 强制每条任务建立完整 EDP + Beat/Reframe/Subtitle-MG/SFX 映射，增加了不必要的文档负担。
2. 主 Skill 的通用流程与口播专项有重复、过度规定和路由描述不一致。
3. Reference 01 仍写 GPT 必须提供导演任务包，Reference 13 又声明覆盖它；应统一为用户创作意图可选输入、无输入时 Skill 自主导演。
4. 口播 Skill 仍强制单机位二次构图、禁止零事件驱动 SFX，并强制应用特定样片风格。
5. 活动 Skill 与 Reference 03 的 9:16 字幕坐标互相冲突；Reference 03 把样片排版方法写成“反PPT铁律”。
6. Reference 08 标记 `VERIFIED_VISUAL_AUDIO`，但 SOURCE_INDEX 明确记录仅为抽样画面/结构观察，未完成逐帧完整镜头表和逐段人工听审。
7. 主 Skill README仍将系统描述为面向 Codex；核心专业能力应与特定 Agent 身份分开，平台发现配置作为适配层保留。

## 用户已确认的新方向

建设自主导演型 AI 剪辑系统：
- Skill 内置导演思维；用户给了明确意图就遵循，没有则自主决策。
- GPT 不再是每条视频制作的必经环节；可选承担系统审计、疑难支持或独立审片。
- 不按 GPT/Codex/Antigravity 身份固定分配导演/执行角色，由实际具备所需工具和权限的 Agent 完成。
- 口播 Skill 是首个片型专业模块；主 Skill 是自主导演/剪辑总入口。
- 长视频采用章节/序列分层、持久化项目状态和检查点，不依赖聊天多轮接力。
- 追求最小必要流程，保留影响成片质量的事实核验、素材保护、工程回读、全片QC和交付。

## 已准备的 Antigravity 任务单（本地 VERIFIED）

文件：
`/Users/jitaji/Documents/ChatGPT/AI自动剪辑项目/项目文档/Antigravity_自主导演型Skill升级任务单_20261208_V1.0.md`

- 已通过 Mac Remote 写入 76 行。
- 已再次完整回读 76 行，确认正文与任务范围完整。
- 任务要求一轮短审查、一轮集中修改、最小验证；不重新研究五条样片、不扩建知识库、不新增 Skill/工具、不重剪 C0004 V5。
- 任务范围包括主 Skill 自主导演总入口、口播首个专业模块、必要冲突修复、长视频状态机制、自然语言路由只读测试和 C0004 非破坏性导演决策演练。
- 原始素材、V1–V5工程/输出、现有模板及未提交成果均要求保护。

## 状态

- 本地任务单：VERIFIED（写入并完整回读）。
- 本地活动 Skill：未修改。
- Antigravity 执行：NOT STARTED。
- Codex Runtime 自动路由：UNVERIFIED。
- ChatCut真实编辑链路：本轮未测试。
- 长视频自主导演与端到端执行：UNVERIFIED。
- GitHub同步：本Note写入后需回读确认。
