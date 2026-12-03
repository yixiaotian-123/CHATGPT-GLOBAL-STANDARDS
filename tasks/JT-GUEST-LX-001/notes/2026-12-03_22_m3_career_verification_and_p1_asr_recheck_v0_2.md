# JT-GUEST-LX-001｜M3职业经历核验与P1音频交叉复核 V0.2

- Task ID：JT-GUEST-LX-001
- 嘉宾：雷旭
- 日期：2026-12-03
- 当前ChatGPT执行Project：匠心Talk｜AI内容生产系统·挑战者版
- Task Hub原始登记Project：匠心Talk｜Grok Bot团队建设与能力升级（沿用原登记，不改派）
- 阶段：M3｜拍后素材解析与内容地图
- 状态：PARTIAL_RESEARCH_AND_ASR_CROSSCHECK / NOT_M3_FINAL
- 本记录为增量研究，不覆盖历史档案、原始MP3、原始DOCX、旧A系统状态文件或已有P1版本。

## 1. 本轮实际输入与工具核验

### 原始音频
- 在Mac微信本地文件区找到原始《雷旭采访音频.mp3》；原始文件只读。
- SHA-256：`856c5df4b345f887e4f3c98acf17ac88979cdd82757e2095b0483770e4051966`，与2026-12-02记录一致。
- ffprobe：MP3、48kHz、双声道、320kbps、03:12:33.336、462,133,490 bytes。
- 外置盘`/Volumes/日常素材盘`当前未挂载；本轮未向外置盘写入任何文件。

### P1微片段与ASR
- 从原始MP3只读派生重新生成8段P1微片段，时间范围与2026-12-02_17记录一致，总时长332秒；每段ffprobe时长正确，SHA-256校验8/8通过。
- 临时工作目录位于Mac的`/tmp/JT-GUEST-LX-001_P1_2026-12-03`，不是永久任务档案；本轮未把音频片段写入GitHub。
- Whisper small：完成8/8段ASR。
- Whisper medium：复核P1M-01、P1M-04；另将P1M-01扩展为55秒片段复核。
- 扩展片段P1M-01_EXT-55s：55秒，SHA-256=`83ed1625f759173348b0fac9c462371f4aadc6d6ac53450976c7726c12b87114`。
- ASR是自动转写交叉检查，不是人工听音；GPT没有声称自己完成了人工听觉核验。所有精确原词、说话人和源时间码仍按P1人工核听门禁处理。

## 2. P1争议词交叉复核结果

| 片段/源时间范围 | 用户听音回填 | DOCX文本 | 本轮ASR交叉检查 | 当前判断 |
|---|---|---|---|---|
| P1M-01 00:51:15–00:51:45（扩展至00:52:10） | “外公教给我” | 采访者提问含“哪一些是外公教的”；嘉宾回答转写为“五脉功教给我比较多的运用就是内在，比如说脏腑……” | Whisper medium及55秒扩展段支持“外公教给我比较多的运用就是内在”；small在30秒短片尾部不稳定 | 用户听音与medium支持“外公”，DOCX写“五脉功”，存在实质转写冲突；“脏腑”由DOCX支持，ASR识别不稳定。需保留冲突，不静默改写DOCX |
| P1M-02 00:52:55–00:53:27 | “所谓中医讲的是上医之未病” | DOCX写“上医之未必” | Whisper small该句识别不可靠 | 以用户听音报告记录“上医之未病”；完整逐字句和源时间码仍待人工复核 |
| P1M-03 00:53:55–00:54:43 | 用户确认“咏春” | DOCX写咏春、太极，并写“练舞的过程” | Whisper small支持咏春/太极，转写为“练舞” | 咏春、太极可作为来源交叉支持；“练舞/练武”仍待核 |
| P1M-04 01:49:00–01:49:22 | 用户听音记为“2018年那时候研究骨雕” | DOCX写“2018年那时候我就研究古雕” | Whisper medium与small均倾向“古雕” | “骨雕/古雕”同音，音频不能单独决定汉字；正式项目名称已由后段解释及用户确认定为“功夫古雕”。2018年研究对象的书写仍待嘉宾确认，不得推导为创业/开业年份 |
| P1M-05 01:50:35–01:51:18 | 用户确认“寸劲” | DOCX写“寸进” | Whisper small识别为“寸劲” | “寸劲/寸进”同音；结合咏春语境支持“寸劲”，但精确字形仍按用户听音报告记录，不冒充GPT人工听音 |
| P1M-06 01:51:38–01:52:04 | 用户简写为“咏春八段锦” | DOCX分别提及咏春、太极、八段锦；嘉宾说“咏春跟八段锦我现在都还蛮熟练的” | Whisper small也分段识别为咏春、八段锦、太极 | 不是一个名为“咏春八段锦”的组合；应分别记录咏春、八段锦，另有太极。熟练程度只是嘉宾自评 |
| P1M-07 01:55:20–01:56:28 | 用户确认“中国功夫用的是巧劲” | DOCX明确“巧劲”“四两拨千斤” | Whisper small支持巧劲和“四两拨千斤” | 表达有DOCX及ASR交叉支持；仍是嘉宾方法理念，不构成医学效果或技术优越性的独立证明 |
| P1M-08 02:03:20–02:04:23 | 用户确认“古代的古，古雕” | DOCX先有“古代的骨”，随后自我纠正为“古代的古古雕” | Whisper small多次识别“古代的古，古雕” | 正式项目名称：**功夫古雕**；此项用户确认，旧“功夫骨雕”正式名称记录已被更正 |

