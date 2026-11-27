# 初始能力盘点与差距分析

- **Task ID:** AIFILM-ANALYSIS-001
- **日期:** 2026-11-27
- **验证环境:** ChatGPT GitHub Connector + Mac Remote + 当前可用 Skills + 公开网络资料
- **状态:** 当前现场检查为 VERIFIED；历史资料按 SOURCE_REPORTED 标记；未执行媒体分析或生成测试。

## 1. 任务身份与查重

- 当前专业项目上下文：AI影视专业 Skill 体系建设。
- 新任务独立 Task ID：AIFILM-ANALYSIS-001。
- 已检查 GitHub 权威仓库 main、现有任务索引、当前本机工作区及已发现相关任务；未发现相同任务名称或该 Task ID 的现存记录。
- JITAJI-DIRECTOR-IP-001 的 2026-11-27 交接明确要求在现有 AI 影视专业 Skill 项目内新建独立拉片任务，不另建 Project，也不复用 JITAJI 任务 ID。
- 当前用户指令明确测试作品不得预设，覆盖此前交接中提出的《十分钟后再走》候选测试建议。
- GitHub main 的 PROJECT_REGISTRY 1.4.16 当前登记 AIVP-AGENT-001，但未登记本机 AI影视专业 Skill 体系工作区 README 所标识的 AIFILM-SKILL-001。两者是不同身份：本机工作区 Task ID 为 AIFILM-SKILL-001；GitHub AIVP 仓库名称为 AIFILM-SKILL-001，其注册 Task ID 为 AIVP-AGENT-001。不得混用。
- 相关任务均保持独立：AIFILM-SKILL-001、AIVP-AGENT-001、COMMERCIAL-FILM-METHOD-001、COMMERCIAL-FILM-CONTENT-001、JITAJI-DIRECTOR-IP-001。

## 2. 现有系统和Skill资产

### 2.1 本机 AI影视专业 Skill 体系工作区

路径：`/Users/jitaji/Documents/ChatGPT/AI影视专业 Skill 体系建设/`

- README 标识 Task ID：AIFILM-SKILL-001。
- 当前分支 main，HEAD：`d839335eea1934dad21803d92a7f96b85ef880dd`。
- 当前工作区存在大量未提交修改和未跟踪文件；只读检查，没有修改、清理、覆盖或提交。
- 已有六个核心原型Skill：S00 Film Task Director、S01 Story Director、S03 Visual Development、S04 Cinematography/Storyboard、S08 Lighting Director、S09 Performance Director。
- 已有知识单元/关系契约、JSONL确定性检索原型、任务路由、连续性及QA相关实现。
- 历史项目记录报告：55/55单元测试、4/4 Skill结构检查、29个Python文件语法检查通过；这些证明局部软件检查，不证明真实影视作品理解能力。
- BENCH-VIDEO-001 的 2026-11-21 Codex Runtime 探测受到服务端使用额度限制，未完成该轮运行时调用；不能声称已完成真实视频拉片。
- 以上目录和工作区全部保护。本任务不直接在该目录开发。

### 2.2 AIVP专业导演与视觉制作仓库

仓库：`yixiaotian-123/AIFILM-SKILL-001`；main注册Task ID：AIVP-AGENT-001。

已读取入口、治理、来源索引、交接、可部署系统提示词及核心规范。已有电影语言、动作理解、多镜头连续性、摄影/导演设计、Prompt编译和模型适配等资料；未发现一个已完整运行并通过真实作品验收的独立拉片系统。

### 2.3 本机媒体处理与分析Skills

**Video Downloader 2.1**：`/Users/jitaji/.codex/skills/video-downloader/`

