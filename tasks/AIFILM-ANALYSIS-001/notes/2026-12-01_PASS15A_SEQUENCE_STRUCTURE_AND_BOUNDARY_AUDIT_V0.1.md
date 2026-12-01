# Pass15A｜第三部影片Sequence结构与边界审计 V0.1

- **Task ID:** AIFILM-ANALYSIS-001
- **所属ChatGPT Project:** AI影视专业 Skill 体系建设
- **任务名称/原对话标题:** AI影视专业拉片与创作研究系统
- **日期:** 2026-12-01（Asia/Singapore）
- **状态:** PASS15A_BOUNDARY_CUTS_VERIFIED / WORKING_SEQUENCE_INTERVAL_REVISED / 145_SCENE_SCORE_CANDIDATES_GENERATED / VISUAL_CONTACT_SHEETS_REVIEWED_OBSERVED_ONCE / SEQUENCE_MAP_PROVISIONAL / FINAL_SHOT_REGISTER_PENDING / MANUAL_AUDIO_LISTENING_PENDING
- **Task branch:** feat/aifilm-analysis-001-bootstrap-2026-11-27
- **前置接管:** 当前main治理文件、Task README、R27及Pass14方法V0.2均已重新读取；V0.2仍为PROPOSED_NOT_FROZEN。

## 1. 本轮目标

执行Pass15A的第一阶段：对Tears of Steel第三部基准片建立帧级时间基准、修正工作Sequence首尾范围、运行多阈值镜头变化候选检测、生成候选帧三联图、初步审查误报，并形成临时叙事/视觉行动结构图。

本轮不宣称已完成全部镜头表，也不把自动检测事件数量等同于镜头数量。

## 2. 原片与时间基准

- 原片：Tears of Steel（2012），Blender Foundation / Blender Institute官方720p版本。
- 本地文件：~/Downloads/AIFILM-ANALYSIS-001/Pass15_Tears_of_Steel/tears_of_steel_720p.mov
- SHA-256：efa9062d9cdb7a338e40ad530dfdf234806743f29ae6a1a136b97ece4e588e8f
- 1280×534，24fps，17,620 frames，视频时长734.166667秒。
- 视频时间基准1/24；使用零起始源帧编号。
- 修订后工作Sequence采用半开区间[start_frame,end_exclusive_frame)。

## 3. 工作Sequence边界修订

早期Pass15采用的02:52–09:49只是候选窗口。本轮对原片相邻帧重新检查后，修订为：

**工作区间：[frame 3669, frame 14112) = 02:32.875–09:48.000。**

- 起始帧3669 / 02:32.875：frame3668为前一段狙击手近景；frame3669切至教堂内部/空间建立宽景；frame3670延续同一宽景。相邻帧三联图已查看，**硬切边界VERIFIED**。将其作为叙事Sequence起点仍为PROPOSED。
- 结束帧14112 / 09:48.000：frame14111是最后一个可见的战后画面；frame14112转黑；frame14113继续黑场。三联图已查看，**切黑边界VERIFIED**。以此作为工作Sequence end-exclusive仍为PROPOSED。
- 区间共10,443帧，435.125秒，即7分15.125秒。
- 02:38.542 / frame3805是教堂宽景至人物脚部/绳索细节的内部硬切。
- 02:52.292 / frame4135是教堂行进镜头至室内灯具/房间插入镜头的内部硬切；它不是Sequence起点。
- 09:49.083 / frame14138已观察到黑场后的蓝/橙线稿图形；其精确首个非黑帧未独立扫描，不纳入工作Sequence。

## 4. 候选镜头变化检测

FFmpeg scene-score检测只用于高召回候选生成。它会对硬切、VFX显隐、亮度变化、闪光、高速运动和其他画面差异作出响应，**不能直接用作镜头计数器**。

修订后工作区间内候选数：

| 阈值 | 区间内候选事件 | 区间外返回事件 |
|---:|---:|---:|
| 0.12 | 145 | 2 |
| 0.20 | 117 | 1 |
| 0.25 | 106 | 1 |
| 0.30 | 100 | 1 |
| 0.35 | 90 | 1 |
| 0.40 | 80 | 1 |

- threshold 0.12：145个区间内候选；按相邻间隔不超过0.5秒聚合后形成106个导航簇。
- 区间外候选包括frame14112的切黑事件；0.12阈值另返回frame14138的黑场后图形候选。
- 145不是镜头数，106也不是镜头数。
- 已生成15张候选帧三联图，主要展示[candidate frame-1, candidate frame, candidate frame+1]；另有前置边界三联图和6张全区间2秒抽样总览。
- 已人工观察接触表，但尚未逐一连续播放并确认/否决全部145个候选。

## 5. 已观察到的误报/歧义类型

见本地candidate_window_review_v0.1.csv。

### 明显不能直接计为多次切镜的例子

- 03:35.542–03:35.708：虚拟空间/高亮转场附近，首个事件可能对应一次切镜，后续相邻帧是亮度和视觉状态变化，不是四次切镜。
- 05:07.708–05:08.500：机器人头部画面显隐/透明度和VFX状态变化；首个候选可能切入机器人近景，后续变化不能计为九次切镜。
- 08:11.583–08:12.292：绳索/士兵动作镜头中出现快速运动、光照和枪口闪光变化；首个候选可能切入该镜头，后续候选不是十次切镜。

### 需要连续高帧率复核的动作窗口

- 06:56.333–06:58.792
- 07:17.083–07:18.583
- 07:48.333–07:49.583
- 08:03.417–08:03.917

