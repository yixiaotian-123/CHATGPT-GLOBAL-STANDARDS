# Pass15B｜S074本地音频工具复核与频谱事件图 V0.1

- Task ID: AIFILM-ANALYSIS-001
- 日期: 2026-12-03（Asia/Singapore）
- 来源: Mac Remote授权研究目录中的本地S074原速复核视频与48kHz stereo WAV
- 状态: LOCAL_FILE_LOCATED_AND_HASH_VERIFIED / FASTER_WHISPER_SMALL_NO_SPEECH_SEGMENTS / SPECTRAL_MAP_GENERATED / ONSET_CANDIDATES_MAPPED / HUMAN_AUDITORY_LISTENING_NOT_PERFORMED

## 1. 用户反馈与执行纠正

用户指出原速复核素材已位于其授权的Mac Remote目录，助手不应再要求用户重复查找或上传。

核实：
- 文件确实位于本地授权研究目录；
- 通过Remote Desktop Commander检查文件元数据、ffprobe、SHA-256及逐帧解码；
- 本轮继续直接在Mac本地完成音频信号处理；
- 未要求用户重新查找、上传或复制素材。

Remote文件系统工具可以读取授权路径、执行FFmpeg/本地Python处理、读取图像和文本输出，但不能把远端MP4/WAV作为当前聊天的原生音视频输入流。读取MP4时工具明确返回“Cannot read binary file as text”。因此本轮不声称模型已经直接听过音频；人工听觉语义判断仍未完成。

## 2. 额外ASR交叉验证

除先前Whisper medium两次外，本轮调用本机缓存的faster-whisper small：
- faster-whisper 1.2.1 / CTranslate2 4.7.1；
- CPU、int8；
- language=en；
- beam_size=5；
- vad_filter=False；
- no_speech_threshold=0.3；
- condition_on_previous_text=False；
- duration=16.9166875秒；
- language probability=1.0；
- 输出0个segments。

与Whisper medium默认阈值、Whisper medium降低no-speech阈值0.3的两次结果一致：均未识别出语音片段。

证据状态：VERIFIED（仅代表三次自动识别输出为空）。这不等于证明不存在呼吸、短促人声、不可辨识对白或非语言发声；不得把它表述为绝对无对白。

本机Qwen2-Audio 7B模型缓存检查：
- Hugging Face缓存中存在mlx-community Qwen2-Audio 7B 4-bit目录；
- 权重仍是未完成下载文件；
- 当前Python环境未安装mlx或mlx_audio；
- 本轮未继续下载数GB权重，也未擅自安装软件。

## 3. 声学信号图与事件候选

新增频谱图：
S074_AUDIO_SPECTROGRAM_RMS_ONSETS.png
- 48kHz WAV转单声道downmix用于频谱展示；
- 96-bin Mel频谱，35Hz–18kHz；
- 约10ms RMS包络；
- onset strength时间序列。

SHA-256：
6d856b3642a7467890fa2b8775192073bda169388ceaadaaf85ae9bbb8c18efa

新增候选事件CSV：
S074_AUDIO_ONSET_EVENT_CANDIDATES.csv
- 25个算法onset峰；
- 同时列出片段内时间、原片绝对时间、时间码、onset强度、局部RMS；
- SHA-256：4ce2ec9da617c39166ff758b686610381a5d61548047e93c801211981a3d7cc1

候选峰集中区域：
- 片段内1.69–3.47秒，对应原片07:26.565–07:28.345；
- 4.15–5.06秒，对应07:29.025–07:29.935；
- 单点8.05秒，对应07:32.925；
- 单点9.70秒，对应07:34.575；
- 15.51、16.27、16.77秒，对应07:40.385、07:41.145、07:41.645。

这些是算法检测到的信号起音候选，不代表已确认的机械声、动作声、音乐鼓点或剪辑点。必须结合原声人工听审才能给声音事件命名。

### 3.1 电平变化

每秒RMS（downmix）：
- 0–1s：约-16.26dBFS；
- 1–2s：-11.37dBFS；
- 2–3s：-10.47dBFS；
- 3–4s：-11.96dBFS；
- 4–5s：-17.60dBFS；
- 5–10s：约-16.9至-17.8dBFS；
- 10–13s：从-16.47逐步升至-10.68dBFS；
- 14–16.9s：约-8.04至-6.99dBFS。

说明该段音频不是平坦恒定电平：前段较活跃，约4.5秒后整体降低，后段逐步增强。这里只描述信号电平，不把它解释为音乐渐强或某种情绪设计。

### 3.2 声道关系

100ms窗口统计：
- 全段stereo correlation中位数约0.934；
- 首秒约0.488；
- 第二秒约0.947；
- 第四秒约0.662；
- 6秒之后多数窗口约0.9以上。

这提示早段左右声道差异比中后段更明显，但不直接等于具体声源方位、移动方向或混音设计。

新增声道包络CSV：
S074_AUDIO_CHANNEL_ENVELOPE_100MS.csv
（每100ms左右声道RMS及相关系数）。

## 4. 当前可作出的结论

VERIFIED：
- S074本地复核视频及WAV可在授权Mac目录访问；
- Whisper medium两种参数设置均为0语音segment；
- faster-whisper small独立复核亦为0语音segment；
- 频谱图、RMS包络、onset候选和声道相关性数据已生成；
- 本地原速视频及原始WAV未被修改。

OBSERVED_ONCE：
- 片段前段存在多组明显信号瞬态；
- 中段总体电平降低；
- 后段RMS持续增强；
- 早段左右声道相关性明显低于中后段。

UNVERIFIED / PENDING：
- 是否有呼吸、短促人声、非语言发声；
- 各onset候选究竟属于机械声、动作声、环境声、音乐瞬态或其他声音；
- 声音是否与机械装置运动、人物反应或剪辑点同步；
- 声音层数、空间方位、混响及混音意图；
- 对整段的主观听觉体验。

## 5. 下一步

1. 保留原速MP4、原始48kHz WAV和全部本地分析结果。
2. 继续从本地文件做可验证的画面/时间轴/信号分析；不要求用户重复上传已有素材。
3. 如需最终声音语义确认，必须获得真正的音频听觉输入或可用的完整音频理解模型；当前不把频谱图和ASR空结果冒充人工听审。
4. 将onset候选时间与画面动作对齐，形成待听审索引，不直接宣称声画同步关系。
5. 保持S077 UNRESOLVED、Shot Register V0.3 PROVISIONAL_NOT_FROZEN、Method V0.2 PROPOSED_NOT_FROZEN。
