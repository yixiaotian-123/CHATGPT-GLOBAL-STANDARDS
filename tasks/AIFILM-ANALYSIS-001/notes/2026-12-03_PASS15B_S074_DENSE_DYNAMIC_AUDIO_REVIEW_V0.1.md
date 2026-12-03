# Pass15B｜S074连续动态、背景视点运动与声音信号复核 V0.1

- Task ID: AIFILM-ANALYSIS-001
- 所属Project: AI影视专业 Skill 体系建设
- 原对话标题: AI影视专业拉片与创作研究系统2
- 日期: 2026-12-03（Asia/Singapore）
- 影片: Tears of Steel (2012)
- 状态: SOURCE_SHA_VERIFIED / ALL_406_FRAMES_DECODED / DENSE_6FPS_VISUAL_REVIEW_OBSERVED_ONCE / EARLY_BACKGROUND_IMAGE_MOTION_MEASURED / CAMERA_MOVE_TYPE_UNRESOLVED / WHISPER_MEDIUM_NO_SPEECH_SEGMENTS / HUMAN_AUDIO_LISTENING_PENDING / REVIEW_MP4_EXTRACTED_VERIFIED / SHOT_REGISTER_V0.3_PROVISIONAL_NOT_FROZEN

## 1. 本次目标与边界

承接S074摄影、人物—机械装置调度与剪辑功能分析V0.1，补充连续时间序列观察、背景特征运动测量及声音信号检查。

本记录是对前一份S074分析的增量补充，不覆盖或改写历史Note，不改变S074边界，也不解决S077。

## 2. 原片与样本

原片：
/Users/jitaji/Downloads/AIFILM-ANALYSIS-001/Pass15_Tears_of_Steel/tears_of_steel_720p.mov

原片SHA-256：
efa9062d9cdb7a338e40ad530dfdf234806743f29ae6a1a136b97ece4e588e8f

S074按当前V0.3临时Shot Register：
- 区间：[10677,11083)，end-exclusive；
- 起始frame 10677 / 07:24.875；
- 结束边界frame 11083 / 07:41.792（不包含）；
- 共406帧，24fps，16.916667秒。

本轮用OpenCV逐帧解码原片中的406帧，解码数量与预期一致。另每4帧抽取一帧，形成102张、约6fps的连续视觉观察样本，制作9页接触表。6fps接触表用于视觉序列观察，不等同于模型对406帧全部逐帧人工阅读，也不等同于原速观看。

## 3. 连续动态观察

### 3.1 白色机械装置的屏幕空间路径

连续样本进一步显示：

1. 07:24.875（frame 10677）：机械装置局部从画面下方偏右进入。
2. 07:25.208–07:26.208（frames 10685–10709）：装置向上进入人物面部前方，并逐渐转移到左侧前景；多个时刻遮挡人物脸部。
3. 07:26.875–07:37.208（frames 10725–10973）：装置主要保持在画面左侧前景；人物的眼神、头部方向和面部朝向持续变化。
4. 07:37.875–07:40.708（frames 10989–11057）：装置再次横跨人物面部前方，逐步占据画面中央及右侧前景，造成连续的部分遮挡。
5. 07:40.875–07:41.708（frames 11061–11081）：装置停留在右侧前景，主角呈左侧面/侧前方视角，后景第二人物可见。

以上是屏幕空间路径，不代表已还原装置真实三维轨迹、旋转轴、动力来源或运动控制方式。不能仅凭这些帧断言装置自主飞行或由主角手持操控；本记录统一称为“白色机械装置”。

### 3.2 主角表演与视线

- 主角先将注意力集中在机械装置上。
- 装置进入面部前方、移至画面左侧及再次横跨面部时，主角的眼神和头部朝向发生相应变化。
- 主角由较明显的三分之四角度逐步转向更侧面的构图。
- 部分抽样帧中口部微张；不能据此确认对白、台词内容或具体情绪动机。
- 以上为OBSERVED_ONCE；未对全部406帧进行人工逐帧表演标注。

### 3.3 后景第二人物

连续样本中，约07:32.042（frame 10849）可见另一位戴眼镜、留胡须的男性进入主角后方的背景区域。随后该人物在机械装置及主角后方保持可见，部分时刻被前景装置遮挡。