## 3. 职业经历与时间线复核

以下为采访DOCX中的嘉宾自述，不等于外部独立证明：

| 时间码 | 文稿内容 | 当前可支持的结论 |
|---|---|---|
| 00:15:54 | “创业之前我其实是在一个民营医院里面做管理的岗位” | 创业前曾在民营医院任管理岗位；岗位名称、机构、日期未提供 |
| 00:49:53–00:50:38 | 曾到民营企业工作，较少亲自动手，后来走向管理企业/科室/医院；随后表示自己更适合做匠人 | “技术体系—管理路径—重新回到亲手实践”是有采访依据的故事线索 |
| 01:49:08 | “我在外科也待过很多年嘛” | 嘉宾自述有多年外科工作经历；未说明岗位、医院、年限和执业身份 |
| 02:17:34 | “我在外科待过好几年嘛” | 第二处独立自述支持其有外科工作经历；仍未说明具体岗位 |
| 02:21:55–02:22:34 | 回顾运营民营企业、在公立医院运营科室，以及团队管理经验 | 支持其企业/医院科室运营管理经历；不自动证明医生职称或临床执业资格 |

用户补充：雷旭此前是医生，在医院工作。当前记录为：
- doctor_status=USER_REPORTED
- surgery_experience=DOCX_SELF_REPORT_AT_01_49_AND_02_17
- hospital_management=DOCX_SELF_REPORT_AT_00_15_00_49_AND_02_21
- exact_hospital=UNKNOWN
- clinical_or_management_role=NOT_VERIFIED
- department_title=NOT_VERIFIED
- employment_dates=NOT_VERIFIED
- medical_license/title=NOT_VERIFIED

### 福建省卫健委公开名单线索（身份未绑定）

1. 福建省卫健委2023年度中医医术确有专长人员医师资格考核“报名审核通过名单”中，厦门地区第417项出现同名“雷旭”。该名单类别为“一般情况多年实践人员”。这是报名审核通过名单，不是考核合格名单，也不等同于医师执业注册；没有身份证明或嘉宾本人确认，不能认定为本嘉宾。
   - 官方来源：https://wjw.fj.gov.cn/jggk/csxx/zyyglcszyyglj/yzgl/202310/P020231031559013549912.pdf#page=13

2. 对照福建省卫健委公布的2023年度医师资格考核合格人员名单PDF全文检索，未检索到“雷旭”同名记录。
   - 官方来源：https://wjw.fujian.gov.cn/xxgk/zfxxgkzl/zfxxgkml/wszh/zyzy/202312/P020231227599504848343.pdf

3. 对照福建省卫健委公布的2024—2025年度医师资格考核合格人员名单PDF全文检索，未检索到“雷旭”同名记录。
   - 官方来源：https://wjw.fujian.gov.cn/xxgk/fgwj/zxwj/202508/P020250827420810206123.pdf

以上公开检索只能形成身份核验线索，不能证明嘉宾未持有其他路径取得的医师资格，也不能证明2023名单同名者就是嘉宾。不得据此写“考核未通过”或“无执业资格”。

## 4. 故事研究影响（仍为PROPOSED）

