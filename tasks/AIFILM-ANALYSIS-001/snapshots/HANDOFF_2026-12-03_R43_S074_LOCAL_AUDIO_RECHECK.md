# HANDOFF R43｜S074本地文件复核与声学事件图增量

- Task ID: AIFILM-ANALYSIS-001
- 所属ChatGPT Project: AI影视专业 Skill 体系建设
- 原对话标题: AI影视专业拉片与创作研究系统2
- 日期: 2026-12-03（Asia/Singapore）
- 继承快照: R42｜Pass15 S074连续动态与声音信号复核
- 状态: LOCAL_FILE_LOCATED_AND_HASH_VERIFIED / S074_406_FRAMES_DECODED / EARLY_BACKGROUND_IMAGE_DRIFT_MEASURED / WHISPER_MEDIUM_NO_SPEECH_SEGMENTS / FASTER_WHISPER_SMALL_NO_SPEECH_SEGMENTS / SPECTRAL_EVENT_MAP_RECORDED / HUMAN_AUDITORY_LISTENING_PENDING / CAMERA_MOVE_TYPE_UNRESOLVED / S077_WHIP_PAN_UNRESOLVED / SHOT_REGISTER_V0.3_PROVISIONAL_NOT_FROZEN / METHOD_V0.2_NOT_FROZEN / IMPLEMENTATION_NOT_STARTED

## 1. 接管与任务边界

沿用Task ID AIFILM-ANALYSIS-001；所属Project为《AI影视专业 Skill 体系建设》。继续承接R42，不重问已确认的研究目标，不切换到AIFILM-SKILL-001主Skill建设或其他影视项目。

本轮用户指出S074复核视频已位于授权Mac目录，助手不应要求用户重复查找或上传。该纠正已落实：后续优先直接使用Remote授权路径读取、提取、分析本地素材，不把已有素材的搬运工作交给用户。

## 2. 本地文件与能力边界

Mac Remote设备ID：
f77cc52e-76bf-4cff-8ffa-b9a7bb31d975

授权研究目录：
/Users/jitaji/Downloads/AIFILM-ANALYSIS-001/Pass15_Tears_of_Steel

S074复核MP4：
Pass15B_SECOND_LAYER/S074_DYNAMIC_AUDIO_REVIEW_V0.1/S074_original_speed_review.mp4

SHA-256：
6691f551c5fdf8331bb0b92e12900ddc1fb97619cf5f06be57ca9b5560e73b19

文件元数据：
- H.264，1280×534，24fps，406 frames，16.916667秒；
- AAC，48kHz stereo；
- 5,538,367 bytes。

原始音频WAV：
S074_original_audio_48k_stereo.wav
SHA-256：a3295d0bd5812637030ac3a933bdd7d6278994413c3d00e865cd1cdc3ef9ea56。

Remote可在Mac端使用FFmpeg、OpenCV、Python和本地模型处理文件，读取文本及图像结果；read_file不支持把MP4/WAV原样作为当前聊天的音视频输入。不得声称助手已直接人工听过本地原声。用户无需重新查找本地文件；只有在真正需要原生音频听觉输入且没有可用本地音频理解模型时，才说明这一限制，不要默认要求上传。

## 3. S074视觉动态与摄影机测量（继承R42）

- S074边界：[10677,11083)，end-exclusive；07:24.875–07:41.792；406帧。
- 原片完整解码406帧；每4帧抽样形成102张约6fps样本和9页接触表。
- 白色机械装置从下方进入，向人物面部前方上移，主要在左侧前景活动，后段再次横跨面部并移向中央/右侧；人物视线与头部方向随之变化。
- 约07:32.042（frame10849）第二位戴眼镜、留胡须的男性进入后景。
- 右侧背景种子KLT跟踪从frame10677至10837，约6.67秒、159个有效区间；背景特征中位图像位移约dx +4.67px/frame、dy +1.00px/frame，旋转中位数约-0.021°/frame；累计约向画面右侧858px、向下99px。
- 早段背景漂移支持摄影机视点/构图变化；具体pan、横向tracking、arc及主体运动尚未分离。后段全画面光流受机械装置污染，摄影机类型未决。

详细证据见R42及Note：
notes/2026-12-03_PASS15B_S074_DENSE_DYNAMIC_AUDIO_REVIEW_V0.1.md

## 4. 本轮本地音频复核增量

### 4.1 自动语音识别

三次ASR均未返回语音segment：
1. Whisper medium默认参数；
2. Whisper medium降低no-speech阈值至0.3；
3. faster-whisper small 1.2.1 / CTranslate2 4.7.1，CPU int8、English、beam_size=5、VAD关闭、no_speech_threshold=0.3。