该人物的具体身份、台词、进入前的完整走位和与主角的关系不在本次静帧证据范围内。

## 4. 背景特征运动与摄影机判断

### 4.1 背景种子跟踪方法

为避免将主角或机械装置的运动误判为摄影机运动，本轮没有直接采用全画面最大运动簇作为相机运动结论。

在原片首帧10677中，主角主要占据画面左/中部，机械装置位于下方；从右侧背景区域初始化KLT特征：
- 源图像ROI：约x=700–1280、y=0–420（原始1280×534画幅）；
- 在640×267缩放图上对应x=350–640、y=0–210；
- 初始背景特征点：290个；
- 逐帧KLT跟踪，并采用前后向一致性筛选；
- 对有效匹配点采用RANSAC估计局部仿射运动。

### 4.2 测量结果

- 成功跟踪区间：从frame 10677至frame 10837，约6.67秒；
- 159个有效逐帧运动区间；
- 背景特征的中位数图像位移约为：dx +4.67 px/frame，dy +1.00 px/frame；
- 仿射旋转中位数约-0.021°/frame；
- 按逐帧平移估计累加，背景特征场在该跟踪窗口内约向画面右侧移动858px、向下移动99px。

这些是背景特征在图像平面中的运动测量，不是摄影机在现实空间中的物理移动距离，也不能直接换算成焦距、轨道距离或机位路径。

### 4.3 摄影机结论与限制

- 早段约6.6秒的背景稳定特征持续向画面右侧漂移，支持摄影机视点/构图存在明显变化；“整段完全固定机位”的解释不再合适。
- 若只按纯旋转模型解释，背景向右漂移与向左摇摄方向相符；但物理横向移动、弧线运动、主体与摄影机相对移动可能同时存在，不能将其冻结为“左摇”或“横移”中的某一种。
- 背景特征到frame 10837后大量离开画面或被遮挡，剩余跟踪点不足以支持后半段可靠的背景运动估计。
- 全画面KLT/RANSAC在后段会被机械装置的高对比结构吸引。例如frame 11057→11061的诊断图中，内点主要集中在机械装置本身，而不是背景；该区间的全画面仿射结果不能作为摄影机运动证据。
- 因此：早段视点变化有测量支持；后段摄影机具体运动类型仍UNVERIFIED。需要在原速片段中结合背景参照、前景物体运动和人物走位复核。

## 5. 声音信号与自动语音识别检查

### 5.1 原始音轨信息

原片音轨由ffprobe核验：
- 编码：MP3；
- 采样率：44.1kHz；
- 声道：2，stereo；
- 标称码率：约192kbps；
- 原音轨总时长：734.093061秒；视频时长734.166667秒。

从S074精确区间提取：
- WAV：48kHz、stereo、24-bit PCM、16.916667秒、812,000 samples；
- MP3试听副本：128kbps；
- 未修改原片及原始音轨。

### 5.2 自动语音识别结果

使用本机缓存的Whisper medium模型，在Apple MPS上对S074音频进行英文转写：
- 默认no-speech阈值：返回0个segment、空文本；
- 将no-speech阈值降至0.3并以temperature 0复核：仍返回0个segment、空文本。

该结果表示模型在本段未识别出可转写语音，不等于已证明完全没有对白、气声或短促人声。自动转写不能替代人工听审。

### 5.3 音频电平与静音检测

FFmpeg检查：
- 在-45dB、持续0.10秒的silencedetect条件下未检出静音区间；
- 整段总体RMS约-11.62dBFS；
- 峰值约-0.31dBFS；
- 0.5秒窗口的RMS约在-19.7至-6.83dBFS之间。

这说明本段音频持续有信号且动态明显；不能仅凭这些指标判定其中是音乐、机械音效、环境声或对白，也不能据此评价声音设计的主观效果。

**人工声音听审仍PENDING。** 本轮没有直接听到或人工复核原声，故不记录音乐类型、具体音效、对白内容、声画同步点或混音意图。

## 6. 可供人工/当前聊天继续复核的精确片段

本轮已制作原速复核MP4：
/Users/jitaji/Downloads/AIFILM-ANALYSIS-001/Pass15_Tears_of_Steel/Pass15B_SECOND_LAYER/S074_DYNAMIC_AUDIO_REVIEW_V0.1/S074_original_speed_review.mp4

