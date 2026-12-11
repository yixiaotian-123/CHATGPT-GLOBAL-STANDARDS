# Pass15B｜S080原始来源恢复与首轮24fps视觉复核 V0.1

- Task ID: AIFILM-ANALYSIS-001
- 所属Project: AI影视专业 Skill 体系建设
- 日期: 2026-12-11（Asia/Singapore）
- 继承: R52｜S080恢复范围复核与Trash只读访问门槛
- 状态: ORIGINAL_SOURCE_RECOVERED_IN_TRASH / SHOT_REGISTER_V0.3_SHA256_MATCHED / S080_EXACT_RANGE_VERIFIED / SOURCE_MEDIA_SHA256_MATCHED / S080_46_FRAME_INDEX_VERIFIED / S080_CONTACT_SHEET_OBSERVED_ONCE / INTERNAL_CUT_NOT_CONFIRMED / TEMP_TRASH_ACCESS_REVERTED / SECOND_LAYER_ANALYSIS_PENDING

## 1. 本轮目标与授权范围

用户明确授权临时开放Mac Remote对原项目Trash目录的访问，以只读方式检查原始文件和SHA-256。

本轮只将以下精确目录临时加入Remote allowedDirectories：
`/Users/jitaji/.Trash/AIFILM-ANALYSIS-001`

没有开放整个`.Trash`，没有放宽为全盘访问。完成检索和核验后，已将allowedDirectories恢复为操作前原有列表，并再次读取get_config确认新目录已移除。

**本轮没有恢复、移动、复制、重命名、删除、覆盖或重新下载任何原始文件。**

## 2. 原始资料位置与恢复结果

原始项目目录实际存在于：
`/Users/jitaji/.Trash/AIFILM-ANALYSIS-001/Pass15_Tears_of_Steel/`

已成功只读访问并读取：
- `tears_of_steel_720p.mov`
- `Pass15A-02_CANDIDATE_REVIEW/SHOT_REGISTER_V0.3_PROVISIONAL.csv`
- `Pass15A-02_CANDIDATE_REVIEW/interval_audit_v1.0_COMPLETE/interval_audit_register_v1.0.csv`
- `Pass15A-02_CANDIDATE_REVIEW/interval_audit_v1.0_COMPLETE/CONTINUOUS_24FPS_REVIEW_QUEUE_V1.0.csv`
- `Pass15A-02_CANDIDATE_REVIEW/continuous_24fps_audit_v0.1/S080/S080_frame_index.csv`
- `Pass15A-02_CANDIDATE_REVIEW/continuous_24fps_audit_v0.1/S080/S080_page_01.jpg`
- `Pass15A-02_CANDIDATE_REVIEW/continuous_24fps_audit_v0.1/adjacent_frame_windows/S080_opening_transition_index.csv`
- `Pass15A-02_CANDIDATE_REVIEW/continuous_24fps_audit_v0.1/adjacent_frame_windows/S080_opening_transition_page_01.jpg`
- `Pass15_Tears_of_Steel/SOURCE_MANIFEST.md`

### SHA-256实际核验

| 文件 | 实际SHA-256 | 对照 |
|---|---|---|
| SHOT_REGISTER_V0.3_PROVISIONAL.csv | cf43f6109b31ad311a6f41542cda28f3283c61014574a33d527e759108640f27 | 与R34记录一致 |
| tears_of_steel_720p.mov | efa9062d9cdb7a338e40ad530dfdf234806743f29ae6a1a136b97ece4e588e8f | 与历史原片身份记录一致 |
| interval_audit_register_v1.0.csv | 6df7dc8a1c5a4f859c947f0d1299779d058721e4eec88802973eee36d6c2fc5c | 与V1.0记录一致 |
| CONTINUOUS_24FPS_REVIEW_QUEUE_V1.0.csv | 8aa394ba418c4955ef83c1b24866d8172d95ae7d8df54f31bbc85597c4c1f68c | 与V1.0记录一致 |
| S080_frame_index.csv | 82aa3d93295b76d431fd37c8b7f2f19482a6e7c0996485406bedc582eb945192 | 本轮实测 |

原片ffprobe元数据：
- H.264
- 1280×534
- r_frame_rate=24/1，avg_frame_rate=24/1
- 17,620视频帧
- 时长734.166667秒
- 文件大小372,178,639 bytes

