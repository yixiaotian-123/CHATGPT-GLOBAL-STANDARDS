# AI-AUTO-EDIT-V2-001｜阶段记录 04：核心技术选型与整合评估

- 日期：2026-11-25
- Task ID：AI-AUTO-EDIT-V2-001（PROVISIONAL，待用户正式确认）
- ChatGPT Project：AI自动剪辑项目
- 本地工作区：/Users/jitaji/Documents/ChatGPT/AI自动剪辑项目
- 本地评估报告：项目文档/AI自动剪辑核心技术选型与整合评估_V1.0_DRAFT_20261125.md
- GitHub归档仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- 归档分支：feat/ai-task-hub-bootstrap-2026-11-25
- 本阶段性质：只读现场核验、公开源码/官方资料研究、技术路线建议；未安装软件或修改既有工程。

## 1. 本阶段接管与来源核验

- 读取用户本轮上传的完整任务交接快照R03（/mnt/data/pasted.txt，251行），以R03中艺特实业7.6素材、GPT一次性交付导演包→Codex自主剪辑→GPT审片→Codex集中修改的协作方式为当前主线。
- 从GitHub main及建设分支读取AGENTS.md、CHATGPT_HANDOFF_POLICY.md、PROJECT_REGISTRY.md、registry.json、R01及Stage01。
- 发现R03所提及的R02/Stage02、Stage03在当前GitHub main/建设分支递归树及本机项目目录中均未找到；不推断其不存在于其他归档位置，当前标记为UNVERIFIED/NOT FOUND IN CHECKED LOCATIONS。保留R03原件，不覆盖历史。
- Task ID仍为PROVISIONAL；没有用户正式确认。

## 2. 本机现场核验（VERIFIED）

- 工作区路径：/Users/jitaji/Documents/ChatGPT/AI自动剪辑项目。
- Git：master；无可解析HEAD/首次Commit；无remote。
- .agents/、src/、tests/、实验区/、输出成片/、项目文档/及skills-lock.json均为未跟踪成果，全部保护。
- ai-video-editor/SKILL.md：124行；SHA-256 9b9709c942a040b8f3d2bbde76f3ee2f9d365fc42a65406c4e1b5f5c1230c228，与R01记录一致。
- 软件：ChatCut Desktop 0.10.12；DaVinci Resolve 21.0.1；Premiere Pro 25.1；Codex CLI 0.167.0；Node 26.0.0；FFmpeg 8.0.1。
- ChatCut MCP工具缓存appVersion 0.10.12，共73项；Codex配置中chatcut_desktop为enabled。配置/缓存存在不等于本轮真实MCP调用通过。
- OpenFilm与HyperFrames专用Skill未在常见Codex/项目路径发现。
- 艺特实业原始目录 /Volumes/日常素材盘/匠仓/7.6艺特实业 存在；递归文件数477。
- 艺特实业输出目录存在，65个文件。
- R0.3静音版：H.264 1920x1080 25fps，40.64秒，54,891,726 bytes；本轮全片FFmpeg解码退出码0。
- R0.3A原同期声版：H.264 1920x1080 25fps + AAC 48kHz双声道，40.64秒，55,477,451 bytes；本轮全片FFmpeg解码退出码0。
- 两版均为试剪/参考片，不是正式成片。

## 3. 公开技术与官方文档核验

