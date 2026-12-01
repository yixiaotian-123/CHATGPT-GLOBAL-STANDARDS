# Pass15A-02｜临时Shot Register完整性复核与区间抽样审计 V0.1

- **Task ID:** AIFILM-ANALYSIS-001
- **所属Project:** AI影视专业 Skill 体系建设
- **日期:** 2026-12-01（Asia/Singapore）
- **状态:** LOCAL_PASS15A_02_ARTIFACTS_REDISCOVERED / V0.2_FILE_MANIFEST_81_OF_81_HASH_MATCH / SHOT_REGISTER_106_SEGMENTS_CONTIGUITY_VERIFIED / MISSED_CUTS_11840_AND_13795_VISUAL_EVIDENCE_RECHECKED / S001_S020_REPRESENTATIVE_STILL_AUDIT_OBSERVED_ONCE / FULL_24FPS_INTERVAL_AUDIT_PENDING
- **分支:** feat/aifilm-analysis-001-bootstrap-2026-11-27

## 1. 本轮接管发现

R29交接记录的下一步是Pass15A-02，但本轮重新检查Mac本地文件时，发现Pass15A-02_CANDIDATE_REVIEW目录已经包含V0.1/V0.2候选审查、低阈值补检、临时Shot Register和全段1fps抽样审计等后续成果。这些成果在R29快照中尚未登记。

本轮不重复生成、不覆盖这些既有文件，而是核验其真实性、结构一致性和证据边界。

## 2. 本地目录

~/Downloads/AIFILM-ANALYSIS-001/Pass15_Tears_of_Steel/Pass15A-02_CANDIDATE_REVIEW/

关键文件：
- candidate_review_ledger_v0.2.csv
- shot_boundary_register_v0.2.csv
- SHOT_REGISTER_V0.2_PROVISIONAL.csv
- PASS15A_02_MISSED_CUT_AUDIT_V0.2_PROVISIONAL.md
- PASS15A_02_FILE_MANIFEST_V0.2.csv
- full_sequence_1fps_audit/
- continuous_windows/
- lower_threshold_0.08/
- lower_threshold_0.06_additional/

## 3. 候选审查表结构复核

candidate_review_ledger_v0.2.csv共232行：
- 0.12阈值原始候选145条。
- 0.08阈值新增候选47条。
- 0.06阈值新增候选40条。
- 决策：104条CONFIRMED_CUT，128条REJECTED_NON_CUT。
- 全部记录review_status为OBSERVED_ONCE；没有UNRESOLVED条目。
- 104条CONFIRMED_CUT由0.12阈值103条、0.08阈值1条组成。
- 手动发现的frame11840不在候选事件表中，需在边界登记表中单独保留。

SHA-256：ce29418d0aa66e2e9d36f9c7f7402bb3ff838b85efcdb1cced117303362fa0ab

## 4. 边界与Shot Register完整性复核

shot_boundary_register_v0.2.csv：
- 107行。
- Sequence start 1条。
- HARD_CUT 105条。
- Sequence end-exclusive 1条。
- 105个硬切中，104个来自已确认候选，另1个是人工连续帧补入的frame11840。

SHA-256：f52d931df32b8370145e6d578d197d1602c0eeafd11d94f11a9f8699e0678b55

SHOT_REGISTER_V0.2_PROVISIONAL.csv：
- 106个临时镜头段。
- 第一段从frame3669开始；最后一段结束于frame14112。
- 相邻段之间无间隙、无重叠。
- 每段duration_frames均等于end_frame_exclusive - start_frame_inclusive。
- 总duration_frames=10,443，与工作区间[3669,14112)完全相等。
- 105个HARD_CUT边界帧与后续105个镜头段的起始帧完全对应。
- 所有段的shot_review_status仍为PROVISIONAL_SEGMENT_AFTER_THRESHOLD_0.06_AND_1FPS_AUDIT，camera_analysis_status为PENDING。

SHA-256：4918f9cfb2060eeb254707e2e12a723b1eed9e9e78b28c7edbf59f8e4126f061

**结论：**Shot Register的区间算术和数据结构一致性VERIFIED；106段仍是PROVISIONAL，不等于最终镜头数已经完成认证。

## 5. 两处漏检边界证据复核

### frame11840 / 08:13.333
- frame11838–11839仍为绳索士兵镜头。
- frame11840切入柱体/建筑细节镜头。
- 0.06阈值事件frame11841落在新镜头内部，不是实际切点。
- 本轮重新查看lower_threshold_target_11838_11853.jpg，画面顺序与记录相符。
- 状态：OBSERVED_ONCE；切点判断沿用本地连续帧审查记录，不宣称在本轮重新播放全段。

