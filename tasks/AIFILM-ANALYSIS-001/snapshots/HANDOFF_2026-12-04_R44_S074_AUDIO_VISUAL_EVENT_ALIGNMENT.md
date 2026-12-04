# HANDOFF R44｜S074 25个音频候选与画面逐点对齐

- Task ID: AIFILM-ANALYSIS-001
- 所属ChatGPT Project: AI影视专业 Skill 体系建设
- 任务名称: AI影视专业拉片与创作研究系统
- 原对话标题: AI影视专业拉片与创作研究系统2
- 日期: 2026-12-04（Asia/Singapore）
- 继承快照: R43｜S074本地文件复核与声学事件图增量
- 状态: S074_AUDIO_VIDEO_SYNC_VALIDATED / S074_25_ONSET_VISUAL_MAPPING_COMPLETE_OBSERVED_ONCE / S074_SECOND_PERSON_ENTRY_REAUDITED_F10847 / S074_SOUND_SOURCE_IDENTITY_UNVERIFIED / HUMAN_AUDIO_LISTENING_PENDING / CAMERA_MOVE_TYPE_UNRESOLVED / S077_WHIP_PAN_UNRESOLVED / SHOT_REGISTER_V0.3_PROVISIONAL_NOT_FROZEN / METHOD_V0.2_PROPOSED_NOT_FROZEN / IMPLEMENTATION_NOT_STARTED

## 1. 任务接管与边界

沿用Task ID AIFILM-ANALYSIS-001，继续承接R43，不重问已确认的任务目标，不切换至AIFILM-SKILL-001主Skill建设或其他影视制作任务。

本轮用户要求执行R43明确的下一步：将S074的25个声学onset候选与原片406帧逐点对齐，检查机械装置、人物反应、后景人物及构图变化。

本轮没有修改Shot Register冻结状态、Method版本、S077判断、原片或原始WAV；没有启动软件实现。

## 2. 本地素材与原始文件保护

Mac Remote设备ID：
f77cc52e-76bf-4cff-8ffa-b9a7bb31d975

授权研究目录：
/Users/jitaji/Downloads/AIFILM-ANALYSIS-001/Pass15_Tears_of_Steel

S074工作目录：
Pass15B_SECOND_LAYER/S074_DYNAMIC_AUDIO_REVIEW_V0.1

原片：
tears_of_steel_720p.mov
SHA-256：efa9062d9cdb7a338e40ad530dfdf234806743f29ae6a1a136b97ece4e588e8f

原速复核MP4：
S074_original_speed_review.mp4
SHA-256：6691f551c5fdf8331bb0b92e12900ddc1fb97619cf5f06be57ca9b5560e73b19

原始WAV：
S074_original_audio_48k_stereo.wav
SHA-256：a3295d0bd5812637030ac3a933bdd7d6278994413c3d00e865cd1cdc3ef9ea56

以上三项原始媒体SHA与R43记录一致。本轮只新增分析脚本、CSV、接触表、报告及清单，没有修改原片、复核MP4或WAV。

## 3. 音画同步验证

S074原片区间：[10677,11083)，end-exclusive；24fps，共406帧；起始时间444.875秒（07:24.875）。

VERIFIED：
- 复核MP4：24fps、406帧、16.916667秒；音视频流start_time均为0。
- WAV：48kHz stereo、16.916667秒。
- MP4 AAC解码音频与WAV交叉相关：lag=0 samples，correlation=0.995587。
- 原片音轨从444.875秒裁切出的5秒与WAV交叉相关：lag=1 sample（0.021ms），correlation=0.996266。
- 原片F10677与复核MP4 frame0：SSIM=0.990564、PSNR=47.78dB。
- 25个候选事件均映射至最近源帧；音频候选时刻与最近帧PTS偏差范围-18.3ms至+20.0ms。

