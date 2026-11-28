# P1 A/D段音频测量与A/B/C/D四区对照

- 日期：2026-11-28
- Task ID：COMMERCIAL-FILM-CONTENT-001
- 继承：R26 / Stage31
- 状态：A_D_SIGNAL_MEASUREMENTS_VERIFIED / FOUR_REGION_TECHNICAL_COMPARISON_COMPLETE / HQ_ARTIFACT_COPY_SHA_VERIFIED / AUTO_MIRROR_SYNC_VERIFIED / MANUAL_AUDIO_LISTEN_PENDING / STRICT_P1_CONTINUOUS_NOT_PASSED

## 1. 执行与来源核验

Mac Remote恢复Online。原片再次核验SHA-256：
f4aa837e777e80ff0a7ab25358e67c124c098999670c43f9bd595f494d430635，与此前一致。

原片规格：104.441905秒、720×1280、24fps、H.264；AAC 44.1kHz双声道。
工具：FFmpeg 8.0.1、Python 3.13.2；未安装新依赖。

新增分析区间：
- A：0.0–13.5秒（13.5秒）
- D：95.0–104.441905秒（约9.442秒）

A/D均导出为PCM 16-bit stereo / 44.1kHz，并完成EBU R128、Astats、-45dB/0.20s静音阈值、0.5秒RMS/峰值/左右声道Pearson相关性、log-frequency Hann频谱图及双声道波形图。

## 2. A段测量：0.0–13.5秒

- EBU R128 integrated loudness：-13.1 LUFS
- Loudness Range：8.3 LU
- True peak：0.0 dBTP（FFmpeg EBU输出精度一位小数）
- Astats整体RMS：-16.23 dBFS
- 0.5秒窗口L/R Pearson相关：均值0.9875、中位数0.9977、范围0.85324–0.99999
- -45dB/0.20s阈值下未检出静音事件。

时间变化：
- 0.0–2.5秒：RMS约-25至-20dBFS，属于较低电平，但不是数字静音。
- 3.0–6.5秒：电平显著升高，3.0–4.0秒约-10.7/-10.8dBFS，5.0–5.5秒约-9.2dBFS；与用户提供的开场对白时间段相邻。
- 6.5–9.0秒：电平起伏，仍有较强瞬态。
- 10.5–11.5秒：电平下降至约-28至-30dBFS。
- 11.5–13.5秒：电平重新升至约-16至-23dBFS。
- 声道相关性极高，支持该段左右声道内容高度相似/接近居中混音的判断；不能据此推断整片都没有立体声变化。

## 3. D段测量：95.0–104.441905秒

- EBU R128 integrated loudness：-13.0 LUFS
- Loudness Range：5.6 LU
- True peak：+0.1 dBTP（该区间出现轻微true-peak over）
- Astats整体RMS：-16.33 dBFS
- 0.5秒窗口L/R Pearson相关：均值0.2497、中位数0.1493、范围-0.40113–0.96164
- -45dB/0.20s阈值下未检出静音事件。

时间变化：
- 95.0–99.3秒：电平约-20至-16dBFS，未出现用户提供的最后一句对白。
- 99.38–101.54秒：对应“老板，点菜。来啦！”，电平逐步升高；101.0–101.5秒附近0.5秒RMS约-8.6/-8.4dBFS，峰值到0.0dBFS。
- 102.5秒之后电平总体下降，103.5–104.44秒约-33至-34dBFS；可确认尾部能量衰减，但无法仅凭测量确定这是音乐淡出、环境声衰减还是后期尾音。

声道：
- L/R整体电平接近，但窗口相关性均值仅0.2497且出现负相关；不能说左右声道内容几乎相同。
- 相关性变化不等于已证明声像移动；需要听审或更精细声场分析。

## 4. A/B/C/D四区量化对照

| 区段 | 时间 | Integrated loudness | LRA | True peak | Astats RMS | 0.5秒L/R相关均值 |
|---|---|---:|---:|---:|---:|---:|
| A | 0.0–13.5s | -13.1 LUFS | 8.3 LU | 0.0 dBTP | -16.23 dBFS | 0.9875 |
| B | 40.0–55.9s | -15.2 LUFS | 8.3 LU | 0.0 dBTP | -18.01 dBFS | 0.7981 |
| C | 60.5–76.8s | -16.3 LUFS | 7.0 LU | 约0.0 dBTP | -19.13 dBFS | 0.3073 |
| D | 95.0–104.44s | -13.0 LUFS | 5.6 LU | +0.1 dBTP | -16.33 dBFS | 0.2497 |

