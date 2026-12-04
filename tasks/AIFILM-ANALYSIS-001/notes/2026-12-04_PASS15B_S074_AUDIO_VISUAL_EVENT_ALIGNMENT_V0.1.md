# Pass15B｜S074 25个音频起音候选与原片画面逐点对齐 V0.1

- Task ID: AIFILM-ANALYSIS-001
- 所属Project: AI影视专业 Skill 体系建设
- 原对话标题: AI影视专业拉片与创作研究系统2
- 日期: 2026-12-04（Asia/Singapore）
- 状态: AUDIO_VIDEO_SYNC_VALIDATED / 25_ONSET_CANDIDATES_MAPPED_TO_SOURCE_FRAMES / TARGETED_VISUAL_REVIEW_OBSERVED_ONCE / OBJECT_FACE_KLT_TRACKS_GENERATED / SOUND_SOURCE_IDENTITY_UNVERIFIED / HUMAN_AUDIO_LISTENING_PENDING

## 1. 本轮目标

承接R43，执行已确定的下一步：把S074声学分析产生的25个algorithmic onset候选与原片406帧画面逐点对齐，检查机械装置运动、主角视线/头部变化、后景人物出现及构图变化。

本轮只验证时间对应和可见运动，不给声音命名，不将时间接近或运动相关性写成声音来源/因果关系。

## 2. 音画时间轴验证

VERIFIED：
- 原片S074区间：[10677,11083)，end-exclusive；24fps，共406帧，起始时间444.875秒（07:24.875）。
- 原速复核MP4：24fps、406帧、16.916667秒；视频与音频流start_time均为0。
- 原始WAV：48kHz stereo、16.916667秒。
- 从MP4解码的AAC与WAV交叉相关：最佳lag=0 samples，相关系数0.995587。
- 原片音轨从444.875秒裁切出的5秒与WAV交叉相关：最佳lag=1 sample（约0.021ms），相关系数0.996266。
- 原片frame10677与复核MP4 frame0图像比较：SSIM=0.990564，PSNR=47.78dB，支持片段首帧与源帧对应。
- 25个音频候选逐一映射到最近源帧；音频事件时刻与最近帧PTS偏差范围为-18.3ms至+20.0ms（audio time minus nearest frame time），属于24fps最近帧量化范围。

时间映射：
source_time = 444.875s + local_audio_time
nearest_source_frame = 10677 + round(local_audio_time × 24)

上述交叉相关和首帧比较支持当前音画裁切时间轴。它们不验证声音源身份、声音设计意图或声画因果。

## 3. 25个候选逐点视觉对齐

完整25行表已保存在本地：
S074_AUDIO_VISUAL_EVENT_ALIGNMENT_V0.1.csv

字段包括：
- 候选编号、音频片段内时间、原片绝对时间码；
- 最近源帧、最近帧时间码、audio-minus-frame偏差；
- onset strength、local RMS；
- 逐点视觉观察、视觉对应类别、视觉匹配置信度；
- 设备/人物KLT速度及inlier数量；
- 固定ROI光流指标；
- 声音来源身份仍标记UNVERIFIED。

宽幅接触表：
S074_AUDIO_VISUAL_EVENT_ALIGNMENT_WIDE_01.jpg 至 _05.jpg
- 共5页，覆盖25个候选；
- 每个候选显示中心帧前后约0.5秒的9帧；
- 红框标记最近帧。

### 3.1 E01｜07:24.905 / F10678

镜头起始边缘，白色装置部件从画面下缘/偏右进入，主角视线向下。事件靠近片段开头，前置上下文受S074裁切边界限制。

### 3.2 E02–E13｜07:26.565–07:28.745 / F10718–F10770

装置已进入左侧前景，主角视线持续跟随装置，构成连续的装置—人物互动段。

设备/人物KLT跟踪从F10718开始：
- 设备种子特征点436个；跟踪至F11082，共364个有效帧间区间。
- 人物头部/面部种子特征点250个；跟踪至F11082，共364个有效帧间区间。
- E07/F10734：设备速度约4.22、人物头部约3.12 half-resolution px/frame。
- E08/F10736：约4.17、3.78。
- E11/F10758：约6.79、5.95。
- E12/F10760：约6.41、5.68。
- E09附近相对稳定；E13表现为方向回调。

结论：E07/E08、E11/E12附近存在较明显的设备/人物区域运动，但E02–E13不是一组互相独立的13个可见动作点。部分onset峰位于同一连续动作内部或相对稳定时段。

### 3.3 E14–E20｜07:29.025–07:31.055 / F10777–F10825

E14/E15附近装置与人物区域相对稳定；E16–E19逐渐出现重新定位和更明显位移。E19/F10798设备/人物KLT速度约3.60/3.58 half-resolution px/frame。

E20/F10825附近背景/构图运动也增强。摄影机运动与主体运动尚未完全分离，不能把所有画面流动归因于装置自身。

### 3.4 E21–E22｜07:32.925、07:34.575 / F10870、F10910

重新抽查F10845、F10847、F10849、F10851、F10853、F10855、F10858：
- F10845可能已有被主角肩部遮挡的后景身影；
- 第二位后景人物最迟在F10847（07:31.958）已清晰可辨。
- E21发生在F10870（07:32.917），比首次清晰可辨晚约23帧（约0.958秒，以最近帧PTS计）。因此E21不是第二人入画起点，只是其已经在后景出现后的持续镜头。
- E22时第二人继续留在后景，主角仍与装置互动，没有唯一的新动作与该候选对应。

此项对R42曾记录的F10849作了更精细的目标帧复核：当前观察将首次清晰可辨位置前移到F10847；F10845只标记为可能出现部分遮挡身影。R42历史文件不覆盖。

