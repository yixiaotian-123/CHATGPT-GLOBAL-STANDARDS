# P1本机Qwen3-VL与Whisper替代审阅 R0.1

- 日期：2026-11-28
- Task ID：COMMERCIAL-FILM-CONTENT-001
- 继承：R24 / Stage29
- 状态：LOCAL_FULL_DURATION_VLM_REVIEW_COMPLETED / ASR_TIME_CODED_31_SEGMENTS_AVAILABLE / STRICT_P1_CONTINUOUS_NOT_PASSED / MAC_VOICE_AUDIO_LISTEN_PENDING / PRODUCT_LABEL_HIGHRES_VERIFICATION_PENDING

## 1. 用户需求

用户反馈手机播放不方便，要求寻找替代方案。目标是不依赖手机播放，优先使用已授权Mac本机工具，不安装新软件、不上传第三方云、不修改原始视频。

## 2. Mac本机环境核验

- Mac Remote设备在线；macOS。
- 原片：`/Users/jitaji/Downloads/stodownload.mp4`
- SHA-256：`f4aa837e777e80ff0a7ab25358e67c124c098999670c43f9bd595f494d430635`
- 视频：104.441905秒，720×1280，24fps，H.264；音频AAC 44.1kHz双声道。
- 已有工具：FFmpeg/FFprobe、Ollama 0.40.18、Whisper。
- Ollama本地模型：qwen3-vl:4b-instruct、qwen3-vl:8b-instruct；8B模型显示vision能力。
- ChatGPT.app已安装；macOS默认输入设备为Apple内置麦克风。
- Python环境未发现torch、transformers、mlx、mlx_vlm、opencv、PIL等包；本轮没有安装依赖。

## 3. 本机视觉替代审阅执行

- 通过FFmpeg从完整104.44秒原片提取209帧，2fps，缩放360×640。
- 使用本地Ollama API将有序图像序列和显式时间码分成27批输入qwen3-vl:4b-instruct；每批最多8帧，num_ctx=16384。
- 全部27批完成，耗时625.7秒（约10分26秒）。
- 8帧/4秒序列试验耗时22.94秒，模型能描述连续样本中的动作变化、字幕及道具。
- 本机完整视觉报告：`/tmp/p1_qwen_full_review/visual_review_2fps.md`
- 帧缓存：`/tmp/p1_qwen_full_frames/`
- 处理进度：`/tmp/p1_qwen_full_review/progress.json`，完成209/209帧、27/27批。
- 重要限制：当前Ollama接口并未以原生MP4视频输入模型；本次是带时间码的图像序列。Qwen输出是模型观察/推断，存在误读、错认和过度补全风险，必须与原尺寸关键帧、ASR及人工审片交叉核验。它不等于人工连续播放，也不满足原R2严格P1的“连续完整观看”门槛。

## 4. 本机音轨材料

- 已有本地Whisper JSON：`/tmp/aifilm_analysis_asr_word/stodownload.json`
- 中文语音片段31段，带词级时间戳；本轮整理报告：`/tmp/p1_qwen_full_review/audio_transcript.md`
- ASR文本大意包含：烧烤店开场对话；多年未见与合影邀请；“这些年经历被家庭琐事耗尽”“不是不想美，是我真的没力气”；“这五年跟着我苦了你了”；网上推荐产品；“又乱花钱”；“这妆竟然一整天都没花”；“还是我老婆最漂亮”“废话”；结尾顾客点菜。
- 专名转写存在冲突（例如“淑梅/宿霜”），不可冻结；词级时间戳局部存在不合理持续时间，需人工复核。
- FFmpeg音频统计：mean_volume约-15.3dB，max_volume 0.0dB；silencedetect在-42dB/0.25秒阈值下未检出静音区间。此为信号统计，不等于声音质量或声音设计验收。
- Whisper不是实际听审；音乐、环境声、音效、语气、说话人归属仍待真实音频监听。

