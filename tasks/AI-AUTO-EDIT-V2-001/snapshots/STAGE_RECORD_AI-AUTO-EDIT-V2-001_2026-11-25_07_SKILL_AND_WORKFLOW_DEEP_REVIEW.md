# AI-AUTO-EDIT-V2-001｜阶段记录 07：成熟Skill与工作流深度核验

- 日期：2026-11-25
- Task ID：AI-AUTO-EDIT-V2-001（PROVISIONAL）
- ChatGPT Project：AI自动剪辑项目
- 本地报告：项目文档/全球成熟AI剪辑方案复用研究_工作流与Skill深度核验_20261125.md
- 本地SHA-256：0545509ca653dda9fe2d89ca6cbcc111fef9294c29bdc9f3194259e362a03023
- 性质：只读源码/Skill/测试结构研究；未安装或运行。

## 1. 关键发现

成熟候选的最大复用价值不仅在软件功能，更在Agent制作行为、检查、修复和交付纪律。

### WeftCut Skill与测试
- Skill要求编辑前读取project://tracks/read_project，ID必须从实际读取中取得。
- 每个mutation都要依据工具返回的提交记录验证。
- 批量任务要先取得授权，再begin_agent_session创建checkpoint并锁定undo；失败也必须end_agent_session。
- 结构QC通过check_composition处理hard/warning/review；图形放置后还要render_frames检查像素。
- batch内部最多三轮build/check，剩余问题建立时间范围tacks。
- E2E套件使用真实打包Electron App、PixiJS/WebCodecs renderer和Rust/napi FFmpeg pipeline。
- 平台文档列出Apple Silicon VideoToolbox H.264/HEVC等硬件路径和M1/M3测试证据，但属于作者测试记录；不能替代本机验证。
- 与GPT完整导演包→Codex自主执行兼容：一次性完整任务授权可以作为batch预先同意，但仍须checkpoint、读回、QC和失败收尾。

### Video Shotcraft Skill
- 整体focus是web/desktop产品宣传片；镜头卡可以单独复用为通用动效语汇，但整套pipeline不能直接当成通用纪录片/工业实拍导演流程。
- 区分模板、自主自由创作、共同创作；自主模式由Agent连续推进，协作模式才逐阶段确认。
- 强调从产品自身设计系统提取品牌tokens、真实页面截图、敏感数据脱敏。
- 强节奏BGM先分析真实BPM/相位/鼓点，渲后回测切点；镜头要有明确动作与hold。
- 使用镜头卡必须解析Gallery并读取准确demo源码，不能仅凭卡名重写。
- 独立干净上下文终检，覆盖产品目标、功能完整性、视觉、镜头卡还原、分镜、数据安全、音频节奏。
- 声音设计要求SFX来源/作者/许可/哈希记录；BGM许可单独处理；同一时间线可导出有BGM和无BGM（保留SFX）两版。
- Motion Workbench需要工程manifest和schema props；并非所有烘焙动效都能拆成可编辑原生图层。

### HyperFrames Skill
- Motion Doctrine要求先写vector ledger，再制作镜头seam；切点需考虑轴线、方向、速度和中段运动衔接。
- 不允许用无意义idle wobble填时间；持续运动必须服务信息揭示、镜头运动、UI过程或动作。
- 重要动作与结果之间留有停顿；字幕采用drop/rail/embed分层与overlay理念。
- 适合程序化动效镜头连续性与确定性渲染，不应把统一主运动方向硬套到所有实拍剪辑。

### MakeMyClip Skill
- 先用ingest/ffprobe探测源素材时长、尺寸、fps、音视频流。
- 每次变更后用preview抽帧检查。
- stream-copy的split只能keyframe-accurate，不保证frame-exact；concat要求输入编码/分辨率一致。
- Roadmap明确不定位为多机位、专业调色、多轨混音或Hollywood自动剪辑系统。

## 2. 复用决策

建议蒸馏进现有ai-video-editor：
1. 操作前读取项目/素材/时间线状态，ID必须来自现场读取。
2. 批量操作在完整导演包/任务授权下建立checkpoint/版本点。
3. 工具成功响应不是验收；每次修改必须读回真实结果。
4. 结构QC与真实帧/声音QC双层检查。
5. 内部最多三轮定向修复，剩余问题写时间码tacks交GPT审片。
6. 独立审片上下文，减少制作Agent自我确认偏差。
7. 音乐、SFX、字体、图片和素材许可记录化。
8. 明确原生可编辑层与烘焙层的边界。

选择性采用：
- Shotcraft镜头卡、品牌动效、节拍/声音资产管理、Workbench交付。
- HyperFrames程序化动效连续性、vector ledger、seam gate、确定性渲染。
- MakeMyClip口播ASR、重复take和切点辅助检查。

不直接采用：
- Shotcraft整套产品UI宣传片默认风格。
- HyperFrames单一运动方向作为所有实拍剪辑规则。
- MakeMyClip自动去静音作为整片节奏决策。
- WeftCut独立NLE直接替换ChatCut（先实测再比较）。

## 3. 下一步

1. WeftCut在独立隔离环境验证本机4K源视频、音轨、代理/解码、编辑、checkpoint、导出、重开工程和读回。
2. Shotcraft只提取适合艺特实业的镜头卡/声音/交付规则，不照搬软件产品片视觉。
3. HyperFrames做一项代表性动效镜头与实拍叠加技术对照，确认透明背景、4K和音频同步。
4. 之后更新现有ai-video-editor的最小复用清单，未经用户批准不修改文件。

## 4. 状态

- WeftCut Skill、E2E测试、平台编解码文档：SOURCE_REPORTED。
- Shotcraft Skill、pipeline、sound design、final review、workbench：SOURCE_REPORTED。
- HyperFrames motion/caption doctrine：SOURCE_REPORTED。
- MakeMyClip Skill/roadmap：SOURCE_REPORTED。
- 复用建议：PROPOSED。
- 安装与本机实测：NOT DONE。
