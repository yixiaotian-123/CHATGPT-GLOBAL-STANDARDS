# Pass15A-02｜临时镜头段S001–S040代表帧抽样审计 V0.1

- **Task ID:** AIFILM-ANALYSIS-001
- **所属Project:** AI影视专业 Skill 体系建设
- **日期:** 2026-12-01（Asia/Singapore）
- **状态:** S001_S040_REPRESENTATIVE_STILLS_GENERATED / OBSERVED_ONCE / LOW_CONFIDENCE / FULL_24FPS_INTERVAL_AUDIT_PENDING
- **分支:** feat/aifilm-analysis-001-bootstrap-2026-11-27

## 1. 前置依据

本阶段承接本地PASS15A-02_CANDIDATE_REVIEW既有成果：
- 232个多阈值候选事件已完成一次静态候选分类（104确认、128排除，OBSERVED_ONCE）。
- 额外补入frame11840和frame13795两个漏检边界。
- SHOT_REGISTER_V0.2_PROVISIONAL.csv包含106个连续临时镜头段，区间[3669,14112)。
- 该V0.2镜头表仍为PROVISIONAL；完整连续24fps区间审计尚未完成。

## 2. 本轮方法

对S001–S040每个临时镜头段，从原片抽取：
1. start_frame_inclusive
2. mid_frame = floor((start + end_exclusive - 1) / 2)
3. end_frame_exclusive - 1

按每10段生成一张三列接触表，另建source frame索引。此方法只检查代表帧的视觉一致性，不等同于播放整段。

## 3. 本轮新增文件

本地目录：
~/Downloads/AIFILM-ANALYSIS-001/Pass15_Tears_of_Steel/Pass15A-02_CANDIDATE_REVIEW/interval_audit_v0.1/

- interval_audit_register_v0.1.csv：40行，S001–S040。
- interval_audit_shots_001_010.jpg及索引。
- interval_audit_shots_011_020.jpg及索引。
- interval_audit_shots_021_030.jpg及索引。
- interval_audit_shots_031_040.jpg及索引。

S021–S030：
- 图片SHA-256：ffdaeef1320db7510e8750a58347b8a927ebba313078438292be8d991433d23c
- 索引SHA-256：27d1e36e458fc37a8df86be28f31f41412bc396da54bc13f2b63c8ef5c5ee31b

S031–S040：
- 图片SHA-256：bd451daed8439d857130108351ad35053f700dd0b7facb8f481bf8e53510aefa
- 索引SHA-256：a167e8b41a4959253055d996427a69f4baab7ecbe411ab87f3c10f79c391d9d3

审查表SHA-256：6f63f59439f627d2e4a5ee8f2418bbb34bbeda6e93c0e76982514692f158045d

本地SOURCE_MANIFEST.md已新增第16节并回读；更新后SHA-256：
633aa1b8b0b415be9a1a266752ccc73c31782471cb836f2657710ba4962f69d2

## 4. 观察结果与限制

本轮观察S021–S040两张接触表。代表帧未显示明显与V0.2临时边界相矛盾的视觉变化；但这只是三个静态帧，不足以排除镜头内部短切、遮挡转场或其他快速变化。

S001–S040审查表中的40段均标记：
- sample_review_status=OBSERVED_ONCE
- sample_finding=NO_OBVIOUS_BOUNDARY_CONTRADICTION_IN_THREE_SAMPLED_STILLS
- confidence=LOW
- full_interval_24FPS_audit=PENDING

## 5. 下一步

- 继续S041–S060代表帧抽样。
- 随后S061–S080、S081–S100、S101–S106。
- 代表帧抽样完成后，按长镜头、短镜头、动作密集段、跨空间段和低差异段安排连续24fps检查。
- 任何发现的切点都要保留原证据并新建Shot Register版本，不覆盖V0.2。
- 不以静态代表帧审查结果冻结最终Shot Register。
