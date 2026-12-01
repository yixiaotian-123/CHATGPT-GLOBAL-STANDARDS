# Pass15｜第三部复杂剧情基准影片候选研究与选择

- **Task ID:** AIFILM-ANALYSIS-001
- **ChatGPT Project:** AI影视专业 Skill 体系建设
- **任务名称/原对话标题:** AI影视专业拉片与创作研究系统
- **日期:** 2026-12-01（Asia/Singapore）
- **状态:** PASS15_CANDIDATE_RESEARCH_AND_SELECTION_COMPLETE / PRIMARY_CANDIDATE_SELECTED_PROVISIONALLY / SOURCE_MEDIA_DOWNLOADED_AND_HASHED / VISUAL_SCREENING_OBSERVED_ONCE / AUDIO_DECODE_PASS / MANUAL_AUDIO_LISTENING_PENDING / EXACT_SEQUENCE_BOUNDARIES_PENDING / IMPLEMENTATION_NOT_STARTED
- **Task branch:** feat/aifilm-analysis-001-bootstrap-2026-11-27
- **前置:** Pass14方法V0.2及R25交接已实际读取；V0.2继续保持PROPOSED_NOT_FROZEN。

## 1. Pass15目标与选择原则

按R25要求，为第三部复杂剧情/动作基准片开展全球候选研究，优先满足：
- 完整作品或3–8分钟完整Sequence可访问；
- 2–4名主要人物或足够复杂的多人互动；
- 具有连续动作、走位、道具/物体交互、空间/视线关系；
- 有多种景别、摄影机运动、剪辑边界；
- 有可访问对白/声音轨道；
- 来源、许可和内部研究边界能够说明。

本轮先核验完整媒体来源、技术参数与权利边界，再决定主样片；不把网页宣传、自动章节或字幕文本当成原片逐镜证据。

## 2. 主候选：Tears of Steel（2012）

### 2.1 作品与来源

- 片名：Tears of Steel
- 制作：Blender Foundation / Blender Institute（Mango open movie）
- 导演：Ian Hubert（以公开项目资料为来源报告）
- 原片时长：本轮下载文件实测734.166667秒，约12分14秒。
- 官方下载目录：https://download.blender.org/demo/movies/ToS/
- 本轮下载文件：**tears_of_steel_720p.mov**
- 本地路径：**~/Downloads/AIFILM-ANALYSIS-001/Pass15_Tears_of_Steel/tears_of_steel_720p.mov**
- 文件大小：372,178,639 bytes
- SHA-256：**efa9062d9cdb7a338e40ad530dfdf234806743f29ae6a1a136b97ece4e588e8f**

### 2.2 媒体规格（VERIFIED）

- MOV / H.264
- 1280×534
- 24fps
- 17,620 frames
- 视频时长734.166667秒
- MP3 stereo / 44.1kHz
- 官方720p文件已在连接的Mac下载；SHA-256已计算。
- 候选区间视频与音频均已用FFmpeg完整解码，未报告解码错误。

### 2.3 许可与权利边界

- Blender官方项目资料和Wikimedia Commons将影片列为Creative Commons Attribution 3.0（CC BY 3.0）。
- 官方项目说明保留演员个人肖像/隐私权。当前用途限定为内部技术和专业影视研究；不得把演员肖像制作成商业人物资产、暗示演员代言，或将演员影像用于商业传播。
- 若未来公开引用影片或改编画面，需保留/提供Blender Foundation署名、CC BY 3.0许可链接，并遵守原片署名要求；本轮不公开传播任何剪辑片段或演员图像。
- 官方下载目录copyright.txt另行说明Original Soundtrack files适用CC BY-ND 3.0。该说明针对独立OST文件。当前只在原片中听审/分析内嵌音轨，不单独提取、混音、改编或再发布OST；任何单独音频再利用需重新核验许可。
- 本轮不把CC BY电影许可扩大解释为演员肖像权或独立OST文件的无限制商业使用许可。