### frame13795 / 09:34.792
- 0.08阈值候选L08-046。
- 重新查看continuous_window_0934_frames13790_13801.jpg，frame13795前后由俯视/动作画面切入老人和机器人宽景，后续帧延续新镜头。
- 状态：OBSERVED_ONCE；与本地记录相符。

## 6. 全段1fps抽样与证据边界

本地full_sequence_1fps_audit/包含436个抽样帧、10张接触表及时间索引。SOURCE_MANIFEST报告该10张接触表曾完成一次视觉筛查；本聊天只重新抽查其中部分页面。

1fps抽样可覆盖长时间段、帮助发现明显漏检，但不能排除短于采样间隔的切镜。因此不能将其当作完整24fps镜头边界认证。

## 7. 本聊天新增S001–S020区间抽样

新增目录：Pass15A-02_CANDIDATE_REVIEW/interval_audit_v0.1/

对S001–S020每段提取：
- start_frame_inclusive
- mid_frame
- end_frame_exclusive - 1

生成：
- interval_audit_shots_001_010.jpg
- interval_audit_shots_001_010_index.csv
- interval_audit_shots_011_020.jpg
- interval_audit_shots_011_020_index.csv
- interval_audit_register_v0.1.csv

本轮观察两张接触表后，未发现明显与临时边界相矛盾的代表帧；但这只是静态抽样，不能证明段内没有短切。

所有20段标记：
- sample_review_status=OBSERVED_ONCE
- sample_finding=NO_OBVIOUS_BOUNDARY_CONTRADICTION_IN_THREE_SAMPLED_STILLS
- confidence=LOW
- full_interval_24FPS_audit=PENDING

SHA-256：
- interval_audit_register_v0.1.csv：cb27b5a5d4e1cafbb8eff0a9733a27eca567cc08026647771cf39e0d79653d47
- interval_audit_shots_001_010.jpg：45e4610e0334e097e777e6c5a1e88dce7a85c0e67000ce18e28ca7320224e221
- interval_audit_shots_001_010_index.csv：cd6775cf27aab7b06d78a8a4136fc8ce800f6eebdafba508677c5e5aa47b6a30
- interval_audit_shots_011_020.jpg：9bc42e069548afd1d8d276298ff1a7176668c85aee88627147a153c7bc8804ff
- interval_audit_shots_011_020_index.csv：c96de13034b43d81701c790ef457f855a5f8eceb95cf959b36824daeac493b3a

## 8. V0.2文件清单验证

PASS15A_02_FILE_MANIFEST_V0.2.csv共81项，本轮逐项重新检查文件存在、字节数和SHA-256，0项缺失或不匹配。

Manifest SHA-256：b1f774b840ac9b78f0448ec5e5f6ad7d3d7a7040bb2670f91dd84cf4f9128e7c

本地SOURCE_MANIFEST.md已新增第15节并回读核验；更新后SHA-256：3cac01b8a6d724449af744db03f20811c53c4ee61b177214e44bd6f21111e968。

## 9. 当前判断

### VERIFIED
- V0.2关键文件存在，核心SHA与原Manifest一致。
- 81项Manifest全部匹配。
- 232行候选表决策统计一致。
- 107条边界、106段临时Shot Register的连续区间算术验证通过。
- S001–S020代表帧抽样文件和20行审查表已生成并回读。

### OBSERVED_ONCE
- 两处漏检切点图像复核。
- S001–S020的start/mid/end静态接触表。
- 部分1fps全段总览页。

### PENDING
- 106段逐段连续24fps审计。
- 所有内部未登记切点的最终排除。
- 最终Shot Register冻结。
- 景别/构图、摄影机运动、人物调度、空间轴线、动作/道具/机器人状态连续性。
- 人工音频听审和AV同步。

## 10. 下一步

1. 按同样方法对S021–S040生成start/mid/end代表帧索引和接触表。
2. 对长镜头、短镜头、动作密集段和跨空间段做更密集的连续24fps核验。
3. 对发现的内部切点更新新的Shot Register版本，不覆盖V0.2。
4. 只有完成106段连续区间审计，才能考虑冻结最终Shot Register。

不得继续无差别降低scene-score阈值；不重复下载原片，不覆盖历史版本，不修改main。
