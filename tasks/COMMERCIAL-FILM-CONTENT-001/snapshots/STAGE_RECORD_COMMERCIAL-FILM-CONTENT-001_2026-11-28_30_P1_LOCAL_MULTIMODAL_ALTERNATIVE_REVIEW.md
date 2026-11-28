# STAGE RECORD｜COMMERCIAL-FILM-CONTENT-001｜Stage 30 — P1 Local Multimodal Alternative Review

- 日期：2026-11-28
- Task ID：COMMERCIAL-FILM-CONTENT-001
- 所属Project：商业产品短剧创作方法研究与实战
- 阶段：30｜P1_LOCAL_MULTIMODAL_ALTERNATIVE_REVIEW
- 状态：LOCAL_FULL_DURATION_VLM_REVIEW_COMPLETED / ASR_TIME_CODED_31_SEGMENTS_AVAILABLE / STRICT_P1_CONTINUOUS_NOT_PASSED / MAC_VOICE_AUDIO_LISTEN_PENDING / PRODUCT_LABEL_HIGHRES_VERIFICATION_PENDING

## 1. 用户问题与方案

用户表示手机播放不便，要求替代方法。经Mac本机能力盘点，采用现有Ollama本地Qwen3-VL 4B + FFmpeg + Whisper；不安装软件、不上传第三方云、不修改原片。另确认Mac已安装ChatGPT桌面App且有内置麦克风，可用Voice Live作为后续音轨监听候选路径（尚未测试）。

## 2. 实际执行证据

- 原片：`/Users/jitaji/Downloads/stodownload.mp4`；SHA-256与上传原片一致：f4aa837e777e80ff0a7ab25358e67c124c098999670c43f9bd595f494d430635。
- 原片104.441905秒、720×1280、24fps、H.264、AAC 44.1kHz双声道。
- Mac本机有Ollama 0.40.18；qwen3-vl:4b-instruct及qwen3-vl:8b-instruct已存在；模型能力含vision。
- 从原片生成209帧、2fps、360×640；以时间码分27批，qwen3-vl:4b-instruct全部完成；总推理625.7秒。
- 完整视觉报告路径：`/tmp/p1_qwen_full_review/visual_review_2fps.md`。
- 本地Whisper JSON存在：`/tmp/aifilm_analysis_asr_word/stodownload.json`；中文31段，整理报告：`/tmp/p1_qwen_full_review/audio_transcript.md`。
- ChatGPT桌面App存在；macOS默认输入设备为Apple内置麦克风。

## 3. 方法边界

本次通过Ollama images数组输入带时间码的有序帧序列，不是原生MP4视频输入，也不是模型人工连续播放。Qwen描述为INFERRED，可能误读人物、动作、字幕和包装文字。Whisper只提供转写，不能代替实际听审。故此替代审阅可作为全片视觉覆盖和音轨文本证据，不自动满足R2严格P1连续观看门槛。

## 4. 初步观察与待核

模型初步识别：0–12秒烧烤开场；12–27秒人物相遇/合影邀请；28–47秒洗脸、家务、镜子、帘子与餐具周转；48–60秒金色软管、手机推荐与夫妻对白；60–72秒挤膏、面部涂抹、镜子；76–83秒顾客互动；84–95秒持妆评价与夫妻互动；100–104秒产品独立展示。
产品管身品牌文字识别不一致（SHUIMI/SHUMEI及中文名变体），高分辨率复核待做。人物关系、镜头切点、声音、产品具体品类/功能均未冻结。

## 5. 阶段结论与下一步

- SOURCE_IDENTITY：VERIFIED。
- LOCAL_VLM_VISUAL_PASS：209/209帧、27/27批完成；INFERRED内容待复核。
- LOCAL_ASR：31段时间码材料存在；人工听审PENDING。
- STRICT_P1_CONTINUOUS_VIEW：NOT PASSED。
- 推荐用户在Mac ChatGPT桌面App同一聊天启动Voice Live，QuickTime扬声器播放原片，内置麦克风收音，完成实际声音观察；路径尚未测试。
- 高分辨率复核产品包装和关键使用动作后，与既有42关键帧、36镜头工作簿及ASR核对。
- P2正式Sequence/Scene地图仍未开始；R2未安装/启用；新产品/跨品类测试暂停。

## 6. 保护

不安装Python依赖，不修改Ollama模型/配置，不上传第三方云，不改原片、V0.1、R2源文件、Project Sources、其他Task或legacy分支。