- CLI `--help` 实际运行成功。
- FFmpeg、FFprobe、yt-dlp、Whisper CLI 存在。
- 本地Python环境未发现 cv2、numpy、torch、transformers、librosa、PySceneDetect、av 等模块。
- ARK_API_KEY、LONGCAT_API_KEY、SILICONFLOW_API_KEY 均未配置。
- 未运行真实ASR模型、未处理任何视频、未调用云端视觉模型。
- 已有视频/音频探测、关键帧、FFmpeg场景变化检测、ASR、视觉分析计划、时间戳观察和多模态交接文件结构。
- 默认关键帧模式是稀疏采样；完整视频和Agent片段模式可调用云模型，但模型采样并不等于逐帧/逐镜头完整证据。
- 本机Whisper CLI存在不代表模型已缓存或可完整运行；该Skill要求明确选择本地Whisper，不会静默回退。
- LongCat视频路线会将素材上传至Uguu公网临时托管，当前Skill记录约三小时自动过期且不能提前删除。任何云上传均须先展示实际上传范围并取得用户授权；本任务没有上传素材。

**ChatCut Visual Analysis**：`/Users/jitaji/.agents/skills/chatcut-visual-analysis/`

- Skill和scene-breakdown参考文件已读取。
- 提供镜头/场景时间轴、相邻帧、动作前中后状态、对白时间戳、时间线与音轨核查方法。
- 依赖ChatCut Desktop的专用工具；当前ChatGPT会话没有连接这些ChatCut工具，不能将本地Skill文件存在描述成当前会话可调用。

**DIRcreative**：已安装reference-video analysis / video-distillation相关方法，以及AI film asset stress test和production ledger。其视频蒸馏资料引用的 `film-breakdown-distiller` 和 `video-analysis-mvp`，在本次检查的本机 `.codex/skills`、`.agents/skills`、`Documents/ChatGPT` 和相关工作区中未找到；当前可访问Skills目录也未列出该独立Skill。该依赖状态为 BLOCKED/NOT FOUND，不可宣称已部署。

## 3. 可复用的既有拉片成果

### 3.1 COMMERCIAL-FILM-METHOD-001

已读取其 R09 交接和阶段材料。其真实商业短片样本有36个主要镜头段、9个序列及镜头级生产分析资料；但音轨人工听审、精确剪辑点和真实图片/视频生成验证仍有缺口。它是独立业务任务，不作为新系统的完整能力证明。

### 3.2 COMMERCIAL-FILM-CONTENT-001

在治理仓库分支 `feat/commercial-film-method-handoff-2026-11-25` 最新HEAD `8b5d980eb6a05e9a920e9c5fdde2045f9dc567e3` 读取到 R18、Skill Candidate R2 的 `reference_film_pull_analysis.md` 及相关参考资料。

可复用的设计包括：
- P0-P7分析流程。
- Sequence / Scene / Shot 多级结构。
- 证据层与专业判断区分。
- 导演意图、表演、摄影、灯光、声音、剪辑的分析视角。
- 创作机制卡和方法迁移。
- 质量控制与停止条件。

但它服务于商业产品故事短剧创作，R2仍是候选资料，不是已安装或已通过运行时验收的通用电影分析系统。相关样片复核仍有完整观看、精确剪辑点和原声人工听审缺口。只复用方法，不复制其业务任务、样片或生产文件。

## 4. 外部研究初步结果

### 4.1 电影专业分析方法

《Film Art: An Introduction》第13版的分析框架覆盖叙事形式、场面调度、摄影、剪辑、声音、风格和类型。关键原则是将镜头选择放回场景与全片的形式关系中解释，而不是孤立罗列摄影术语。

幽默研究不能只判断台词是否好笑。2024年《Comic Timing in Contemporary Slapstick Films》研究了铺垫/兑现时长、预期违背、延迟和停顿对喜剧效果的作用。

### 4.2 电影理解基准

- CinematicVQA（2026，arXiv:2609.28813）：提出Cinematic Scene Graph，连接 technique → perceptual presentation → narrative function；指出模型描述画面比识别背后电影技术更容易，单纯CoT没有稳定增益。
- CineTechBench（NeurIPS 2025）：七个摄影维度（景别、角度、构图、运镜、灯光、色彩、焦距），600+图像、120段影片，适合摄影技术识别基准。
- Cinéaste（arXiv:2509.14227）：电影视觉推理、状态变化、时间顺序、因果和主题理解；长程时间顺序仍是明显瓶颈。
- InfiniBench（EMNLP 2025）：1000+小时长视频、约87.7K问答；研究显示长视频定位和推理仍困难，模型可能依赖标题等元信息而非真实视听证据。