映射关系：
source_time = 444.875 + local_audio_time
nearest_source_frame = 10677 + round(local_audio_time × 24)

这验证了本轮候选的时间轴对应，不验证声音来源或声画因果。

## 4. 25个候选与视觉动作对应

完整逐点表：
S074_AUDIO_VISUAL_EVENT_ALIGNMENT_V0.1.csv（25行）

宽幅接触表：
S074_AUDIO_VISUAL_EVENT_ALIGNMENT_WIDE_01.jpg 至 _05.jpg
每个事件前后约0.5秒共9帧，红框为最近源帧。

主要观察：
- E01/F10678：镜头起始边缘，白色装置部件从画面下缘/偏右进入。
- E02–E13/F10718–F10770：装置已进入左侧前景，主角视线持续跟随；属于连续装置—人物互动，不是13个独立动作。
- E07/E08局部KLT设备速度约4.22/4.17、人物头部约3.12/3.78 half-resolution px/frame。
- E11/E12设备约6.79/6.41、人物约5.95/5.68；这些是同一连续运动窗口内的局部峰值。
- E09附近相对稳定；E13表现为方向回调。
- E14/E15相对稳定；E16–E19重新定位，E19设备/人物约3.60/3.58。
- E20/F10825附近背景/构图运动也增强，不能将全部画面流动归因于装置自身。
- E21/F10870：第二位后景人物已清晰出现；该人物最迟F10847（07:31.958）已清晰可辨，E21晚约23帧（最近帧PTS约0.958秒），不是其入画起点。
- E22/F10910：第二人继续留在后景，主角仍与装置互动，没有唯一的新动作对应。
- E23–E25/F11049–F11079：画面进入更紧的近景，装置处于主角面部前方形成明显遮挡/贴近关系；E23/E24与可见运动重叠较强，E24/E25因KLT轨迹数下降，数值解释保守。

关键结论：
25个算法onset候选不是25个独立可见动作点。若干峰与装置/人物运动峰在时间上重叠，另一些峰位于同一连续动作内部或相对稳定时段。不得把每个onset逐一命名为机械动作、碰撞、打击或剪辑点。

## 5. 运动测量

新增设备KLT：
S074_KLT_DEVICE_SEEDED_F10718.csv
- 初始特征点436；
- 364个有效帧间区间，跟踪到F11082。

新增人物头部/面部KLT：
S074_KLT_FACE_SEEDED_F10718.csv
- 初始特征点250；
- 364个有效帧间区间，跟踪到F11082。

新增局部ROI光流：
S074_AUDIO_EVENT_LOCAL_VISUAL_FLOW_METRICS.csv

边界：
- KLT速度单位half-resolution px/frame，不是设备真实物理速度，也不是独立的摄影机运动估计。
- 后段inlier数量下降，E24/E25尤需保守。
- 固定ROI光流包含背景、设备和人物混合像素；第二位后景人物入画后background ROI不再是纯背景。
- 所有光流仅作局部画面运动强弱参考，不作声源判断。

## 6. 结论与未完成事项

VERIFIED：
- 25个声学候选已逐一映射到S074原片最近帧。
- MP4/WAV/原片音轨时间轴比对及首帧图像比较支持当前裁切同步关系。
- 25个候选的目标帧接触表、KLT设备/人物轨迹及ROI光流数据已生成。
- 原片、复核MP4、原始WAV未修改。

OBSERVED_ONCE：
- 若干候选峰与设备/人物区域运动峰时间重叠。
- 部分候选位于稳定段或同一连续动作内部。
- 第二位后景人物最迟F10847已清晰可辨。

UNVERIFIED：
- 所有候选峰的真实声音来源；
- 哪些峰是声音设计刻意与动作同步，哪些只是背景音乐/环境声变化；
- 声音事件空间方位、混响、声像移动及导演/声音设计意图。

人工听觉语义判断仍未完成。Whisper medium两种参数和faster-whisper small均未识别语音segment；这不等于绝对无对白、呼吸或非语言人声。