V0.3登记表实际SHA与R34记录完全一致；因此当前应继续以V0.3为本轮镜头登记依据，不回退到V0.2。

## 3. S080准确区间恢复

从V0.3 Shot Register读取到：

| 字段 | 值 |
|---|---|
| shot_id | S080 |
| start_frame_inclusive | 11525 |
| end_frame_exclusive | 11571 |
| start_timecode | 08:00.208 |
| end_timecode_exclusive | 08:02.125 |
| duration_frames | 46 |
| duration_seconds | 1.916667 |
| start_boundary_type | HARD_CUT |
| start_candidate_id | C102 |
| boundary_confidence | HIGH |

区间为半开区间`[11525,11571)`，实际画面帧为11525–11570。

V1.0代表帧审查登记进一步确认：
- START：11525
- MID：11547
- END：11570
- sample_review_status：OBSERVED_ONCE
- review_priority：HIGH
- 原因：开头样本与中段/末段工业夜景差异显著，需要连续24fps复核。

S080位于R34新增硬切frame12089之前，编号不受旧S093拆分影响。

## 4. S080首轮视觉观察

已读取S080完整46帧接触表，以及开头16帧的独立转场接触表和对应索引。

**OBSERVED_ONCE：**
- 开头若干帧呈现黄色暖光照明的近距离结构/表面细节，画面有明显运动模糊。
- 随后画面快速转向/揭示为暗色工业夜景的较宽视野，可见多处黄色灯光和复杂结构线条。
- 后续画面以该工业夜景宽视野为主，构图变化明显减缓。
- 开头的视觉变化集中在约11529–11532附近（约08:00.375–08:00.500）；该时间范围是根据16帧接触表观察到的变化位置，属于待全分辨率连续帧复核的定位，不是新增镜头边界。

### 初步专业判断（INFERRED，未冻结）

当前画面更符合“近距离黄色结构细节→快速运动/甩镜式重构图→工业夜景宽景显露”的摄影机运动/视觉揭示假设，而不是已确认的内部硬切。

但现有接触表是静态缩略帧观察，不能单独证明运动连续性，也不能完全排除剪辑隐藏在运动模糊中。因此：
- 不新增内部硬切。
- 不生成Shot Register V0.4。
- 不把S080标记为已完成第二层分析。
- S080继续作为下一高优先级第二层分析候选。

### 自动检测尝试边界

已对原片对应短区间运行一次FFmpeg scene-change检测。初次seek-relative输出的高响应靠近已登记镜头进/出边界；另一次精确起点对齐复核在Remote调用中超时，未取得结果。由于尚未完成统一PTS/源帧号对齐，本轮不将该检测结果用于内部切点裁决。

## 5. 版本与状态纠正

- V0.3：107段、106个已登记硬切、10,443帧连续区间；仍为PROVISIONAL_NOT_FROZEN。
- S080精确区间：现已VERIFIED。
- 原片身份与V0.3文件：本轮SHA-256实测与历史记录匹配。
- S080 46帧索引：已读取并完成SHA-256实测。
- S080完整接触表与开头转场接触表：本轮OBSERVED_ONCE。
- S080内部是否存在隐藏剪辑：UNRESOLVED；没有证据支持新增边界。
- S080第二层摄影机运动、空间关系、声音与连续性分析：尚未开始。

## 6. 下一步

1. 以原720p源为唯一逐帧基准，围绕11525–11570进行全分辨率连续帧检查，重点核验11529–11532附近的运动模糊、前景结构连续性和背景显露关系。
2. 若确认连续运动，再分析运动方向、镜头轴线、景别/构图变化、前景遮挡与空间揭示机制；若发现隐藏剪辑，则记录确切切点并以新版本更新，不覆盖V0.3。
3. 再结合原片对应音轨检查声音事件与画面运动的同步关系。
4. 完成S080的第二层分析后，再决定是否转向S088/S089等下一HIGH候选。

## 7. 保护要求

- 原项目仍留在Mac Trash；本轮没有恢复或移动。
- Remote allowedDirectories已恢复操作前列表并完成get_config回读。
- 不重下载原片。
- 不覆盖V0.2/V0.3、R34及R46–R52历史成果。
- 不上传原片、媒体帧或接触表图像到GitHub。
- 不修改main、不rebase、不force-push、不reset、不修改其他Task。
- Method V0.2仍PROPOSED_NOT_FROZEN。
