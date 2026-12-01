# Pass15A-02｜连续24fps镜头边界审计 V0.1

- **Task ID:** AIFILM-ANALYSIS-001
- **所属ChatGPT Project:** AI影视专业 Skill 体系建设
- **任务名称/原对话标题:** AI影视专业拉片与创作研究系统
- **日期:** 2026-12-01（Asia/Singapore）
- **状态:** PRIORITY_18_INTERVALS_24FPS_OBSERVED_ONCE / 128_REJECTED_CANDIDATES_REAUDITED / ONE_MISSED_HARD_CUT_CONFIRMED / SHOT_REGISTER_V0.3_107_SEGMENTS_PROVISIONAL / FULL_SEQUENCE_24FPS_CONTACT_SHEETS_105_PAGES_GENERATED / ROUTINE_89_FULL_24FPS_REVIEW_PENDING / S077_WHIP_PAN_AMBIGUOUS
- **Task branch:** feat/aifilm-analysis-001-bootstrap-2026-11-27

## 1. 本轮工作

本轮承接R33，不重复代表帧抽样，进入Pass15A-02连续24fps镜头边界审计。读取本地V0.2 Shot Register、232候选事件审查表、V1.0代表帧包和既有1fps全Sequence审计成果。所有历史版本保留。

## 2. 优先区间逐帧审计

- 原HIGH/MEDIUM队列17个临时镜头段逐段提取全部24fps帧并观察接触表：1,855帧、27张接触表。
- 旧S093被拆为新S093/S094，因此优先区间审计登记为18个新区间。
- 15个优先区间未观察到额外内部硬切。
- S077存在一个未决快速摇移/whip-pan，不确认切镜，留待进一步核验。
- 旧S093内部发现一个真实漏切，详情见第3节。

## 3. 新发现的硬切与候选纠错

- 新硬切：source frame 12089，timecode 08:23.708。
- frame12088为士兵绳索近景；frame12089切至科学家控制台；frame12090延续科学家镜头。
- 原候选C131的scene score为0.319357，在candidate_review_ledger_v0.2.csv中原判定为REJECTED_NON_CUT。本轮以相邻帧及全Sequence 24fps page085 tile21重新核验，修正为CONFIRMED_CUT，置信度HIGH。
- 原始candidate_review_ledger_v0.2.csv不修改，使用candidate_review_correction_v0.3.csv建立纠错覆盖记录。
- 已知人工补入切点frame11840继续保留。
- 旧V0.2的106段更新为V0.3的107段；总硬切106个，Sequence起点1个，Sequence终点1个；所有区间连续无空隙/重叠，总帧数10,443。

## 4. S077未决whip-pan

- 旧S077候选frame11269/11270，时间码07:49.542–07:49.583。
- frame11268为年轻人与机器人近景；frame11269–11271出现强运动模糊及柱体/机器人宽景；frame11272后画面稳定。
- 当前证据无法确定这是连续快速摇镜，还是隐藏在模糊中的剪辑。
- 本轮不将其计入已确认硬切，不拆分Shot Register，列入ambiguous_boundary_queue_v0.1.csv。
- 下一步应检查完整分辨率连续帧及原片播放，不以单帧差异直接判定硬切。

## 5. 全Sequence候选事件复核

- 原V0.2候选事件总数232：0.12阈值145、0.08新增47、0.06新增40。
- 本轮重新核对原先128个REJECTED_NON_CUT候选：42个来自0.12组，86个来自低阈值新增组。
- 其中C131由拒绝改为确认硬切；其余127个仍判定为非切镜。
- 低阈值组L08-046/frame13795本来就是已确认边界，本轮复核后继续确认，不计入128个原拒绝事件。
- 全Sequence 10张1fps概览接触表已重新观察一次。

## 6. 全Sequence 24fps接触表

- 对Sequence半开区间[3669,14112)的10,443帧，一次性生成105张24fps接触表和逐帧索引。
- 每页100帧；索引包含源帧号、时间码、V0.2镜头ID及页内位置。
- 页面1–20及页面85已观察一次；其余84页尚待专门视觉审查。
- 89个ROUTINE区间的候选事件triplets和1fps概览已观察一次；不能据此宣称89段已完成全24fps视觉验收。

## 7. 本地交付路径

项目根目录：
~/Downloads/AIFILM-ANALYSIS-001/Pass15_Tears_of_Steel/

候选审查目录：
Pass15A-02_CANDIDATE_REVIEW/

