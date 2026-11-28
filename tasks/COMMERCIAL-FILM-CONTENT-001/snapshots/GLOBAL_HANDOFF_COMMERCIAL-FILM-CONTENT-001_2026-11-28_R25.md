# GLOBAL_HANDOFF — COMMERCIAL-FILM-CONTENT-001 — R25

- 日期：2026-11-28
- Task ID：COMMERCIAL-FILM-CONTENT-001（REGISTERED）
- 所属Project：商业产品短剧创作方法研究与实战
- 规范仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS / main
- 继承：R24 / Stage29
- 最新阶段：Stage30｜P1_LOCAL_MULTIMODAL_ALTERNATIVE_REVIEW
- 状态：R2_SKILL_UPGRADE_ACTIVE / SOURCE_IDENTITY_VERIFIED / LOCAL_FULL_DURATION_VLM_REVIEW_COMPLETED_209_FRAMES_2FPS / ASR_31_SEGMENTS_AVAILABLE / STRICT_P1_CONTINUOUS_NOT_PASSED / MAC_VOICE_AUDIO_LISTEN_PENDING / PRODUCT_LABEL_HIGHRES_VERIFICATION_PENDING / P2_P3_P4_P5_P6_PENDING / RUNTIME_NOT_VALIDATED / PRODUCT_TEST_PAUSED

## 1. 当前主线

用户反馈手机播放不便，改用Mac本机工具开展替代审阅，不再要求手机播放。原始视频身份与SHA已验证。

## 2. Mac环境与原片

- 原片路径：`/Users/jitaji/Downloads/stodownload.mp4`
- SHA-256：f4aa837e777e80ff0a7ab25358e67c124c098999670c43f9bd595f494d430635
- 时长104.441905秒；720×1280；24fps；H.264；AAC 44.1kHz双声道。
- Mac Remote在线；Ollama 0.40.18；本地qwen3-vl:4b-instruct与qwen3-vl:8b-instruct存在；FFmpeg、Whisper存在。
- ChatGPT.app已安装，macOS默认输入设备为内置麦克风。

## 3. 已完成的本机替代分析

- 209帧、2fps、360×640；27批本地Qwen3-VL 4B分析全部完成，耗时625.7秒。
- 视觉报告：`/tmp/p1_qwen_full_review/visual_review_2fps.md`。
- Whisper本地中文转写31段，词级时间戳材料：`/tmp/aifilm_analysis_asr_word/stodownload.json`；整理报告：`/tmp/p1_qwen_full_review/audio_transcript.md`。
- 8帧/4秒批次验证成功。
- 初步观察覆盖开场烧烤、人物相遇、家庭劳累/洗脸/镜子、金色软管、挤膏和面部使用、顾客评价、夫妻对白、结尾产品展示。详细时间线和证据限制见Stage30与note。

## 4. 关键限制

本机Ollama调用使用带时间码的有序图片数组，不是原生MP4视频输入或连续播放。Qwen输出只能标INFERRED；包装文字、人物关系、动作连续性及镜头边界待原尺寸核验。Whisper只提供语音转写，不能代替实际声音听审。严格P1仍NOT PASSED，不能将209帧抽样冒充连续观看。

Mac ChatGPT桌面App和内置麦克风可作为声音审听替代：用户在Mac同一聊天启动Voice Live，QuickTime通过扬声器播放原片，麦克风接收声音；此路径尚未测试，Live不提供视频/屏幕共享。

## 5. 下一步

1. 优先让用户在Mac ChatGPT桌面App同一聊天用Voice Live听审QuickTime外放原片；记录对白、语气、音乐、环境声、音效及说话人。
2. 对产品管身品牌名和关键使用动作做原尺寸/高分辨率核验；模型目前识别SHUIMI/SHUMEI及中文名不一致。
3. 将VLM结果与原始42关键帧、36镜头工作簿、Whisper时间线交叉核对。
4. 保持严格P1未通过，未经用户批准不更改R2质量门。P1通过后才进入P2正式Sequence/Scene地图。
5. R2不安装/启用，不替换V0.1；新产品/跨品类测试继续暂停。

## 6. 保护

保留R24、Stage29、全部历史快照、原始视频、V0.1、R1、R0.2.1、R2 18份源文件、legacy branch和Project Sources。未安装新软件/依赖，未上传第三方云，未修改原始视频。