这些窗口仍为UNRESOLVED，不根据三联图猜测镜头数量。

## 6. 临时叙事/视觉行动结构

本轮基于全段2秒抽样和候选帧接触表形成6个Visual Action Block（VAB）：

1. VAB-01 02:32.875–03:35.542：教堂建立、接近/进入、室内到达、人物集合及行动进入记忆操作。
2. VAB-02 03:35.542–04:49.542：记忆覆盖启动、控制界面、模拟/虚拟环境转换。
3. VAB-03 04:49.542–06:56.333：模拟记忆中的人物关系、男女角色互动、机械手接触及覆盖状态变化。
4. VAB-04 06:56.333–07:21.208：记忆/控制线向机器人袭击与防御行动升级。
5. VAB-05 07:21.208–08:25.875：士兵移动、绳索/垂直运动、武器操作、机器人攻击及多空间交叉。
6. VAB-06 08:25.875–09:48.000：战后结果、控制/人物线回归、覆盖完成状态、最终人物/机器人互动及切黑。

**这些VAB不是已认证的Scene边界。** 后续必须独立建立Scene、Shot、Visual Unit、Beat和Action事件，不得把它们合并为一种层级。

## 7. 本地交付文件与SHA-256

本地目录：~/Downloads/AIFILM-ANALYSIS-001/Pass15_Tears_of_Steel/Pass15A/

- scene_candidate_register_v0.2.csv — 145候选；SHA-256 **8a382036a62b1855e33fae46400ecf2fa7fb84c4cdd695207f6fee50cb12c3f0**
- scene_candidate_clusters_v0.2.csv — 106簇；SHA-256 **da1e6b1ed3e8f71271c75a1f96cba45adb957353e55e37936f10f671d444e4f3**
- scene_detection_threshold_summary_v0.2.csv — SHA-256 **4208beedcd81721a69112410103b8305ca263555d624fad5ccb47a4108803a53**
- sequence_boundary_register_v0.1.csv — SHA-256 **43a6c83b85fccf8d5bdd33cd2812f82dae8d78ce0ca0aa202ff2c1a38aa8b773**
- candidate_window_review_v0.1.csv — SHA-256 **bfb0acfabf80a9f7c9d47330bab265e82c04addabcdd772bff34719dccdeab30**
- SEQUENCE_MAP_V0.1_PROVISIONAL.md — SHA-256 **a23e3c41b0eb792c1e9e3891c70dab8f6b5072331c636e5b77aba8a0a735e470**
- sequence_start_triplet_f03669.jpg — SHA-256 **1121459dfc7acb1222b7686890a153d00c36eea22bcf506fef61c0b51ebb66a7**
- boundary_triplet_end_09m48s.jpg — SHA-256 **6c588b57f2b54f66724eea115f2a2449c208801984aab313286514de5760370b**
- SOURCE_MANIFEST.md（更新后）— SHA-256 **becdffce90b9f3828db6c70992addcaa69df90f625a4d7be1c9b9e7e6e2c3b75**

另有15张candidate triplet contact sheets、6张sequence overview sheets及前置边界图。原片未上传GitHub。

### 解码验证

- 使用FFmpeg trim到source frame [3669,14112)，实际输出10,443帧；视频解码PASS。
- 同一时间区间内嵌音频atrim解码PASS。
- 这只验证媒体可解码，不代表人工听审、对白识别、声画同步或混音分析已完成。

## 8. 当前真实进度

### VERIFIED
- 原片SHA和24fps时间基准重新核验。
- 工作区间首尾硬切边界相邻帧已检查。
- 修订区间10,443帧视频解码通过，内嵌音频解码通过。
- 145个scene-score内部候选、106个导航簇和六档阈值统计已生成。
- 本地CSV/Markdown和关键边界图已写入并回读；SHA已计算。

### OBSERVED_ONCE
- 15张候选三联图、6张全区间2秒抽样总览和若干关键窗口。
- VFX变化、高速动作/枪口闪光造成scene-score误报的实例。

### PROPOSED / UNVERIFIED / PENDING
- 6个VAB临时结构。
- 145个候选尚未全部逐一确认/否决。
- 最终镜头数量、每个镜头首尾帧、Scene边界、摄影机运动和轴线连续性。
- 人物/道具/机器人状态图与动作路径。
- 人工声音听审、对白/说话人核验、声音层级及精确AV同步。
- 方法V0.2仍未冻结。

## 9. 下一步Pass15A-02

1. 以scene_candidate_register_v0.2.csv为索引逐一审核145个候选。
2. 每个候选标记CONFIRMED_CUT、REJECTED_NON_CUT或UNRESOLVED，保留原始候选和证据。
3. 对06:56–06:59、07:17–07:19、07:48–07:50、08:03–08:04等高运动窗口进行连续高帧率复核。
4. 仅用确认的边界生成正式Shot Register；镜头首尾帧采用半开区间。
5. 再建立Scene/Visual Unit/Beat/Action事件、人物/物体路径和空间/屏幕方向连续性。
6. 音频在原片内审听；不单独提取、改编或再发布OST。

## 10. 保护边界

- Task ID沿用AIFILM-ANALYSIS-001。
- 不修改main，不合并/rebase/force-push，不清理分支。
- 不覆盖R27或Pass9–Pass15历史记录。
- 不删除原片、Payload备选、接触表或任何本地分析产物。
- 不创建Skill、不开发代码、不修改其他Task。
- Mac镜像和ChatGPT Project Sources同步状态未核验。
