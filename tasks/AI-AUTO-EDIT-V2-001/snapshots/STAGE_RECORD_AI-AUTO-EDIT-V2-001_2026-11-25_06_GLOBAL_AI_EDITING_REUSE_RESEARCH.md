# AI-AUTO-EDIT-V2-001｜阶段记录 06：全球成熟AI剪辑方案第一批源码核验

- 日期：2026-11-25
- Task ID：AI-AUTO-EDIT-V2-001（PROVISIONAL）
- ChatGPT Project：AI自动剪辑项目
- 本地报告：项目文档/全球成熟AI剪辑方案复用研究_第一批源码核验_20261125.md
- 本地SHA-256：daa75711b4a0a251f50ff408a79ebbb9dfd3a06b5b2b72b11fab9c96575314ce
- 研究性质：公开README、源码、许可证和自动化测试结构核验；未安装候选、未在本机进行真实生成质量测试。

## 1. 结论

- ChatCut 0.10.12继续作为当前主NLE执行器；真实只读MCP读取通过，但完整剪辑闭环未验证。
- WeftCut是最值得隔离实测的替代/对照候选：MIT，支持Agent/MCP控制完整多轨桌面NLE，含checkpoint/undo/timeline diff和导出；仓库有MCP编辑/导出E2E测试。但测试编辑主体使用合成色块，不证明真实4K素材与商业影片质量；活跃开发中。
- Video Shotcraft作为品牌动效、镜头卡、Motion Workbench、Remotion和可编辑剪映工程模块候选。
- HyperFrames作为HTML/GSAP确定性程序化渲染候选。
- OpenFilm作为film.html/Web Film协议与Studio可视化编辑候选；Protocol 0.1仍为draft。与HyperFrames重叠，不建议两套同时作为主渲染框架。
- MakeMyClip作为本地口播/采访粗剪、ASR、去重复take、字幕和FCPXML/XMEML辅助工具，不接管整片。
- CutPilot无开源许可证，不纳入代码复用；OpenChatCut AGPL-3.0，不合并代码；Herk license字段NOASSERTION，仅参考方法。
- FireRed-OpenStoryline只参考素材语义理解、风格Skill和对话式工作流，不作为主NLE。

## 2. 关键证据

- WeftCut仓库：MIT；GitHub API记录399 stars、62 forks、last pushed 2026-11-25。README说明MCP直接控制多轨时间线、keyframes、captions、audio mixer、checkpoint、undo、agent review diff。mcp-editing-workflow.spec.ts覆盖创建工程、建轨、合成色块编辑、读回、MP4导出和ffprobe核验；这是工具闭环测试，不是实拍商业影片验收。
- MakeMyClip/editor：MIT；README版本0.5.0，Node >=24；本地FFmpeg/whisper.cpp，MCP/CLI/浏览器时间线，静音、逐词转录、重复take、字幕、竖屏重构图、响度、cut check、FCPXML/XMEML导出。README明确不适合数百镜头/长时间线，也不提供专业调色和多轨音频混音。
- Video Shotcraft：仓库含SKILL.md、demos、jianying-export、workbench。README描述Motion Workbench分轨、属性编辑、Remotion渲染和Jianying Pro 11.2导出验证。需要逐项核实字体/音乐/音效和依赖授权。
- HyperFrames：Apache-2.0；GitHub API记录约89,797 stars、8,372 forks、last pushed 2026-11-25。HTML/CSS/JS/媒体与动画确定性渲染，提供Codex Skill与Studio。
- OpenFilm：MIT；film.html以网页轨道组织镜头/视频/图像/音频，Studio支持手动编辑；协议0.1 draft，非Resolve/Premiere原生工程。
- CutPilot README声明无开源许可证，GitHub API记录0 stars、0 forks、last pushed 2026-07-18；不安装、不复制代码。
- OpenChatCut：AGPL-3.0，功能与ChatCut重叠，不直接并入。
- Herk Edit Kit：GitHub license字段NOASSERTION，不复制代码或资产。

## 3. 推荐分层

- 主NLE：ChatCut现有环境；WeftCut只作为隔离对照。
- 口播粗剪：MakeMyClip按需调用。
- 品牌动效：Video Shotcraft选择性复用镜头卡/Workbench方法。
- 程序化视觉：HyperFrames与OpenFilm二选一实测。
- 专业后期：Resolve待21.1+、Studio授权、MCP连接验证后再评估。
- 媒体技术层：FFmpeg/FFprobe。
- GPT导演制作包与Codex自主执行模式保持不变。

## 4. 未执行

- 未安装/升级任何候选项目或Skill。
- 未导入艺特实业素材到任何新项目。
- 未修改现有ai-video-editor、ChatCut项目、代码或原始媒体。
- 未完成WeftCut、MakeMyClip、HyperFrames、OpenFilm、Shotcraft本机实测。
- 未形成最终技术选型冻结。

## 5. 下一步

1. 深入核验WeftCut的Skill、MCP schema、媒体导入/解码/代理、数据模型、导出格式与测试覆盖；然后才决定是否建立独立空项目实测。
2. 深入核验Video Shotcraft镜头卡/声音/商业素材授权、工作流与工程导出。
3. 对比HyperFrames/OpenFilm真实实拍合成、透明背景、4K、中文字体、音频和外部NLE交付。
4. 评估MakeMyClip对中文普通话ASR、字幕和工程导出的实际支持。
5. 以艺特实业为最终业务基准，但不得未经用户批准创建/切换项目或导入素材。

## 6. 状态标签

- 候选README/源码/许可证/测试结构：SOURCE_REPORTED。
- WeftCut隔离实测：UNVERIFIED。
- MakeMyClip中文ASR及工程往返：UNVERIFIED。
- Shotcraft商业素材授权与实际项目适配：UNVERIFIED。
- HyperFrames/OpenFilm本机真实输出：UNVERIFIED。
- 推荐分层架构：PROPOSED。
- 最终技术选型冻结：NOT DONE。