## 7. 本地文件与SHA

主要报告：
S074_AUDIO_VISUAL_EVENT_ALIGNMENT_V0.1.md
SHA-256：05ba83da975d9afa4847c1eea9127a689169bbef064302bc0b8097355acadae1

逐点CSV：
S074_AUDIO_VISUAL_EVENT_ALIGNMENT_V0.1.csv
SHA-256：e81181aeb8a3d25397f416aec0e7437287c46a569ef90f9e1673c16b8363cb6b

同步验证与帧映射：
S074_AUDIO_VIDEO_ALIGNMENT_VALIDATION_AND_EVENT_MAP.txt
SHA-256：f90ccfe790e97b27ce334e09ccbfaa524911bb7f2e8748153248b64a7b47f979

设备KLT：
S074_KLT_DEVICE_SEEDED_F10718.csv
SHA-256：f02ea7bb9d73c28f4f69b06a444db6142053deb65b404d1d46c5bbffb326ffa8

人物KLT：
S074_KLT_FACE_SEEDED_F10718.csv
SHA-256：e0534a417682fb28eee9ad44c17a12dbc51705364cedda2c0edfc11030384c34

ROI光流：
S074_AUDIO_EVENT_LOCAL_VISUAL_FLOW_METRICS.csv
SHA-256：64793c58f65d25115776a80c9b9563687675e137e8f0eff12618b925c6944fde

79项本地文件清单：
S074_DYNAMIC_AUDIO_SHA256_MANIFEST_V3.txt
SHA-256：f8abe66fd56f683bf7d22ddc596a5f4d891888b3ca05578b423fe89e702722ec

## 8. GitHub与版本

仓库：
yixiaotian-123/CHATGPT-GLOBAL-STANDARDS

任务工作分支：
feat/aifilm-analysis-001-bootstrap-2026-11-27

本轮Note写入：
- Commit：a229fd9ab3081b311f19f9d3d283563531a5f029
- Blob：eaf608e5b8f7d163b21a8289fe6925886724aa46

Task README索引更新：
- Commit：db1a98670bb41bd8d8f2498ca5210c149d57ea46
- Blob：c9d3cba85a78f31a8dbfa331e525dcf96ae4083d

当前已确认：Note写入成功，README已增加Note链接及S074音画同步/25点映射状态。快照创建后还需更新README最新快照指针并回读。

重要治理边界：
- 当前任务README和R43等资料存在于上述任务工作分支。
- 本轮读取main时，tasks/AIFILM-ANALYSIS-001/README.md返回404。
- 本轮没有修改main，没有创建PR或合并分支。
- 不得将任务工作分支同步描述为main已同步。
- PROJECT_REGISTRY.md及registry.json当前没有AIFILM-ANALYSIS-001登记项；本轮没有修改全局注册表，避免把S074分析任务扩展为未经授权的治理迁移。

## 9. 下一步优先级

1. 保留本轮25点视觉对齐结果，不为onset候选贴声音名称。
2. 若继续声音分析，优先解决真正的原声听觉语义输入；不重复ASR空结果测试，也不擅自下载数GB模型或安装新依赖。
3. S077仍UNRESOLVED；Shot Register V0.3仍PROVISIONAL_NOT_FROZEN；Method V0.2仍PROPOSED_NOT_FROZEN。
4. 不启动软件实现，不修改原片和原始WAV。

## 10. 新聊天接管指令

继续Task AIFILM-ANALYSIS-001。先读取任务工作分支README的最新R44指针、本快照及R44后续notes，再核验Mac本地S074工作目录与Git状态。不要要求用户重新查找或上传已经存在的原片/MP4/WAV。不要重复已完成的25点音画对齐和ASR空结果测试。下一主线是解决原声听觉语义判断的可用输入方式，并保持所有未冻结状态不变。