### 2.4 视觉筛查与Sequence候选

初步选择的完整Sequence工作标题：
**教堂记忆覆盖实验与机器人袭击（Memory-overwrite operation and robot attack）**

- **修订后工作区间：**00:02:52–00:09:49
- **近似时长：**00:06:57
- **状态：**PROPOSED / OBSERVED_ONCE；精确首尾帧号、边界类型和内部镜头边界仍待正式审计。
- 选择理由：该段从教堂空间中的行动/人物进入开始，进入控制室与模拟记忆场景，包含人物与机械手臂交互、控制系统操作、倒计时/中止压力、机器人袭击、平行行动线和事后结果。
- 可测试能力：Work/Sequence/Scene/Shot/Visual Unit分层；实拍与CG/VFX区分；多空间关系；人物/物体调度；视线/屏幕方向；动作与道具状态；平行行动和交叉剪辑；摄影机运动；对白与声画关系。
- 视觉审查：已生成全段6秒抽样接触表、关键动作区2秒抽样接触表，以及02:40–03:20、02:52–02:55、08:50–09:50、09:25–10:15等边界上下文接触表。
- **边界纠正：**早期03:09–09:49只是章节标记范围；原片帧显示03:09仍在持续镜头中，不是已验证的Sequence起点。后续将02:52–09:49作为更合适的工作区间，保留历史范围，不覆盖旧记录。
- 02:52–09:49区间的视频和音频解码均通过；这只证明媒体可解码，不证明已完成逐镜或声音分析。

### 2.5 当前限制

- 该片是科幻真人实拍与CG/VFX混合媒介，机器人行动和数字合成占比较高。
- 它适合测试复杂视听结构、多人/多空间、并行行动和VFX连续性；但不能单独代表自然主义人体格斗、写实特技或无CG条件下的物理动作。
- 若后续需要专门验证自然主义人体对抗/特技动作，应使用另一部grounded-action样片作为补充，不把本片结果泛化到该领域。

## 3. 备选候选：Payload（2012）

### 3.1 来源与技术核验

- Vimeo原始发布页：https://vimeo.com/50509389
- Wikimedia Commons文件页：https://commons.wikimedia.org/wiki/File:Payload.webm
- 本地文件：**~/Downloads/AIFILM-ANALYSIS-001/Pass15_Candidate_Payload/Payload.webm**
- 文件大小：104,303,709 bytes
- SHA-256：**de59c40ecc87de7c4b794de6540209bac1298823f8863041ab948f711053e9af**
- 1280×720、25fps、17:55.96
- VP8 video / Vorbis stereo 48kHz
- Commons列示CC BY-SA 3.0；署名Stu Willis，公开改编需遵守ShareAlike。
- Vimeo页面列示主要演员Dylan Russell、Shane Nagle、Margaret Rivette、Joanne Owen-Smith；主创包括导演/编剧、摄影指导、剪辑、VFX、作曲和声音设计。

### 3.2 实际筛查

- 已对全片进行15秒间隔视觉总览。
- 已对开场0–6分钟进行2秒间隔加密视觉抽样。
- 可见内容包括降落伞/货物投放、人物互动、车辆运动、贴地躲避、车内人物关系、夜间检查站/安保互动、工业空间和医院场景。
- 它是较好的自然主义人物/车辆连续性与家庭生存剧情备选。
- 但当前开场0–6分钟覆盖多个不同叙事Beat；尚未确认有一个比Tears of Steel更适合本轮的3–8分钟完整复杂动作Sequence。
- **结论：RESERVE_CANDIDATE，不作为本轮主样片。** 不删除文件和筛查接触表；如后续需要专门补足自然主义人体/车辆动作验证，可再启用。

## 4. 主样片最终推荐

**本轮主样片选择Tears of Steel，工作Sequence为02:52–09:49（约6:57）。**

