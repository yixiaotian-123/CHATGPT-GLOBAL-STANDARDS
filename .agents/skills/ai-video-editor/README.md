# AI Video Editor — Professional Edition 1.0

面向 Codex 的专业剪辑主 Skill。目标不是自动拼接，而是从素材理解、故事发现、镜头选择、节奏、音乐、声音设计、调色、包装到审片交付形成完整专业流程。

## Codex自动发现与调用
- 项目 Skill：.agents/skills/ai-video-editor/SKILL.md
- Codex项目级标准目录：.agents/skills/。
- 已配置allow_implicit_invocation=true；用户自然说“帮我剪辑视频/剪一条片子/做口播/宣传片”等，Codex根据Skill描述自动匹配，不要求用户输入$skill或说出Skill名称。
- 口播/访谈/播客任务自动读取 .agents/skills/ai-talking-head-editor/SKILL.md；调色任务自动读取ChatCut Pixel Processor及对应调色Reference。

## 文件
- `SKILL.md`：总控 Skill。
- `references/专业剪辑与叙事.md`：叙事、镜头语法、表演、节奏和大师理论。
- `references/音乐声音后期.md`：音乐编辑、声音设计、拟音、对白和混音。
- `references/素材管理调色与交付.md`：助理剪辑、素材管理、色彩和技术交付。
- `references/成熟Skill与工具来源.md`：外部成熟 Skill、开源工具、许可证和复用边界。
- `references/全片验收标准.md`：整片创作与技术验收。
- `references/研究来源与采用记录_2026-11-24.md`：来源及采用记录。
- `SKILL_v0.1_ARCHIVE.md`：原正式版归档，不参与默认调用。
- `SKILL_v0.2_DRAFT.md`：此前草案保留，不参与默认调用。

## 证据与边界
本版本已完成文档整合；不代表列出的第三方工具均已安装或本机实测。完整项目能力仍需使用真实业务素材、真实 NLE 时间线和完整成片验收。不得以两三个片段拼接测试代替全项目验证。


口播专项调色规范：.agents/skills/ai-talking-head-editor/references/12_口播调色与镜头匹配.md
