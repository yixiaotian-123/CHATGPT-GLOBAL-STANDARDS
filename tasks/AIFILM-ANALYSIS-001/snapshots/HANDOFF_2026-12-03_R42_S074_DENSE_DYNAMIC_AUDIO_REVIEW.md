# HANDOFF R42｜Pass15 S074连续动态与声音信号复核

- Task ID: AIFILM-ANALYSIS-001
- 所属ChatGPT Project: AI影视专业 Skill 体系建设
- 任务名称: AI影视专业拉片与创作研究系统
- 原对话标题: AI影视专业拉片与创作研究系统2
- 日期: 2026-12-03（Asia/Singapore）
- 状态: REMOTE_DOWNLOADS_ACCESS_VERIFIED / PASS15B_S074_DENSE_DYNAMIC_REVIEW_V0.1_RECORDED / S074_406_FRAMES_DECODED / S074_EARLY_BACKGROUND_IMAGE_DRIFT_MEASURED / S074_CAMERA_MOVE_TYPE_UNRESOLVED / S074_WHISPER_MEDIUM_NO_SPEECH_SEGMENTS / S074_HUMAN_AUDIO_LISTENING_PENDING / S074_REVIEW_MP4_EXTRACTED_VERIFIED / S077_WHIP_PAN_UNRESOLVED / SHOT_REGISTER_V0.3_PROVISIONAL_NOT_FROZEN / METHOD_V0.2_NOT_FROZEN / IMPLEMENTATION_NOT_STARTED

## 1. Task身份与范围

沿用Task ID AIFILM-ANALYSIS-001，所属ChatGPT Project为《AI影视专业 Skill 体系建设》，原对话标题“AI影视专业拉片与创作研究系统2”。

任务目标：基于真实影视画面、声音、台词和时间轴，建立专业、可复核、可重复执行的拉片方法与证据数据库，覆盖叙事、导演、表演、摄影、灯光、美术、服化道、动作/空间连续性、剪辑、声音及综合视听关系。

本Task独立于AIFILM-SKILL-001主Skill建设任务。R37历史元数据错误保留，以Task README、R38、R39、R40、R41及本R42为准。

## 2. 历史主线

- Pass10方法提炼R0.1完成；Pass11–14跨作品研究完成相应阶段。
- 方法V0.2仍为PROPOSED_NOT_FROZEN。
- Pass15第三部复杂剧情基准片为Tears of Steel (2012)。
- Pass15A工作区间[3669,14112)，10,443帧，24fps。
- 多阈值候选事件232个已审查；V0.3临时Shot Register为107段、106个HARD_CUT，仍为PROVISIONAL。
- 全Sequence 24fps接触表105页已OBSERVED_ONCE；不等于每个镜头均完成第二层分析。
- S077隐藏剪辑状态仍UNRESOLVED；当前更支持连续whip-pan，但不能排除剪辑藏于运动模糊中。不得把frame11269登记为硬切，不拆分S077。
- S077摄影与空间调度V0.1初步分析已记录。
- S074第二层研究已完成稀疏关键帧试点，并进一步完成本R42记录的连续动态/背景运动/声音信号补充。
- 声音人工听审仍未完成；正式Shot Register未冻结；软件实现未启动。

## 3. Mac Remote与原片身份

用户于2026-12-03明确授权访问Pass15本地研究目录。Mac Remote allowedDirectories已加入：
/Users/jitaji/Downloads/AIFILM-ANALYSIS-001/Pass15_Tears_of_Steel

配置已回读，目录实际读取成功。仅开放该研究目录，不开放整个Downloads。

原片：
~/Downloads/AIFILM-ANALYSIS-001/Pass15_Tears_of_Steel/tears_of_steel_720p.mov

- SHA-256：efa9062d9cdb7a338e40ad530dfdf234806743f29ae6a1a136b97ece4e588e8f，与SOURCE_MANIFEST.md一致。
- H.264，1280×534，24fps。
- 视频时长734.166667秒，17,620帧。
- 原片及原声未修改。

## 4. S074连续动态复核

S074临时区间：
- [10677,11083)，end-exclusive；
- 07:24.875–07:41.792；
- 406帧，16.916667秒，24fps。

本轮使用OpenCV从原片完整解码406帧，解码数与预期一致；每4帧抽一帧，形成102张、约6fps样本及9页接触表。注意：这不等同于406帧全部由模型人工逐帧阅读，也不等同于原速观看。

### 4.1 机械装置与人物动作

