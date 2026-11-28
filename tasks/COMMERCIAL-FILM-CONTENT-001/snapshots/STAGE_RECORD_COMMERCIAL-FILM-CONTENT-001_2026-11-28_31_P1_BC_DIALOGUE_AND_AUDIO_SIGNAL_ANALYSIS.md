# STAGE RECORD｜COMMERCIAL-FILM-CONTENT-001｜Stage 31 — P1 B/C Dialogue Alignment and Audio Signal Analysis

- 日期：2026-11-28
- Task ID：COMMERCIAL-FILM-CONTENT-001
- 所属Project：商业产品短剧创作方法研究与实战
- 阶段：31｜P1_BC_DIALOGUE_AND_AUDIO_SIGNAL_ANALYSIS
- 状态：B_C_SIGNAL_MEASUREMENTS_VERIFIED / DIALOGUE_MASTER_PROVISIONAL / MUSIC_SFX_IDENTIFICATION_PENDING / MANUAL_AUDIO_LISTEN_PENDING / STRICT_P1_CONTINUOUS_NOT_PASSED

## 1. 任务承接
承接R25/Stage30。用户已在本聊天逐段提供全片对白，明确不以画面硬字幕作为声音依据；要求继续B/C段音轨研究。Mac Remote现已恢复Online，原片SHA再次核验一致。

## 2. 实际执行
原片104.441905秒，720×1280，24fps，H.264，AAC 44.1kHz双声道；SHA-256：f4aa837e777e80ff0a7ab25358e67c124c098999670c43f9bd595f494d430635。
使用FFmpeg 8.0.1提取B 40.0–55.9秒、C 60.5–76.8秒PCM 16-bit stereo 44.1kHz，完成EBU R128、astats、-45dB/0.2s静音阈值检测、0.5秒RMS/峰值/声道相关性计算、log Hann频谱和波形图。未安装新依赖。

## 3. B段结果
- I=-15.2 LUFS；LRA=8.3 LU；true peak显示0.0dBFS；整体RMS=-18.01dBFS。
- 0.5秒窗口L/R Pearson相关均值0.7981，中位数0.8483，范围0.1239–0.99764。
- 46.5–48.0秒出现显著瞬态，峰值约0至-0.1dBFS；该时段无Whisper对白。Qwen 44–47.5秒视觉观察推断有人处理蓝色餐具周转箱及碗具，声源只能列为待听审假设，不能直接判为器物声。
- 52.28–54.94秒“这五年，跟着我，苦了你了”，电平明显上升。
- -45dB/0.2s阈值未检出静音事件，不等于没有感知留白。

## 4. C段结果
- I=-16.3 LUFS；LRA=7.0 LU；true peak约0.0/-0.2dBFS；整体RMS=-19.13dBFS。
- 0.5秒窗口L/R Pearson相关均值0.3073，中位数0.2387，范围-0.39383–0.98431。L/R整体RMS接近不代表内容相同；负相关窗口不等于声像移动。
- 60.5–72.02秒没有ASR对白，但存在持续低电平信号；69.5–70.5秒附近约-31dBFS。
- 71.5–72.5秒RMS约-13.7/-13.6dBFS、峰值0.0dBFS，与“好看”72.02–73.30秒起点重叠；较可能主要是对白瞬态，但声源未听审。
- 76.20秒起“老板”对白，C窗口在76.8秒截断该词。

## 5. 对白主表
已将用户提供的16组对白与Whisper 31段粗时间码对应，详见note。用户文字为对白内容底稿，Whisper只提供粗定位。首句词级时间戳异常；“舒梅/淑梅”“素霜/宿霜”有差异；说话人身份和接话边界不确认。

## 6. 关键修正
- ASR未识别歌词不证明音乐为纯器乐。
- L/R RMS相近不证明左右声道相同；C段声道相关性较低且出现负值。
- True peak显示0.0dBFS不能证明削波；需检查波形平顶/连续满幅样本及母带来源。
- 频谱只能支持频率能量/瞬态观察，不能识别乐器、曲风、情绪或声源。

## 7. 阶段结论
- B/C技术信号测量：VERIFIED。
- 对白主表：SOURCE_REPORTED + ASR粗时间定位，PROVISIONAL。
- 音乐/环境声/音效识别与人物语气：UNVERIFIED，人工听审PENDING。
- P5声音研究：PARTIAL。
- 严格P1连续观看仍NOT PASSED；209帧抽样不替代连续观看。
- A/D音频测量、P3/P4/P6、Runtime验收仍待执行；R2不安装/启用，新产品测试暂停。

## 8. 保护与下一步
先完成A段0–13.5秒和D段95–104.44秒相同技术测量；再完成真实音频听审。将本地派生报告/图像/WAV复制到永久HQ Task目录并SHA回读，之后核对Mac AUTO-MIRROR拾取状态。不得修改原片、Whisper/Qwen源文件、V0.1、R2源文件、legacy branch、Project Sources、其他Task或未提交工作树。