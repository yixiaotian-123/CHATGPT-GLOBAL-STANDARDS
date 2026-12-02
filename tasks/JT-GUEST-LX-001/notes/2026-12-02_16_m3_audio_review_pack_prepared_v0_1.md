# JT-GUEST-LX-001｜2026-12-02｜M3重点音频复核包准备记录 V0.1

- Task ID：JT-GUEST-LX-001
- 嘉宾：雷旭
- 阶段：M3｜拍后素材解析与内容地图
- 当前正式名称：功夫骨雕（USER_CONFIRMED，2026-12-02）
- 本记录状态：REVIEW_PACK_PREPARED / HUMAN_LISTEN_NOT_DONE / FACT_CHECK_OPEN
- 隐私处理：本记录为GitHub治理留痕的脱敏摘要；第三方客户健康经历、身份线索和限制核查音频仅保留在Mac本地任务工作区，不上传本仓库。

## 1. 本轮已完成（VERIFIED）

1. 重新读取当前Project中的《雷旭采访音频_时间码文稿.docx》相关原文段落。
2. 重新读取本地4份Whisper small/CPU重点片段ASR初稿，并与DOCX文本进行逐段差异比对。
3. 从本地原始MP3提取6段内部核听复核音频，保留前后文缓冲；输出格式为48kHz、双声道、192kbps MP3。
4. 对6段音频逐一使用ffprobe核验时长与文件大小；本轮未修改原始MP3。
5. 原始MP3复核SHA-256：`856c5df4b345f887e4f3c98acf17ac88979cdd82757e2095b0483770e4051966`；文件大小462,133,490 bytes，与此前登记一致。

## 2. 本地复核包

本地Mac工作区：
`JT-GUEST-LX-001_雷旭采访校听/02_人工核听复核包_2026-12-02/`

包含6段音频：
- LX-M3-CC-001：00:50:30–00:55:00，专业定义与术语；
- LX-M3-CC-002：01:47:30–01:52:20，武术练习、年份与能力边界；
- LX-M3-CC-003：01:55:23–01:57:30，技术差异与否定词；
- LX-M3-CC-004：02:03:00–02:04:45，名称原声解释；
- LX-M3-CC-005：客户健康个案限制核查片段；
- LX-M3-CC-006：第三方客户故事限制核查片段。

本轮未将音频文件上传GitHub。后两段涉及第三方健康/客户信息，详细内容仅保存在本地受限工作区。

## 3. 文本与ASR差异（非人工核听结论）

- 00:50段：DOCX与ASR在“外公教/五脉功”等词上存在冲突；“脏腑、上医之未病、肌筋膜”等存在ASR误识别风险。
- 01:47段：2018年份、咏春/永春、太极、八段锦、寸劲/寸进、练武/练舞等需人工核听；“开始研究”不能扩大为创业或正式营业年份。
- 01:55段：DOCX与small/CPU ASR均保留“不一样”，此前medium/MPS候选曾漏掉“不”；仍需核对原声完整语义。
- 02:03段：DOCX与ASR对名称解释的字形及上下文存在差异。项目统一名称已由用户明确确认为“功夫骨雕”；原声核听仅用于还原当时措辞，不再决定项目名称。
- 所有上述差异仍未标记为人工听音确认，exact_quote保持空值。

## 4. 第三方信息风险控制

- 本地复核包包含两段限制核查客户个案音频。
- 涉及第三方健康信息、服务结果、家庭身份或客户评价的内容，均不进入公开素材池，除非取得明确授权并完成独立事实核验。
- 不将客户个案作为普遍疗效证明，不将嘉宾自述升级为医疗结论。
- 嘉宾明确要求排除的03:06:37–03:09:58私人话题未提取、未转写，继续硬排除。
- GitHub只记录限制状态与任务指针，不记录客户姓名、诊疗细节、家庭身份或原始音频。

## 5. M3候选片段状态

| Candidate | Source anchor | timecode_status | fact_status | recommended_action |
|---|---|---|---|---|
| LX-M3-CC-001 | 00:50:30–00:55:00 | AUTO_TRANSCRIPT_PENDING_CHECK | PENDING | VERIFY |
| LX-M3-CC-002 | 01:47:30–01:52:20 | AUTO_TRANSCRIPT_PENDING_CHECK | PENDING | VERIFY |
| LX-M3-CC-003 | 01:55:23–01:57:30 | AUTO_TRANSCRIPT_PENDING_CHECK | PENDING | VERIFY |
| LX-M3-CC-004 | 02:03:00–02:04:45 | AUTO_TRANSCRIPT_PENDING_CHECK | PENDING | VERIFY |
| LX-M3-CC-005 | restricted client case | AUTO_TRANSCRIPT_PENDING_CHECK | PENDING | HOLD |
| LX-M3-CC-006 | restricted client story | AUTO_TRANSCRIPT_PENDING_CHECK | PENDING | HOLD |

- source_asset_id尚未在Task正式素材登记表中分配，暂记UNASSIGNED。
- DOCX没有稳定说话人标签，speaker暂记UNCONFIRMED。
- exact_quote保持空值，直到人工听音完成。
- 时间码来自DOCX定位锚点和ASR片段换算，尚未人工对照原始音频校准。
- 产品A/B/C素材归属暂不批准。

## 6. 当前状态与下一步

- `media_integrity=VERIFIED`
- `asr_status=PARTIAL`
- `transcript_docx=READ_VERIFIED`
- `asr_docx_comparison=TEXT_LEVEL_DONE`
- `human_listening=NOT_DONE`
- `timecode_status=AUTO_TRANSCRIPT_PENDING_CHECK`
- `official_project_name=功夫骨雕 / USER_CONFIRMED`
- `workflow_status=M3_REVIEW_PACK_PREPARED_HUMAN_LISTEN_PENDING`
- `approval_status=NOT_SUBMITTED`
- `quality_verdict=PARTIAL / NOT_FINAL`
- `fact_status=OPEN`

下一步：
1. P1四段进行人工核听，记录准确原词、说话人、否定词和真实音频入/出点。
2. 两段限制核查客户个案维持HOLD；无明确业务必要与授权，不进入公开内容。
3. 核听后补齐候选片段事实、上下文、风险和时间码字段。
4. M3完成验收后再进入M4故事发现，不提前写完整脚本。

本记录仅为增量治理留痕，不修改原始MP3、原始DOCX、既有ASR、历史版本或其他Task。