- ChatCut官方Desktop Agent Workflow：先target/read项目，再导入、编辑、回读时间线、实际预览并听音；不能把工具成功回复当作结果验收。
- ChatCut Product Facts/Resolve MCP说明：Desktop可导出FCP7 XMEML到Premiere/Resolve；XML不携带全部字幕、GIF、动态图形、SVG、文本、部分效果与转场，必须检查丢失清单并重建或预渲染。
- Blackmagic官方Resolve 21.1公告与Studio Feature Matrix：21.1支持MCP兼容AI助手；AI Assistants和Scripting API列为Studio功能。本机仍为21.0.1，Studio授权未核实，不能称已接通。
- Adobe官方Premiere UXP DOM：可打开项目、访问活动序列并修改项目对象；本机没有已验证的Codex专用UXP/MCP桥。
- OpenFilm源码/README及MIT许可证：Agent创作HTML/网页式film，Studio支持手动编辑和渲染；适合作为镜头/视觉工作台，不等于原生NLE工程。
- HyperFrames源码/README及Apache-2.0许可证：HTML/GSAP/逐帧渲染路线，适合程序化镜头与动画，不是完整多轨NLE。
- Video Shotcraft源码/README及Apache-2.0许可证：124张镜头配方卡、150镜头样片、Remotion、节拍/声音设计、Motion Workbench和剪映草稿导出；主要聚焦产品/软件宣传片，应选择性复用。
- Herk Edit Kit GitHub元数据license为NOASSERTION；定位短视频/口播流程，不复制代码/资产，方法可作参考。
- FireRed-OpenStoryline Apache-2.0，基于Python/MoviePy/LangChain等，README明确AI转场依赖第三方生成服务，成本和结果不确定；不作为主NLE。
- OpenChatCut AGPL-3.0，与本机ChatCut功能方向重叠，存在许可证/集成义务风险；不安装、不合并代码，仅作对照研究。

## 4. 技术选型结论（PROPOSED）

建议近期主线：
1. ChatCut Desktop MCP作为实拍素材和多轨剪辑主执行器，优先保留其原生可编辑工程。
2. 现有ai-video-editor作为唯一主导演剪辑Skill入口，补齐工具调用契约、项目状态读回、失败恢复、QC与交付，而不是新建多个平行主Skill。
3. FFmpeg/FFprobe承担确定性媒体探测、抽取、转码、音频测量与技术QC，不承担叙事判断。
4. Resolve仅在版本升级至21.1+、Studio授权确认、官方MCP连接实测后，作为专业调色/Fairlight/Fusion后期候选。
5. OpenFilm/HyperFrames/Video Shotcraft作为按需视觉制作模块，输出渲染镜头/透明图形，再进入主时间线；不替代主NLE。
6. Premiere UXP暂不投入插件开发；OpenChatCut、FireRed、Herk暂不安装。

## 5. 本阶段未执行

- 未安装/升级任何软件或第三方Skill。
- 未修改ai-video-editor、Python源码、测试、数据库或既有ChatCut工程。
- 未修改原始艺特实业素材、未批量分析/上传/调用付费生成。
- 未提交本地业务Git、未配置remote、未清理未跟踪成果。
- 未完成ChatCut 0.10.12当前会话MCP真实编辑闭环。
- 未完成最终导演包、正式影片或独立审片验收。

## 6. 下一步优先级

1. 在当前Codex运行环境只读复测ChatCut 0.10.12：list_projects、get_active_project、读取指定项目；未经确认不打开或修改历史项目。
2. 核实艺特实业现有ChatCut工程身份和素材池；必要时由用户批准后建立独立工作项目/工作副本，原始素材只读。
3. 基于已有R0.3/R0.3A、镜头审查、事实核验和声音方案，完成GPT一次性交付导演制作包。
4. Codex按完整任务授权自主剪辑、内部QC、修复、保存ChatCut原生工程并输出母版。
5. GPT审查真实成片，输出集中时间码修改单；Codex集中修改后复审。
6. 最终验收创作质量、事实、声音、颜色、字幕、技术、原生工程可编辑性、制作耗时与人工介入次数。

## 7. 状态标签

- P0本机工作区/现有试剪核验：VERIFIED。
- ChatCut 0.10.12版本、MCP配置enabled、73工具缓存：VERIFIED（配置/缓存层）。
- ChatCut 0.10.12当前Codex会话真实MCP操作：UNVERIFIED。
- Resolve 21.1官方AI助手功能：SOURCE_REPORTED；本机安装/Studio授权/连接：UNVERIFIED。
- OpenFilm/HyperFrames/Video Shotcraft等公开源码和许可：SOURCE_REPORTED；本机运行：UNVERIFIED。
- 推荐技术组合：PROPOSED。
- 真实Codex端到端商业影片验收：NOT DONE。