## 5. 视觉模型初步观察（全部为INFERRED，待交叉核验）

- 0–12秒：烧烤操作、人物对话与店内人物关系建立。
- 12–27秒：女性人物相遇、寒暄、合影邀请及拒绝，人物回到工作。
- 28–47秒：女性洗脸/处理家务/镜前状态；出现帘子、男性人物及餐具周转箱等场景信息。
- 48–60秒：小型金色/米色软管产品出现；手机与“网上好多人推荐这个”的对白相关联。
- 60–72秒：挤出膏体、手指取用、面部涂抹及手持镜子；伴侣参与观察/协助的可能性需核验。
- 76–83秒：店内顾客互动；ASR识别“老板今天气色真好呀”“谢谢，找位置随便坐啊”。
- 84–95秒：烧烤操作与女性照镜子交替；字幕/对白提及“这妆竟然一整天都没花”“还是我老婆最漂亮”“废话”。
- 96–104秒：女性面部近景后切产品独立展示；背景较暗，产品置于木质表面。
- 产品管身文字由4B模型识别结果不一致（SHUIMI/SHUMEI；“小树美/小阴美”），品牌名及产品类别/功能未核实。不得把台词中的持妆评价当作已证实功效。

## 6. Mac端声音审听替代路径

- ChatGPT桌面App已在Mac安装，默认输入设备为内置麦克风。
- 可在Mac同一聊天启动ChatGPT Voice Live，让QuickTime通过Mac扬声器播放原片，内置麦克风接收原声；Voice模式只负责音频监听，不提供本轮所需的实时屏幕/视频流。
- 该路径尚未实际测试。若用户执行，需从头到尾播放，不跳过，并让Voice输出按时间顺序的对白、说话人、语气、音乐、环境声和音效观察；回到文本聊天后核对。
- 若Live Voice未能可靠听到扬声器声音，则保留Whisper文本为辅助，人工听审状态仍为PENDING。

## 7. 阶段判定

- SOURCE_IDENTITY：VERIFIED。
- LOCAL_VLM_VISUAL_PASS：VERIFIED（209/209帧、27/27批完成）；内容结论仍为INFERRED，不能等同原片事实。
- LOCAL_ASR：VERIFIED（31段时间码材料可读）；转写准确性及说话人归属UNVERIFIED。
- ORIGINAL_AUDIO_MANUAL_LISTEN：PENDING。
- STRICT_P1_CONTINUOUS_VIEW：NOT PASSED。
- P2正式Sequence/Scene地图：仍未开始；P3/P4/P5/P6按R2质量门待执行。
- 不安装/启用R2，不替换V0.1；新产品/跨品类测试继续暂停。

## 8. 外部技术依据

- Ollama Qwen3-VL模型页：`https://ollama.com/library/qwen3-vl`
- Qwen官方视频输入示例：`https://github.com/QwenLM/Qwen3-VL`
- Ollama视频输入限制讨论：`https://github.com/ollama/ollama/issues/18151`
- Qwen官方实现可通过video输入结构处理本地视频/帧序列；本机现有Ollama API本轮采用images数组，不宣称原生视频输入。

## 9. 下一步

1. 用户无需手机；优先在Mac ChatGPT桌面App同一聊天启动Voice Live，QuickTime外放原片，完成真实音轨听审（尚未验证）。
2. 对产品管身和关键产品使用动作进行原尺寸/高分辨率定向复核。
3. 将Qwen模型输出与原始42关键帧、既有36镜头工作簿、ASR时间线交叉核对，纠正模型误读。
4. 保持严格P1未通过状态；只有用户批准调整验收口径或真正连续观看/原生视频审阅通过后，才进入正式P2。

## 10. 保护

原始视频及SHA不变；不安装依赖、不修改Ollama模型、不上传第三方云；不修改R2源文件、V0.1、Project Sources、其他Task或legacy分支。