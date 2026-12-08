# 成熟 Skill、开源项目与工具来源审查

本清单是研究与复用入口，不代表已安装、已授权或已在本机验证。使用前检查当前版本、许可证、依赖、安全、平台、输入输出、功能边界和真实案例。

## 1. Agent 原生视频创作
- OpenFilm：https://github.com/openfilm/openfilm
  - MIT；公开说明支持 Codex 等 coding agents、可编辑时间线、Canvas、Color、音乐/SFX/素材库、导出到 Final Cut/Premiere/Resolve。
  - 适合研究 agent 与可视化编辑器协同、可编辑资产和 Skill/资产分离。
  - 其 Skill 规范强调 brief 描述“成片结果和必须成立的属性”，不要把每个创作技法写死；同时提供 evals 记录真实请求和结果。
  - 不能因此认定 OpenFilm 是专业 NLE 的完全替代品；需核实多轨/色彩/声音功能与本机兼容性。

- FireRed-OpenStoryline：https://github.com/FireRedTeam/FireRed-OpenStoryline
  - Apache-2.0；公开说明支持素材理解、脚本、音乐/旁白/字体推荐、对话式修改、Style Skill 归档。
  - 更适合作为 AI 视频生成/编辑工作流参考；AI 转场使用第三方生成服务，成本和结果不确定。演示质量与用户真实素材结果需区分。

- OpenChatCut：https://github.com/0xsline/OpenChatCut
  - AGPL；开源 Agent-native 时间线编辑器，宣称支持 Codex/Claude Code、可编辑多轨、字幕、音乐、音效、动态图形、效果、FCPXML。
  - 可作为 ChatCut 类工作流的对照研究；AGPL 具有较强衍生/网络服务开源义务，集成前需审查许可证，不可直接复制进闭源项目。

## 2. 分工型视频制作工具链
- Herk Edit Kit：https://github.com/nateherkai/herk-edit-kit
  - README 声明包含15个 Skills、HyperFrames 模板、transcription/silence/mistake/B-roll/captions/music/SFX/beat-sync/QC 工具和真实短视频案例。
  - 重点借鉴：编辑 playbook、反馈变规则、短视频工作流、故事规划和实际审片。
  - 其具体节奏数字来自作者自己的27条 Reels 与个人风格，不能直接当作活动片/纪录片标准。仓库许可证状态需单独核验后再复制资产或代码。

- ffmpeg-skill：https://github.com/kajisho5/ffmpeg-skill
  - MIT；本地 FFmpeg 工具集，公开 README 声称42项工具，支持媒体剪切、字幕、reframe、响度、交付检查、批处理和 MCP。
  - 适合确定性媒体处理，不承担故事判断或最终创意审批。

- media-analysis-skill：https://github.com/kajisho5/media-analysis-skill
  - MIT；本地 ffprobe/ffmpeg 测量，结构化 Observations，不负责推理、决策或编辑。
  - 适合将测量事实与 AI 主观判断分离。

- audio-production-skill：https://github.com/kajisho5/audio-production-skill
  - MIT；typed audio operation graph，公开 README 包含 gain/trim/cut/fade/normalize/loudness/mix/ducking/stems/noise reduction/dynamics 等操作。
  - 适合可追溯音频处理执行，不替代听觉审片或声音导演判断。

- video-production-agent：https://github.com/kajisho5/video-production-agent
  - MIT；公开 README 描述 brain/orchestrator，串联 brief、observation、inference、decision、plan、validation、execute、QA、provenance。
  - README 明确部分能力仍是设计阶段，conference pipeline、web UI、job queue 等未实现；不能把它宣传为已完成的完整专业编辑器。

## 3. 采用原则
- 优先采用成熟项目的完整 Skill/流程/工具，不把其作者个人风格推广为普遍规律。
- 复用前检查许可证和第三方资产条款。MIT/Apache-2.0 与 AGPL/NOASSERTION 的义务不同。
- 不因 stars 或 README 宣传就认定质量；查看 releases、提交活跃度、issues、tests、演示原始素材、输出和局限。
- 对关键方案做全量真实业务验证；不以3–5个片段拼接证明专业能力。
- 对外部工具的本机安装、MCP 可用、实际执行成功分别记录，不混淆。