### 4.3 视频模型与工具候选

- Gemini 3.1 Pro：官方文档列出约45分钟带音频、约1小时无音频；File API默认1 FPS，音频1Kbps单声道；快速动作会丢细节，非语音声音识别可能出错。
- Qwen3-VL：官方资料宣称长上下文与秒级时间戳对齐；仍需实际对比测试。
- InternVideo3：2026年发布的开源长视频理解模型及初步工具辅助视频Agent；需核对本机部署成本和硬件要求。
- LongCat-2.5：视频输入仅接受公网URL，单视频不超过100MB、时长小于1小时；本机当前Uguu路线有公网暴露风险。
- PySceneDetect：成熟场景变化检测工具候选；当前Mac尚未安装，不能与已安装工具混为一谈。

这些模型和工具均是研究候选，不是已验证的项目依赖或正式能力。

## 5. 核心能力差距

| 能力 | 当前资产 | 差距 |
|---|---|---|
| 原片获取与媒体探测 | Video Downloader、FFmpeg/FFprobe | 云模型无密钥；Whisper模型运行待验 |
| 镜头/场景边界 | FFmpeg场景变化检测、ChatCut方法 | 尚无已验收的逐镜头切点准确率 |
| 视听证据对齐 | 帧、ASR、时间戳文件结构 | 缺稳定的画面/对白/音乐/音效统一证据账本 |
| 故事与人物动机 | Story Director等创作Skill | 缺从原片反向推断目标、障碍、策略、转折的完整流程 |
| 表演与情绪 | Performance Director、ChatCut方法 | 微表情、眼神、身体动作和反应时机缺真实片段验证 |
| 摄影与灯光 | Cinematography、Lighting、AIVP电影语言规范 | 术语识别与叙事功能解释未建立稳定因果链 |
| 声音与剪辑 | ASR、剪辑相关Skills | 缺人工听审、音乐/环境/拟音/静默/声桥和剪辑节奏的统一分析 |
| 幽默机制 | 一般故事与表演能力 | 缺专门的预期、误导、反转、停顿、地位变化、反应及兑现机制模型 |
| 创作核心/来源 | 可查剧本、访谈等外部资料 | 缺创作来源、实际导演意图与成片形式推断的证据隔离 |
| 视听因果解释 | CinematicVQA和既有机制卡方法可借鉴 | 缺跨表演、声音、剪辑、摄影的多模态因果图 |
| 方法迁移 | 商业短剧R2候选有迁移思路 | 缺跨类型原创迁移及效果验收 |
| 系统运行 | 本地预处理入口与原型Skills | 缺从真实完整作品到原创迁移的端到端验收 |

## 6. 专业判断

真正的缺口不是缺少一个“能总结视频”的模型，而是缺少一套**证据优先、跨模态对齐、结构化解释、因果推理和创作迁移**的完整分析方法。

必须严格区分：
1. 原片可直接观察的事实。
2. 基于电影专业知识的解释。
3. 对创作者实际意图的推断。
4. 有剧本、访谈、制作资料支持的真实创作来源。
5. 通过观众/专家评估验证的实际效果。

只凭成片不能确定导演真实想法、摄影机型号、焦距、灯位或滤镜。缺少一手资料时，必须标记推断并保留替代解释。

## 7. 最小可执行建设方案（PROPOSED）

### 7.1 架构原则

采用一个统一分析入口 + 确定性媒体处理工具 + 顺序执行的专业分析视角；首期不建立多智能体系统。

核心数据关系建议：
- Work → Sequence → Scene → Shot → Beat。
- Evidence（帧、音轨片段、对白、字幕、切点、时间戳）绑定原片。
- Technique → Perceptual Effect → Narrative/Emotional Function。
- Character Goal / Obstacle / Tactic / State Change。
- Interpretation Claim / Confidence / Alternative Explanation / Source Provenance。
- Mechanism Card / Conditions / Failure Boundaries / Transfer Record。