OBSERVED_ONCE：
1. 07:24.875，白色机械装置局部从画面下方偏右进入。
2. 07:25.208–07:26.208，装置向上进入人物面部前方，逐渐转移到左侧前景，多次遮挡面部。
3. 07:26.875–07:37.208，装置主要位于画面左侧前景，人物眼神、头部方向和面部朝向持续变化。
4. 07:37.875–07:40.708，装置再次横跨人物面部前方，逐步占据画面中央和右侧前景。
5. 07:40.875–07:41.708，装置位于右侧前景，主角呈左侧面/侧前方视角，后景第二人物可见。

不确定装置是自主运动、由人物操控，还是随人物移动共同形成上述路径；不推断其真实三维轨迹、旋转轴或动力来源，统一称为“白色机械装置”。

主角的眼神和头部方向随装置位置变化，由较明显的三分之四角度逐步转为更侧面的构图。约07:32.042（frame10849），一位戴眼镜、留胡须的男性进入后景，之后在装置及主角后方保持可见。

### 4.2 背景运动与摄影机判断

为了避免将机械装置的前景运动误判为摄影机运动，本轮从原片首帧的右侧背景区域初始化KLT特征，而非直接把全画面最大运动簇当作相机运动。

背景跟踪ROI：原始图像约x=700–1280、y=0–420；初始290个背景特征点。逐帧KLT跟踪并用前后向一致性与RANSAC仿射模型筛选。

测量结果：
- 有效跟踪从frame10677至frame10837，约6.67秒；
- 159个有效逐帧运动区间；
- 背景特征中位数图像位移约dx +4.67 px/frame、dy +1.00 px/frame；
- 仿射旋转中位数约-0.021°/frame；
- 按逐帧平移累加，背景特征场约向画面右侧移动858px、向下移动99px。

判断：
- 早段约6.6秒背景稳定特征持续向右漂移，支持摄影机视点/构图发生明显变化；“全段完全固定机位”不成立。
- 若仅按纯旋转模型解释，背景向右漂移与向左摇摄方向相符；但pan、物理横向tracking、arc及主体与摄影机相对运动尚未分离，不冻结具体运镜类型。
- 背景跟踪点到frame10837后大量离开画面或被遮挡，无法可靠测量后半段。
- 后段全画面KLT/RANSAC会被机械装置高对比结构吸引；例如frame11057→11061的内点主要集中在机械装置本身，不能作为摄影机运动证据。
- 因此：早段视点变化有背景特征测量支持；后段摄影机运动类型仍UNVERIFIED。

## 5. S074声音信号检查

原片音轨：
- MP3，44.1kHz，stereo，约192kbps；
- 原音轨时长734.093061秒，视频734.166667秒。

本轮提取S074精确区间：
- WAV：48kHz、stereo、24-bit PCM、16.916667秒、812,000 samples；
- MP3试听副本：128kbps；
- 未修改原片或原始音轨。

Whisper medium（English，Apple MPS）转写：
- 默认no-speech阈值：0个segment，空文本；
- no-speech阈值0.3、temperature 0复核：仍为0个segment，空文本。
这只表示模型未识别出可转写语音，不证明完全没有对白、气声或短促人声。

FFmpeg音频信号检查：
- -45dB、持续0.10秒silencedetect条件下未检出静音区间；
- 整段RMS约-11.62dBFS；
- 峰值约-0.31dBFS；
- 0.5秒窗口RMS约-19.7至-6.83dBFS。

这些指标证明音频持续有信号，不足以判断其中是音乐、机械音效、环境声或对白。未完成人工听审，不记录未经听到的声音类别、对白、声音进入/退出点、声画同步或混音意图。

## 6. 原速复核素材

本轮生成原速复核MP4：
~/Downloads/AIFILM-ANALYSIS-001/Pass15_Tears_of_Steel/Pass15B_SECOND_LAYER/S074_DYNAMIC_AUDIO_REVIEW_V0.1/S074_original_speed_review.mp4

核验：
- H.264，1280×534，24fps，406 frames，16.916667秒；
- AAC，48kHz stereo，约160kbps；
- 大小5,538,367 bytes；
- SHA-256：6691f551c5fdf8331bb0b92e12900ddc1fb97619cf5f06be57ca9b5560e73b19。

音频单独试听文件：
S074_audio_for_listening.mp3
- 大小约265KB；
- SHA-256：e8e44875aa562aca4a329de7a9d74aec7a30bd9b8b5d4997f7946fe2e213b9cb。

原始精度WAV：
S074_original_audio_48k_stereo.wav
SHA-256：a3295d0bd5812637030ac3a933bdd7d6278994413c3d00e865cd1cdc3ef9ea56。

9页连续接触表：
S074_DENSE_CONTACT_01.jpg–S074_DENSE_CONTACT_09.jpg；102张约6fps样本。