### 3.5 E23–E25｜07:40.385–07:41.645 / F11049–F11079

画面进入更紧的近景，装置位于主角面部前方，形成明显遮挡/贴近关系，第二人在后景。
- E23设备/人脸KLT速度约3.97/4.09 half-resolution px/frame。
- E24约10.73/12.88，但inlier降至61/37。
- E25约3.40/3.52，人脸inlier进一步降至17。

后段视觉动作与候选峰在时间上高度重叠；但因近景遮挡和跟踪点下降，E24/E25数值仅作运动强度提示，不作精确物体轨迹结论。

## 4. 连续动作窗口结论

1. 25个算法onset候选并不对应25个独立可见动作。
2. E02–E13主要落在装置与人物持续互动窗口；E07/E08、E11/E12有较明显局部运动峰。
3. E14/E15相对稳定，E16–E19进入重新定位/运动窗口；E20混有背景/构图运动。
4. E21晚于后景人物首次清晰出现约23帧，不是其入画起点；E22缺乏唯一的新视觉动作。
5. E23–E25与后段装置跨入主角面部前景的近景动作高度重叠。

## 5. 测量方法与限制

- KLT设备跟踪从F10718低饱和高亮设备表面特征点开始；人物跟踪从同帧头部/面部区域开始。
- 速度单位为half-resolution px/frame，不是设备真实物理速度，也不是独立的摄影机运动估计。
- 后段KLT inlier数量下降，尤其E24/E25人脸跟踪减少。
- 固定ROI Farneback flow包含背景、装置或人物混合像素；后景第二人入画后，background ROI不再是纯背景。
- 指标用于定位局部画面运动强弱，不能确认声音源、声画因果或声音设计意图。

## 6. 当前结论与待验证项

VERIFIED：
- 25个声学候选已逐一映射到S074原片最近帧。
- MP4/WAV/原片音轨时间轴比对及首帧图像比较支持当前裁切同步关系。
- 目标帧接触表、KLT设备/人物轨迹和ROI光流数据已生成。
- 本地原片、原速MP4、原始WAV未修改。

OBSERVED_ONCE：
- 候选峰中有若干与设备/人物区域运动峰时间重叠。
- 多个候选落在连续动作内部或相对稳定时段。
- 第二位后景人物最迟F10847已清晰可辨。

UNVERIFIED：
- 所有候选峰的真实声音来源（机械伺服、触碰、环境、音乐、混音层或其他）；
- 哪些峰是声音设计刻意与动作同步，哪些只是背景音乐/环境声变化；
- 声音事件空间方位、混响、声像移动及导演/声音设计意图。

人工音频听审仍未完成；三次ASR空结果不等于绝对无对白或无非语言人声。

## 7. 本地输出及SHA-256

原始文件保持不变：
- S074_original_speed_review.mp4：6691f551c5fdf8331bb0b92e12900ddc1fb97619cf5f06be57ca9b5560e73b19
- S074_original_audio_48k_stereo.wav：a3295d0bd5812637030ac3a933bdd7d6278994413c3d00e865cd1cdc3ef9ea56
- tears_of_steel_720p.mov：efa9062d9cdb7a338e40ad530dfdf234806743f29ae6a1a136b97ece4e588e8f

本轮主要产物：
- S074_AUDIO_VISUAL_EVENT_ALIGNMENT_V0.1.md：05ba83da975d9afa4847c1eea9127a689169bbef064302bc0b8097355acadae1
- S074_AUDIO_VISUAL_EVENT_ALIGNMENT_V0.1.csv：e81181aeb8a3d25397f416aec0e7437287c46a569ef90f9e1673c16b8363cb6b
- S074_AUDIO_VIDEO_ALIGNMENT_VALIDATION_AND_EVENT_MAP.txt：f90ccfe790e97b27ce334e09ccbfaa524911bb7f2e8748153248b64a7b47f979
- S074_KLT_DEVICE_SEEDED_F10718.csv：f02ea7bb9d73c28f4f69b06a444db6142053deb65b404d1d46c5bbffb326ffa8
- S074_KLT_FACE_SEEDED_F10718.csv：e0534a417682fb28eee9ad44c17a12dbc51705364cedda2c0edfc11030384c34
- S074_AUDIO_EVENT_LOCAL_VISUAL_FLOW_METRICS.csv：64793c58f65d25115776a80c9b9563687675e137e8f0eff12618b925c6944fde
- S074_DYNAMIC_AUDIO_SHA256_MANIFEST_V3.txt：f8abe66fd56f683bf7d22ddc596a5f4d891888b3ca05578b423fe89e702722ec（79项文件）

## 8. 下一步

1. 保留本轮对齐表及证据，不给onset候选贴声音名称。
2. 若继续声音分析，优先解决真正的原声听觉语义输入；不重复ASR空结果测试，也不擅自下载数GB模型或安装新依赖。
3. S077仍UNRESOLVED；Shot Register V0.3仍PROVISIONAL_NOT_FROZEN；Method V0.2仍PROPOSED_NOT_FROZEN。
4. 不启动软件实现，不改动原片和原始WAV。

## 9. GitHub状态说明

- 本Note及后续交接写入现有任务工作分支：feat/aifilm-analysis-001-bootstrap-2026-11-27。
- 本轮不修改main，不创建PR，不合并分支。
- 当前仓库main分支读取tasks/AIFILM-ANALYSIS-001/README.md返回404；该Task资料目前位于上述任务工作分支。不得把任务分支写入描述成main已同步。
- 写入后必须对Note、交接快照及Task README逐一回读核验，再报告同步状态。