1. **管理路径到亲手做匠人**：00:49:53–00:50:38已有清楚的自述转折，是目前最具体的职业选择线索。
2. **外公与传承动机**：00:40:48–00:43:43有童年跟随外公、受其调养、观察诊断和配药、传承动机等素材；只能作为嘉宾家庭经历自述，不把外公医术或疗效当作独立医学事实。
3. **外科经历、人体美学与传统功夫进入古雕方法**：01:49、01:55等段落可研究其专业方法形成；需先厘清外科岗位、人体美学研究与古雕方法的真实关系。

三条驱动力不同，不平均拼接；方向未批准，不写完整旁白或脚本。

## 5. 医疗、第三方与隐私门禁

- 涉及客户疾病、手术、化疗、复发等个案：继续HOLD，须核实事实、医疗主张、第三方身份和授权。
- 涉及客户疼痛处理及工作恢复等个案：继续HOLD，须核实事实、过程、结果和授权。
- 03:06:37–03:09:58嘉宾明确要求排除的私人话题：继续EXCLUDE。
- 嘉宾个人家庭健康经历不等于医疗效果证明。
- 不把“骨骼维护/维养”“巧劲”“四两拨千斤”改写成治疗、复位、治愈或保证效果。

## 6. A系统历史状态冲突（只观察，不修改）

本轮只读观察到旧A系统本地镜像的`AI_HANDOFF_SNAPSHOT.md`、`state.json`和`04_trackB_timeline.edl`仍包含旧名称“功夫骨雕”、未经当前B系统核验的身份/疗效表述，以及对03:06:37–03:09:58排除话题的历史轨道引用。该状态与当前挑战者Project的事实/隐私门禁冲突。
- A系统原Project Instructions、Sources、Bot、Routine、权限和原始状态文件均未修改。
- B系统不导入这些旧轨道或旧身份表述。
- 如需修订A系统，必须作为独立授权任务处理。

## 7. 项目与同步边界

- Task ID继续沿用JT-GUEST-LX-001。
- Task Hub原始登记仍属Project A；当前聊天在独立挑战者Project B中继续同一嘉宾Task，不改派、不合并Project。
- Mac TaskHubMirror本地仓库观察到HEAD为`b11d75238bcdc471652693ebd469fb524559c709`且工作区clean；GitHub main已有更新提交，故本地Mirror未同步。本轮未执行pull/fetch或修改本地Mirror。
- 外置盘未挂载；P1派生片段和ASR仅在临时目录，未声称本地永久归档完成。

## 8. 当前状态与下一步

- official_project_name=功夫古雕 / USER_CONFIRMED
- original_mp3_integrity=VERIFIED / HASH_MATCH
- p1_asr_small=8_OF_8_COMPLETE
- p1_asr_medium=P1M01_AND_P1M04_PLUS_EXTENDED_P1M01_COMPLETE
- p1_user_listening=PARTIAL / USER_LISTENED_REPORT
- p1_full_human_listening=NOT_COMPLETE
- timecode_status=AUTO_TRANSCRIPT_PENDING_CHECK
- career_experience=DOCX_SELF_REPORT_PLUS_USER_REPORT
- medical_credentials=NOT_VERIFIED
- 2018_term=USER_HEARD_骨雕 / DOCX_AND_ASR_古雕 / HOMOPHONE_DISCREPANCY_RETAINED
- third_party_health_cases=HOLD
- excluded_private_segment=EXCLUDE
- m4_story_hypotheses=PROPOSED
- fact_status=OPEN
- workflow_status=M3_PARTIAL_AUDIO_RECHECKED_CAREER_RESEARCH_UPDATED_FACT_MATRIX_DRAFT
- approval_status=NOT_SUBMITTED
- quality_verdict=PARTIAL / NOT_FINAL

下一步优先：
1. 确认雷旭曾任医生的具体医院、临床/管理岗位、科室、职称及工作年份；如用户无法提供，形成嘉宾定向确认问题。
2. 请嘉宾确认2018年“研究古雕/骨雕”具体指什么、是否为研究起点，以及与创业/正式营业时间的区别。
3. 请嘉宾确认00:51:43附近“外公教给我”与DOCX“五脉功教给我”的差异。
4. 补齐P1M-03、05、06、07、08完整人工核听及精确时间码；已有用户回填仍不等于整段通过。
5. 完成医疗/第三方案例事实与授权审查，再决定M3是否通过。M3通过前不进入M4定稿。