背景运动CSV：
S074_RIGHT_BACKGROUND_SEEDED_KLT.csv
SHA-256：71b13f6cb78f292e844f3e0a02319aee28a415cf4f345d83d4e00a1ccd5d487e。

音频特征CSV：
S074_AUDIO_FEATURES_500MS.csv
SHA-256：3133467b8694de4bfa74975ffd68c66b3ef3bd11bd557da82a536c12423d043f。

本地34项派生文件SHA-256总清单：
S074_DYNAMIC_AUDIO_SHA256_MANIFEST.txt
SHA-256：649ceadb64ff9d285489c854311af28a667c5c90ec9e74d3c932c6427513e154。

全部派生媒体帧、复核视频和音频保留在Mac本地，不上传GitHub。原片、原声、历史接触表、Manifest、候选队列和Shot Register均未修改。

## 7. GitHub记录与回读

仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
分支：feat/aifilm-analysis-001-bootstrap-2026-11-27

本轮动态/音频补充Note：
tasks/AIFILM-ANALYSIS-001/notes/2026-12-03_PASS15B_S074_DENSE_DYNAMIC_AUDIO_REVIEW_V0.1.md
- Commit：08ac5297f82ce7afe9ea0f382113afeaa52a1372
- Blob：5bfa50021a6cefa336f796b6ee7534a2e1859acb
- 写后回读已确认Task ID、406帧、背景运动测量、相机类型未决、Whisper结果、人工听审待完成、MP4 SHA及下一步均存在。

Task README更新：
- Commit：285e19ba28d6aa6f47e692c608a2ef38ca220007
- Blob：50b1cc00da1c51a9f3fe4baa69e0f1dc65c088df
- 回读确认新Note链接、S074动态复核状态、背景漂移测量、运镜类型未决、Whisper无语音segment、人工听审待完成、MP4已提取验证；S077仍未决、V0.3仍未冻结。

R42创建前分支HEAD：285e19ba28d6aa6f47e692c608a2ef38ca220007。

main上的PROJECT_REGISTRY.md与registry.json仍未登记AIFILM-ANALYSIS-001。本任务继续保持独立feature分支；未创建PR、未合并main、未修改其他Task。

## 8. 当前证据状态

| 项目 | 状态 |
|---|---|
| 原片SHA与SOURCE_MANIFEST一致 | VERIFIED |
| 406帧解码 | VERIFIED |
| 102张6fps样本与9页接触表 | VERIFIED |
| 装置屏幕空间路径与人物响应 | OBSERVED_ONCE |
| 后景第二人物约07:32进入 | OBSERVED_ONCE |
| 早段背景特征向右漂移 | VERIFIED（算法测量输出） |
| 早段摄影机视点变化 | INFERRED |
| 摄影机具体类型 | UNVERIFIED |
| 后段摄影机运动 | UNVERIFIED |
| Whisper medium未识别语音segment | VERIFIED（模型输出） |
| 音频持续有信号、无阈值静音区间 | VERIFIED |
| 人工声音听审、对白、音效和音乐判断 | PENDING |
| S077隐藏剪辑 | UNRESOLVED |
| Shot Register V0.3 | PROVISIONAL_NOT_FROZEN |
| 方法V0.2 | PROPOSED_NOT_FROZEN |
| 软件实现 | NOT_STARTED |

## 9. 保护要求

- 保留原片、原声、S077复核片段、所有原始帧图、接触表、Manifest、候选队列、V0.1/V0.2/V0.3 Shot Register及历史交接。
- 不上传原片、演员影像或原声音乐到GitHub。
- 不修改原始媒体、历史审计文件或Shot Register。
- 不清理或切换本地Git镜像，不合并main。
- 不把6fps接触表或光流测量当作完整原速人工验收。
- 不把Whisper空转写当作“绝对无对白”。
- 遵守SOURCE_MANIFEST中的CC BY 3.0署名与使用边界。

## 10. 下一步

1. 用户将S074原速复核MP4上传到当前ChatGPT对话，完成原声和原速动态人工语境复核。当前Mac Remote可以提取文件，但不能直接把远端本地音频送入本聊天的听觉输入。
2. 人工听审重点：短对白/呼吸/反应声、机械装置运动声、环境声、音乐层及其进入/退出点，并记录精确时间码。
3. 结合原速片段区分早段pan、横向tracking、arc及主体运动；后段不采用被机械装置污染的全画面光流推断摄影机运动。
4. S074完成后再选择下一条第二层样本，不重复第一层边界审计。
5. 保留S077 UNRESOLVED；不新增frame11269硬切，不拆分S077。
6. Shot Register V0.3继续临时，不冻结、不生成V0.4；方法V0.2继续保持候选。