文件验证：
- H.264；
- 1280×534；
- 24fps；
- 406 frames；
- 视频时长16.916667秒；
- AAC音轨，48kHz stereo，约160kbps；
- 文件大小5,538,367 bytes；
- SHA-256：6691f551c5fdf8331bb0b92e12900ddc1fb97619cf5f06be57ca9b5560e73b19。

音频单独试听文件：
/Users/jitaji/Downloads/AIFILM-ANALYSIS-001/Pass15_Tears_of_Steel/Pass15B_SECOND_LAYER/S074_DYNAMIC_AUDIO_REVIEW_V0.1/S074_audio_for_listening.mp3

- 文件大小约265KB；
- SHA-256：e8e44875aa562aca4a329de7a9d74aec7a30bd9b8b5d4997f7946fe2e213b9cb。

原始精度WAV：
S074_original_audio_48k_stereo.wav
SHA-256：a3295d0bd5812637030ac3a933bdd7d6278994413c3d00e865cd1cdc3ef9ea56。

连续接触表：
S074_DENSE_CONTACT_01.jpg–S074_DENSE_CONTACT_09.jpg，共9页、102个样本帧，6fps抽样。

背景运动证据：
S074_RIGHT_BACKGROUND_SEEDED_KLT.csv
SHA-256：71b13f6cb78f292e844f3e0a02319aee28a415cf4f345d83d4e00a1ccd5d487e。

0.5秒音频信号特征：
S074_AUDIO_FEATURES_500MS.csv
SHA-256：3133467b8694de4bfa74975ffd68c66b3ef3bd11bd557da82a536c12423d043f。

34项本地派生文件SHA-256总清单：
S074_DYNAMIC_AUDIO_SHA256_MANIFEST.txt
SHA-256：649ceadb64ff9d285489c854311af28a667c5c90ec9e74d3c932c6427513e154。

全部派生资产保存在Mac本地研究目录，没有上传影片、演员画面或原声到GitHub。

## 7. 结论与证据状态

| 事项 | 状态 |
|---|---|
| 原片SHA与来源Manifest一致 | VERIFIED |
| 406帧完整解码 | VERIFIED |
| 102张6fps样本与9页接触表 | VERIFIED |
| 机械装置屏幕空间运动路径 | OBSERVED_ONCE |
| 主角视线/头部响应变化 | OBSERVED_ONCE |
| 后景第二人物约07:32进入 | OBSERVED_ONCE |
| 前段背景特征持续向右漂移 | VERIFIED（算法测量输出） |
| 前段存在摄影机视点变化 | INFERRED（由背景特征运动支持） |
| 摄影机具体类型：pan/dolly/tracking/arc | UNVERIFIED |
| 后段摄影机运动 | UNVERIFIED |
| Whisper medium未识别语音segment | VERIFIED（模型输出） |
| 音轨持续有信号、无阈值静音区间 | VERIFIED |
| 对白/音乐/环境声/机械音效的人工判断 | PENDING |
| 声画同步与混音设计判断 | PENDING |
| S077隐藏剪辑状态 | UNRESOLVED |
| Shot Register V0.3 | PROVISIONAL_NOT_FROZEN |
| 方法V0.2 | PROPOSED_NOT_FROZEN |

## 8. 下一步

1. 将S074原速复核MP4上传到当前ChatGPT对话，以便直接完成动态和原声的人工语境复核；当前Mac Remote能提取与检查文件，但不能把远端本地音频直接送入本聊天的听觉输入。
2. 人工听审重点：是否有短对白/呼吸/反应声、机械装置运动声、背景环境声、音乐层及其进入/退出点；对每个结论记录精确时间码。
3. 对前段背景视点变化结合原速观看，进一步区分摇摄、横向tracking、arc及主体运动；不得把后段被前景装置污染的全画面光流当作相机运动证据。
4. 完成S074后再选择下一条第二层样本。
5. 保留S077 UNRESOLVED；不新增frame11269硬切，不拆分S077。
6. 保留Shot Register V0.3临时状态，不冻结、不生成V0.4；方法V0.2仍为候选。