新增关键文件：
- SHOT_REGISTER_V0.3_PROVISIONAL.csv
- shot_boundary_register_v0.3.csv
- candidate_review_correction_v0.3.csv
- ambiguous_boundary_queue_v0.1.csv
- priority_interval_audit_v0.1.csv
- routine_interval_coverage_v0.1.csv
- interval_candidate_density_v0.2.csv
- continuous_24fps_audit_v0.1/README.md
- continuous_24fps_audit_v0.1/full_sequence_24fps/（105页接触表及逐帧索引）
- continuous_24fps_audit_v0.1/full_sequence_24fps_page_review_log_v0.1.csv
- continuous_24fps_audit_v0.1/CONTINUOUS_24FPS_AUDIT_SUMMARY_V0.1.1.md
- continuous_24fps_audit_v0.1/CONTINUOUS_24FPS_AUDIT_MANIFEST_V0.1.1.csv
- SOURCE_MANIFEST.md新增第19节。

## 8. 关键SHA-256

- SHOT_REGISTER_V0.3_PROVISIONAL.csv：cf43f6109b31ad311a6f41542cda28f3283c61014574a33d527e759108640f27
- shot_boundary_register_v0.3.csv：c60cc04f7dabd2c139b5f165e6cf42c20e2b31117ec6dcc9873a5e00fbf5be58
- candidate_review_correction_v0.3.csv：e582d6a19d998c00e91a5bd1e87ded80cd912497f838739f31806354c3cdb754
- priority_interval_audit_v0.1.csv：cff103e77f56fc69fcb7f7b1cbc634b277c7bef2498e0f013033cf18b82e6964
- routine_interval_coverage_v0.1.csv：52a0ab365dd37a1a9c7aa07f3671d9655a2a70be2af9fa55bcada2871d05f5fd
- ambiguous_boundary_queue_v0.1.csv：ba34393f59499523f81fb0a22e04a8234d77349965243fd0d8782f1e6727e72f
- full_sequence_24fps_frame_index_v0.1.csv：a4171b1c4c4a79a4b11ae6315280c909cc221c6c3308618ea68c3f6da90134f6
- CONTINUOUS_24FPS_AUDIT_SUMMARY_V0.1.1.md：3efe8ca9c7fbe43175d4eb4b03a670d8ce50994b0219dbd149a451c03891a942
- full_sequence_24fps_page_review_log_v0.1.csv：d2c75542eabf274c98af2f5db5b8a6301225b5a0060656df17959f106e0db4bb
- CONTINUOUS_24FPS_AUDIT_MANIFEST_V0.1.1.csv：66c4c3f75965774fb5a4f5f65f6a182609fa268ef5cb003c42d1206828efd276

Manifest含172项文件，逐项回读核验0项缺失或不匹配。

## 9. 证据状态

### VERIFIED
- 新硬切frame12089经相邻帧及全Sequence 24fps page085复核。
- V0.3共107段、106个硬切，区间连续，总帧数10,443。
- 18个优先新区间的24fps接触表已观察一次。
- 128个原拒绝候选已复核；C131修正，其余127个维持非切镜。
- 105页全Sequence 24fps接触表生成、索引完整。
- 本地SOURCE_MANIFEST第19节写入并回读核验。
- 连续24fps审计Manifest 172项文件哈希校验通过。

### OBSERVED_ONCE
- 优先区间18段。
- 全Sequence 1fps概览10页。
- 全Sequence 24fps页面1–20及85。

### PENDING
- S077 whip-pan是否存在隐藏剪辑。
- 全Sequence 24fps页面21–84及86–105的专门视觉审查。
- 89个ROUTINE区间的全帧视觉验收。
- 最终Shot Register冻结。
- 摄影机运动、景别/构图、人物调度、空间轴线、动作/道具/机器人状态链、人工声音听审和AV同步。

## 10. 保护与下一步

- V0.1/V0.2候选审查表、V0.2 Shot Register、V1.0代表帧包均不得覆盖或删除。
- 原片及媒体帧不上传GitHub；GitHub仅保存非媒体研究记录、边界数据和交接。
- V0.3仍为PROVISIONAL，不得冻结。
- 下一步先核验S077 whip-pan，再按页面审查日志继续完成剩余84页的全Sequence 24fps视觉审查；发现新切点则新增V0.4，不覆盖V0.3。
- 本轮未修改main。当前Task分支与main diverged，ahead 105 / behind 411；main的PROJECT_REGISTRY.md尚未登记AIFILM-ANALYSIS-001，本轮不擅自修改main。