### 可支持的比较
1. 四个选定区间的响度排序为D≈A、B、C；C整体最轻，A/D相对更响。各区间时长、对白比例和内容不同，不能直接把响度差等同于音乐推拉或情绪设计。
2. A段左右声道高度相关；B中高相关；C/D明显较低且有负相关窗口。原先“左右声道几乎完全一致、没有明显声像运动”的全片概括不成立；至少在C/D两个区段，波形相关性并不支持这一结论。
3. 四个区间在-45dB/0.20s阈值下均未检出静音事件；这不等于听感上没有留白，只说明未达到该数字静音阈值。
4. D段TPK +0.1 dBTP表明该片段存在轻微true-peak over；这不等于已证明硬削波。是否存在母带削波，仍需检查原始样本平顶、连续满幅样本和编码前母带。

## 5. 与对白/画面时间关系（证据边界）

- A段开场对白由用户提供；先前报告给出的首句约2.64–9.39秒仅作SOURCE_REPORTED粗定位。Whisper首句词级时间戳异常，不可用于逐字剪辑点。
- B段46.5–48.0秒有高电平瞬态且无ASR对白；Qwen视觉序列推断44–47.5秒附近人物处理蓝色餐具周转箱/碗具。两者时间相邻，只能提出待听审假设，不能认定为器物声。
- C段71.5–72.5秒峰值与“好看”72.02–73.30秒重叠，可能主要来自对白瞬态，但声源未听审。
- D段99.38–101.54秒与“老板，点菜。来啦！”对应；对白后尾部电平逐渐衰减。
- Qwen画面描述均为2fps图像序列的INFERRED，不是连续视频观察。

## 6. 声音设计仍未确认的事项

频谱图和波形图只能显示频率能量、瞬态、声道差异和响度变化；不能可靠识别音乐曲风、乐器、环境声类别、具体音效、人物语气或声音空间。ASR没有识别歌词不能证明背景音乐是纯器乐。当前没有实际人工听审，因此不对BGM、环境声、SFX及情绪做事实性描述。

## 7. HQ与AUTO-MIRROR归档验收

- A/D派生文件已复制至：
  /Users/jitaji/Desktop/HQ/00_全局交接中枢/任务档案/COMMERCIAL-FILM-CONTENT-001/artifacts/P1_原片多模态与B-C音轨分析_2026-11-28/audio_segments/
- A/D共13个文件复制后逐个SHA-256比对，全部一致；清单：SHA256_MANIFEST_AD_R1.txt。
- B/C此前16个文件复制后SHA-256全部一致；清单：SHA256_MANIFEST.txt。
- Qwen视觉报告、Whisper转写报告、进度文件已复制至同一P1 artifact目录；SHA-256清单已保存。
- R26、Stage31、R26新聊天包、Stage31 note及Task README已复制至HQ Task目录；git hash-object与GitHub Blob SHA逐个一致。
- Mac AUTO-MIRROR：执行既有脚本~/bin/github-authoritative-mirror-sync.sh后，HEAD=origin/main=00b9c2c6b9ad0f2ac5df841f2065be2dfdfa110d；branch main；worktree clean；sync.log记录SUCCESS（22:23:46 +0800）。
- 当前GitHub main和Mac AUTO-MIRROR同步已验证；HQ curated indexes仍需本阶段更新/回读，不能将AUTO-MIRROR同步等同于HQ索引完成。

## 8. 阶段结论与下一步

- A/B/C/D四个区间的技术信号测量：VERIFIED。
- 对白主表：SOURCE_REPORTED，Whisper仅粗定位；专名与说话人未核。
- P5声音研究：PARTIAL；真实听审仍PENDING。
- STRICT_P1_CONTINUOUS_VIEW：NOT PASSED；209帧图像序列不等于连续视频观看。
- 下一步：在Mac用QuickTime实际听审四个区段，重点核验B 46.5–48.0s、C 71.5–72.5s及D尾部；随后完成P3精确切点/P4产品动作与Hero Shot/P6机制综合。
- R2不安装、不启用；新产品/跨品类测试继续暂停。

## 9. 保护
原始视频、Whisper JSON、Qwen原始报告、R2 18份候选源文件、V0.1、legacy branch、Project Sources、其他Task和TaskHubMirror未提交数据均保留。未安装新依赖，未修改原片，无破坏性Git操作。