# STAGE RECORD｜COMMERCIAL-FILM-CONTENT-001｜Stage 32 — P1 Full-Region Audio Signal Measurements and HQ Sync

- 日期：2026-11-28
- Task ID：COMMERCIAL-FILM-CONTENT-001
- 所属Project：商业产品短剧创作方法研究与实战
- 阶段：32｜P1_FULL_REGION_AUDIO_SIGNAL_MEASUREMENTS_AND_HQ_SYNC
- 状态：A_D_SIGNAL_MEASUREMENTS_VERIFIED / FOUR_REGION_TECHNICAL_COMPARISON_COMPLETE / HQ_ARTIFACT_COPY_SHA_VERIFIED / AUTO_MIRROR_SYNC_VERIFIED / MANUAL_AUDIO_LISTEN_PENDING / STRICT_P1_CONTINUOUS_NOT_PASSED

## 1. 本阶段目标
承接R26/Stage31，继续完成A段0–13.5秒、D段95–104.44秒的音频测量，与B/C形成四区技术对照；同时将P1派生资料复制到永久HQ Task目录，并验证GitHub main到Mac AUTO-MIRROR的同步。

## 2. A/D实际测量
原片SHA-256再次核验一致：f4aa837e777e80ff0a7ab25358e67c124c098999670c43f9bd595f494d430635。
FFmpeg 8.0.1提取A 0–13.5s与D 95–104.441905s为PCM 16-bit stereo 44.1kHz，并完成EBU R128、Astats、0.5秒RMS/peak/LR correlation、频谱/波形及-45dB/0.20s静音检测。
- A：-13.1 LUFS、LRA 8.3 LU、TPK 0.0dBTP、RMS -16.23dBFS、窗口L/R相关均值0.9875。
- D：-13.0 LUFS、LRA 5.6 LU、TPK +0.1dBTP、RMS -16.33dBFS、窗口L/R相关均值0.2497。
- A/D均未检出-45dB/0.20s静音事件。
- D段99.38–101.54秒覆盖结尾对白；102.5秒后电平逐渐衰减，103.5–104.44秒约-33至-34dBFS。
详细数据见Stage32 note。

## 3. A/B/C/D比较
- A -13.1 LUFS / B -15.2 / C -16.3 / D -13.0；选定区间中D≈A较响，C最轻。
- L/R相关均值：A .9875 / B .7981 / C .3073 / D .2497；C/D低相关且有负相关窗口，不能笼统声称全片双声道内容完全相同。
- 所有区间未达到-45dB/0.20s静音判定阈值，不等于感知上没有留白。
- D的+0.1dBTP是true-peak over，不等于已证明硬削波。

## 4. HQ永久档案与同步
- A/D共13个派生文件已复制到Task专属P1 artifact目录并逐文件SHA-256核验。
- B/C此前16个派生文件已SHA-256核验；Qwen视觉报告、Whisper转写和进度文件已复制并校验。
- R26、Stage31、R26新聊天包、Stage31 note及Task README已复制至HQ Task目录，Git Blob SHA逐个匹配。
- Mac AUTO-MIRROR执行既有脚本后HEAD=origin/main=00b9c2c6b9ad0f2ac5df841f2065be2dfdfa110d，branch main、worktree clean，sync.log SUCCESS（22:23:46 +0800）。
- HQ curated root indexes尚未完成R27/Stage32更新，后续须写前备份、写后回读与SHA核验。

## 5. 证据边界
频谱不识别BGM/乐器/环境声/SFX；ASR未识别歌词不证明纯器乐；L/R相关系数不等于声像移动；true peak不等于硬削波。未实际人工听审，P5仍PARTIAL。Qwen209帧为时间码图像序列，不是原生MP4连续观看；严格P1仍NOT PASSED。

## 6. 下一步
1. 更新HQ curated root registry、任务索引、Task本地索引及CHANGELOG，写前备份、写后回读。
2. 在Mac用QuickTime实际听审A/B/C/D，重点核验B 46.5–48.0s、C 71.5–72.5s及D尾部。
3. 完成P3精确切点与逐Shot验证、P4产品动作/镜面/帘子观察/时间跳跃/Hero Shot深挖、P6机制综合。
4. 严格P1连续观看门槛仍需独立解决；不得以209帧抽样替代。
5. R2不安装/启用；新产品测试继续暂停。

## 7. 保护
保留原片、Whisper/Qwen原始资料、R2候选18文件、V0.1、legacy branch、Project Sources、其他Task和TaskHubMirror未提交数据。无破坏性Git操作。