# AI-AUTO-EDIT-V2-001｜剪辑 Skill 执行结构复盘

2026-12-07；Task ID PROVISIONAL。
用户询问自动剪辑 Skill 的内部构成。SOURCE_REPORTED：Agent Skills 标准包含 SKILL.md、可选 scripts/references/assets；ChatCut 官方 Codex talking-head-guide 提供 transcript 清理、语义剪辑、应用时间线及配套参考入口，create-motion-graphics 提供 JSX 动效组件、逐帧逻辑及可编辑参数契约。公开 video-editing-skill 包含转写、剪辑渲染脚本及规则和评估示例，但不等于高级创意包装或原生工程交付能力。来源：https://agentskills.io/specification；https://github.com/ChatCut-Inc/agent-plugin/tree/main/codex/skills；https://github.com/social-media-skills/video-editing-skill 。
INFERRED/PROPOSED：现有 ai-video-editor 主 Skill 的专业原则与已有代码应保留，优先核对并复用 ChatCut 官方具体操作 Skill，补齐主 Skill 到实际工具的执行映射，而不是新增庞大知识库；口播实战验证实际成片、可编辑动效与工程。当前 Mac 离线，官方能力尚未本机复核，未安装或改动任何 Skill、业务代码或媒体。