专业判断：
1. 相比Payload，Tears of Steel当前已识别出更完整、结构更清晰的并行行动Sequence：教堂/控制区域/模拟空间互相切换，具有实验操作、表演、机器人袭击和结果收束。
2. 同时测试真人表演、机械道具、CG/VFX、空间关系、交叉剪辑、动作状态和声音轨道。
3. 官方来源、完整文件、CC BY 3.0电影许可及演员肖像权限制已有明确记录；独立OST的ND许可另行隔离。
4. 其VFX科幻属性是优势也是限制：不能据此宣称自然主义人体格斗能力已验证。

因此该选择是**主样片的专业推荐**，不是所有影片类型的最终标准，也不是方法V0.2冻结。

## 5. 证据状态

### VERIFIED
- Tears of Steel完整官方720p文件已下载，文件大小、SHA-256、视频/音频参数已实际核验。
- 02:52–09:49区间视频与音频均完成FFmpeg解码，无报告错误。
- 已从原片生成并查看全段/重点区域接触表。
- Payload完整文件已下载并核验SHA-256、媒体规格；已完成全片15秒与开场0–6分钟2秒视觉筛查。
- 两部作品的公开许可来源已查阅；Tears of Steel演员肖像权及独立OST许可限制已记录。

### SOURCE_REPORTED
- 官方/平台页面的主创、剧情、许可和发布信息。
- Tears of Steel字幕/章节文本；字幕与自动章节不能替代人工听审或逐镜边界证据。
- Payload Vimeo页面列出的主要演员及主创。

### OBSERVED_ONCE
- Tears of Steel候选Sequence的多人物、多空间、模拟场景、机械手臂、控制室、机器人袭击和结尾结果。
- Payload开场的降落伞、车辆、人物互动、夜间检查站、工业空间和医院等画面。

### PROPOSED / UNVERIFIED / PENDING
- Tears of Steel精确首尾帧号和内部全部Shot/Transition边界。
- 逐镜摄影/灯光/表演/动作/资产状态的完整分析。
- 人工声音听审、说话人、对白、音乐/环境声/拟音、混音和精确AV同步。
- 自然主义人体格斗/特技动作仍未由本片验证。
- Pass15候选选择完成不等于第三部影片拉片完成。

## 6. 本地来源与审查文件

Mac本地工作目录：
**~/Downloads/AIFILM-ANALYSIS-001/**

Tears of Steel：
- **Pass15_Tears_of_Steel/tears_of_steel_720p.mov**
- **Pass15_Tears_of_Steel/SOURCE_MANIFEST.md**
- **Pass15_Tears_of_Steel/contact_sheets/**

Payload reserve：
- **Pass15_Candidate_Payload/Payload.webm**
- **Pass15_Candidate_Payload/contact_sheets/**

原片及接触表均未上传GitHub；GitHub只归档必要来源信息、SHA、研究结论、证据状态和下一步。

## 7. 下一阶段：Pass15A序列结构与镜头边界审计

1. 对Tears of Steel 02:52–09:49建立Sequence/Scene/Visual Unit/Shot层级。
2. 锁定精确首尾帧和帧率/PTS时间基准；识别硬切、软转场、遮挡、镜头内运动和VFX变化。
3. 建立全段时间轴，区分真人实拍、屏幕/模拟内容、CG/VFX、合成层及图形事件；不将视觉单元数直接当摄影镜头数。
4. 建立空间图、人物/物体行动路径、视线/屏幕方向和动作状态链。
5. 在原片内进行人工声音听审与AV关系核查；不单独提取或再发布OST。
6. 完成后再与Pass9和Pass12/13对照，评估方法V0.2；不因一部影片就冻结全部类型规则。

## 8. 保护与治理边界

- Task ID继续为AIFILM-ANALYSIS-001。
- 不修改main；不合并/rebase/force-push；不清理分支。
- 不覆盖R23/R24/R25或Pass9–Pass14历史记录。
- 不上传原片、独立OST或演员商业肖像资产。
- 不创建Skill、不开发代码、不修改其他Task。
- Mac镜像与ChatGPT Project Sources状态未核验。