第三次结果文件：
S074_faster_whisper_small_result.json
duration 16.9166875s，language=en，language probability=1.0，segments=0。

这只代表三次自动识别未输出语音，不能证明绝对无对白、呼吸或非语言发声。

### 4.2 声学图与事件候选

新增：
- S074_AUDIO_SPECTROGRAM_RMS_ONSETS.png
  - 96-bin Mel频谱，35Hz–18kHz；
  - RMS包络及onset strength。
  - SHA-256：6d856b3642a7467890fa2b8775192073bda169388ceaadaaf85ae9bbb8c18efa
- S074_AUDIO_ONSET_EVENT_CANDIDATES.csv
  - 25个算法起音候选；
  - 片段内时间、原片时间码、onset强度、RMS；
  - SHA-256：4ce2ec9da617c39166ff758b686610381a5d61548047e93c801211981a3d7cc1
- S074_AUDIO_CHANNEL_ENVELOPE_100MS.csv
  - 每100ms左右声道RMS与相关系数。
- S074_DYNAMIC_AUDIO_SHA256_MANIFEST_V2.txt
  - 39项本地派生文件SHA-256总清单；
  - SHA-256：25e4001fe2b1434753d14bd1da9a34efc516c69c5a59e7e06e716aae9ec68711

信号观察：
- 起音峰聚集在片段内1.69–3.47s（原片07:26.565–07:28.345）、4.15–5.06s（07:29.025–07:29.935），另有8.05s、9.70s及15.51s、16.27s、16.77s等候选峰。
- 每秒RMS约在片段前段-10至-12dBFS附近，中段4.5s后降至约-17dBFS，后段逐步增强，14–16.9s约-8至-7dBFS。
- 全段stereo correlation中位数约0.934；首秒约0.488、第四秒约0.662，6秒后多数窗口约0.9以上。

这些是声学信号特征，不能直接将onset命名为机械声、动作声、音乐鼓点或剪辑点；不能由电平变化推断音乐渐强或情绪意图。

### 4.3 本机模型缓存状态

- faster-whisper small可用并已完成一次独立复核。
- 本机缓存中有Qwen2-Audio 7B MLX目录，但权重仍为未完成下载文件；当前Python环境没有mlx / mlx_audio。
- 未继续下载数GB权重，未安装新软件。

### 4.4 当前限制

人工声音听审尚未执行。Remote工具能在Mac本地生成音频信号图、跑ASR和处理文件，但不能把远端MP4/WAV直接送入当前聊天原生听觉输入。不得把频谱图、自动识别空结果或算法起音候选冒充人工听审。

## 5. GitHub同步状态

仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
分支：feat/aifilm-analysis-001-bootstrap-2026-11-27

新增本地音频复核Note：
tasks/AIFILM-ANALYSIS-001/notes/2026-12-03_PASS15B_S074_LOCAL_AUDIO_RECHECK_AND_SPECTRAL_MAP.md
- Commit：e615ae86593906a2ffffb16ff88aff5ed3810a57
- Blob：80c5a3eb3547f9afcaa5aa99b609d19836012105
- 写后回读确认Task ID、Whisper small 0 segments、频谱图SHA、25个onset峰、人工听审未完成状态。

Task README更新：
- Commit：ea6c9897e7c3200498af379e7032afd7030753a4
- Blob：3536ea94b564807013be4f6482bffe1d6c832c4b
- 回读确认新Note链接与S074_FASTER_WHISPER_SMALL_NO_SPEECH_SEGMENTS、S074_SPECTRAL_EVENT_MAP_RECORDED、S074_HUMAN_AUDIO_LISTENING_PENDING状态。

所有原片、原声和衍生媒体仍留在Mac本地；没有上传GitHub。main未修改，没有PR或合并。

## 6. 下一步优先级

1. 继续使用本地原片、MP4和WAV，不要求用户重新查找或上传已有素材。
2. 把25个onset候选与机械装置、人物动作和镜头时间轴对齐，形成待人工听审索引；只记录时间对应关系，不直接断言声画同步。
3. 若能在当前授权环境中获得可用的音频理解模型，再执行声音语义复核；不擅自下载数GB模型或安装依赖。
4. 早段摄影机类型继续待证；后段不使用被机械装置污染的全画面光流推断。
5. S077仍UNRESOLVED；不新增frame11269硬切，不拆分S077。
6. Shot Register V0.3继续PROVISIONAL_NOT_FROZEN；Method V0.2继续PROPOSED_NOT_FROZEN；不启动软件实现。