初期可用有ID的JSON/JSONL与Markdown保存，先不引入新图数据库、向量数据库或训练模型；必要时映射复用AIFILM现有知识单元/关系契约，但不修改其冻结字段。

### 7.2 首个纵向切片

1. 输入一部研究阶段选定且具有合法分析权限的完整作品及原声。
2. 复用Video Downloader、FFmpeg/FFprobe和经授权的ASR；如ChatCut工具接通则作为可选辅助。
3. 建立全片结构、镜头切点、关键帧、对白/音频时间轴和证据账本。
4. 由单一分析Skill按顺序执行：全片创意命题 → 故事/人物 → 表演 → 摄影/灯光 → 声音/剪辑 → 情绪与幽默 → 视听因果。
5. 对每个重要解释建立“技术选择→感知效果→叙事/情绪功能”关系，并附原片时间码、证据、置信度和替代解释。
6. 输出少量可迁移的机制卡：原片证据、起效机制、适用条件、失败边界、原创改写方法。
7. 选择一项不同题材的原创任务，验证机制是否能被重新创作，而非复制表面风格。

### 7.3 知识组织

不采用简单的“全局知识库+项目知识库”两层结构。建议以五类可追溯对象组织：
1. 来源与版权/版本登记。
2. 原片证据账本。
3. 作品结构与电影语言解释图。
4. 跨作品创作机制库（候选/重复观察/实战验证/正式认可）。
5. 原创迁移及结果验证记录。

### 7.4 测试作品选择标准

测试作品在后续研究后选择，不预设片名。候选必须具备：
- 完整、可核验的原片和原声。
- 合法分析/处理权限。
- 清晰的叙事、表演、摄影、灯光、声音或剪辑特征。
- 足够复杂但能人工逐段复核。
- 若测试创作来源，还须有可信的一手剧本、访谈或制作资料。
- 测试组合应覆盖不同类型，不以一部作品代表全部能力。

### 7.5 验收

- 镜头与时间码准确，重要结论可回到原片复核。
- 不编造摄影参数、创作者意图或声音事件。
- 能解释人物动机、表演变化、视听选择及其功能。
- 能解释情绪曲线和幽默机制的因果链。
- 能区分观察、解释、推断与已证实来源。
- 能把机制迁移到原创作品，并经专业评审判断其是否有效。
- 文档/提示词检查、工具运行检查、真实模型分析质量和原创迁移验收分开记录。

## 8. 当前未执行事项与保护要求

- 未创建/修改任何专业Skill或生产代码。
- 未修改AIFILM-SKILL-001工作区、AIVP仓库、商业短片任务或个人IP任务。
- 未安装新软件、未下载模型、未配置API Key。
- 未上传任何原片或调用云端视频理解API。
- 未选择测试作品，未完成真实拉片或原创迁移测试。
- ChatGPT Project Sources状态未在本轮核验，未上传任何文件。

## 9. 公开研究来源索引

- Film Art, 13th Edition: https://www.mheducation.com.sg/film-art-an-introduction-ise-9781265205478-asia-group
- CinematicVQA: https://arxiv.org/abs/2609.28813
- CineTechBench: https://github.com/PRIS-CV/CineTechBench
- Cinéaste: https://arxiv.org/abs/2509.14227
- InfiniBench: https://aclanthology.org/2025.emnlp-main.984/
- Gemini video understanding: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding
- Qwen3-VL: https://github.com/QwenLM/Qwen3-VL
- InternVideo3: https://github.com/OpenGVLab/InternVideo/tree/main/InternVideo3
- LongCat video understanding: https://longcat.ai/platform/docs/image-video-understanding
- PySceneDetect: https://www.scenedetect.com/docs/latest/index.html
- Comic Timing in Contemporary Slapstick Films: https://doi.org/10.3167/proj.2024.180201
