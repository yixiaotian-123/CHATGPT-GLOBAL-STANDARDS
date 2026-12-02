# JT-GUEST-LX-001｜2026-12-02｜P1争议词微片段与人工核听表准备 V0.1

- Task ID：`JT-GUEST-LX-001`
- 嘉宾：雷旭
- 阶段：M3｜拍后素材解析与内容地图
- 正式项目名称：功夫骨雕（USER_CONFIRMED）
- 状态：`P1_MICROCLIPS_PREPARED / SHA256_VERIFIED / HUMAN_LISTEN_PENDING / M3_NOT_PASSED`

## 1. 本轮新增本地成果

本地Mac工作区：
`JT-GUEST-LX-001_雷旭采访校听/03_P1争议词微片段_2026-12-02/`

新增：
- 8段P1争议词微片段，合计5分32秒；
- `SHA256SUMS.txt`；
- `P1人工核听记录表_V0.1.md`，逐段列出DOCX候选、ASR候选、需确认的原词、说话人、否定词和音频入/出点。

微片段时间范围：
- 00:51:15–00:51:45：五脉功/外公教、脏腑；
- 00:52:55–00:53:27：“上医之未必”疑点；
- 00:53:55–00:54:43：肌筋膜、咏春、练舞/练武；
- 01:49:00–01:49:22：2018年研究时间线；
- 01:50:35–01:51:18：咏春、寸进/寸劲、扶正；
- 01:51:38–01:52:04：功法熟练程度自评；
- 01:55:20–01:56:28：“又/有不一样”、否定词与巧劲；
- 02:03:20–02:04:23：名称解释原声。

## 2. 派生音频完整性验证（VERIFIED）

- 8段均从原始MP3只读母版派生生成。
- 每段均为48kHz、双声道、192kbps MP3。
- 时长依次为30、32、48、22、43、26、68、63秒；合计332秒（5分32秒）。
- `shasum -a 256 -c SHA256SUMS.txt`：8段全部OK。
- 原始MP3 SHA-256仍为：`856c5df4b345f887e4f3c98acf17ac88979cdd82757e2095b0483770e4051966`。
- 原始MP3未修改；此前6段长复核片段和4份ASR初稿均保留。

## 3. 人工核听状态（NOT DONE）

- GPT当前Remote文件读取接口不能实际听辨音频；本轮未声称完成人工核听。
- 8段微片段仅为便于人工复核的派生素材；DOCX/ASR差异仍是候选，不是最终原话。
- `exact_quote`、`speaker`、人工核准入/出点均保持空值/未确认。
- 不将任何P1片段标记为`HUMAN_LISTEN_VERIFIED`。
- 正式项目名称“功夫骨雕”已由用户确认；02:03附近原声只核对当时措辞，不重新决定正式名称。

## 4. 风险与保护

- P0客户健康个案与P2长者客户故事不在本次微片段包内，继续HOLD；无独立证据及明确授权前不进入公开素材池。
- 03:06:37–03:09:58嘉宾明确要求排除的私人话题不提取、不转写、不公开。
- 不把嘉宾对技术差异的描述写成已证实的技术优越性或疗效结论。
- 不把2018年“研究”扩大成创业、成立公司、正式营业或商业化年份。
- 不把功法自我评价扩大成师承、段位、认证或教练资格。
- 原始MP3、原始DOCX、原ASR及既有历史版本均只读保留。

## 5. 当前状态与下一步

- `media_integrity=VERIFIED`
- `p1_microclips=8_FILES_HASH_VERIFIED`
- `review_sheet=WRITTEN_AND_READ_BACK`
- `human_listening=NOT_DONE`
- `timecode_status=AUTO_TRANSCRIPT_PENDING_CHECK`
- `fact_status=OPEN`
- `workflow_status=M3_REVIEW_PACK_PREPARED_P1_MICROCLIPS_READY_HUMAN_LISTEN_PENDING`
- `approval_status=NOT_SUBMITTED`
- `quality_verdict=PARTIAL / NOT_FINAL`

下一步：由人类核听人按本地记录表播放8段微片段，填写准确原词、说话人及原始音频入/出点；GPT再依据回填结果完成M3事实/上下文/风险矩阵。人工核听与M3验收通过前，不进入M4最终故事路线与完整脚本。
