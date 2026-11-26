# COMMERCIAL-FILM-METHOD-001

- Task ID: COMMERCIAL-FILM-METHOD-001
- Task name: 商业短片参考视频逆向拆解、跨品类方法提炼与导演制作实战验证
- Current ChatGPT Project: 商业短片创作方法研究与实战（用户报告已创建并迁入；本轮未独立核验UI/Sources）
- Target ChatGPT Project: 商业短片创作方法研究与实战（用户报告已设置并运行双对话；证据状态SOURCE_REPORTED）
- Status: ACTIVE / S04_R0.6_PROMPT_MASTER_CANDIDATE / SEEDANCE_2.5_SELECTED_BY_USER / ADAPTATION_PENDING / NO_GENERATION
- Archive branch: feat/commercial-film-method-handoff-2026-11-25（独立任务分支，未合并main）
- Latest local stage: `STAGE_RECORD_STAGE10_4_SEEDANCE_2_5_MODEL_SELECTION_2026-11-25.md`
- Latest GitHub stage: `tasks/COMMERCIAL-FILM-METHOD-001/snapshots/STAGE_RECORD_COMMERCIAL-FILM-METHOD-001_2026-11-25_14_SEEDANCE_2.5_MODEL_SELECTION.md`
- Latest GitHub Prompt master report: `tasks/COMMERCIAL-FILM-METHOD-001/snapshots/S04_R0.6_PROMPT_MASTER_REVIEW_REPORT_2026-11-25.md`
- Latest model decision: Seedance 2.5 selected by user on 2026-11-25; model adaptation and generation not yet done.
- Latest model decision: Seedance 2.5 selected by user on 2026-11-25; model adaptation and generation not yet done.
- Previous Stage09-2 record: `tasks/COMMERCIAL-FILM-METHOD-001/snapshots/STAGE_RECORD_COMMERCIAL-FILM-METHOD-001_2026-11-25_09_AUDIO_AND_REMAINING20_PLANS_R0.1.md`
- Latest global handoff snapshot: R05 remains historical; a new R06 snapshot has not yet been created.

## Objective
以真实商业参考视频为样本，逆向拆解故事、人物、表情、情绪、动作、场景、道具、产品、构图、摄影、灯光、光影、声音与剪辑；提炼跨品类可迁移机制，复用已有专业Skill，并以真实拍摄/AI生成结果验证质量。

## Independent task split
- 本Task：参考片逆向分析、导演/视觉制作方法、Skill协同和实战验收。
- Related Task COMMERCIAL-FILM-CONTENT-001：商业目标、受众、内容框架、故事和文案。独立维护，不共用交接文件。
- AIFILM-专业Skill项目仍是独立能力项目，不合并。

## Actual status
- Project迁移包R0.1已生成并通过ZIP完整性测试。
- 用户报告目标Project、Project Instructions、Sources及双对话分工均已设置；本轮未独立复核ChatGPT UI和Sources回读，状态SOURCE_REPORTED。
- AIFILM S08/S09文件存在，2026-11-25重跑项目validator均返回True。
- S04 R0.1导演整合：16/16 ShotContract、16/16 ContinuityContract通过；A/B两组sequence 0 findings。实际生成质量未验证。
- Stage03：终局质量标准、现有Skill能力审计及能力-Skill映射矩阵R0.1；指定范围63份Skill清单；S04未充分消费S08/S09字段缺口已确认。标准仍PROPOSED。
- Stage04：恢复原视频六层结构，映射36个成片镜头、31段讲解内容，建立17个关键镜头PROPOSED时间轴；S25膏体动作冲突按V1.2-R1明确修订处理。
- Stage05：确认S04 R0.1仅16/36镜，performance与lighting字段为摘要，资产版本绑定为空；建立R0.2整合接口设计、36镜连续性/资产审查、上游字段消费审计。
- Stage06：S04 R0.2候选16镜整合，S09逐镜JSON快照16/16保真，S08原始表格行16/16保留；结构验证通过。
- Stage07：S08 16镜结构化映射、29张源帧及SHA校验、S14/S26-S30镜面审查、20项候选资产身份清单（批准视觉AssetVersion=0）；S04 R0.2.1候选合同16/16结构通过。
- Stage08：纠正S26右食指点涂/左手持管/丈夫画外持镜；S26→S27持镜人未变化；S28保留镜中面部检查语义。S04内部版本0.2.2候选，16/16结构通过。
- Stage08B：S26/S27/S28屏幕空间Blocking SVG完成，XML parse PASS；非比例示意，未做3D/物理验证。
- Stage08C：S14、S29/S30镜面空间审查；S04内部版本0.2.3候选，16/16 Shot/Continuity及两组Sequence均PASS。无真实媒体生成。
- Stage09-2A：从原片提取16kHz mono音轨，本机Whisper small生成33段ASR时间戳及TXT/SRT/TSV/JSON/VTT；与内嵌字幕初核，识别“书梅/淑梅”“喝个饮/合个影”“精力被家庭琐事耗尽”等冲突。ASR不是人工听审，说话人/口型/音乐/环境声未核。
- Stage09-2B：为剩余20镜S01-S11、S17-S19、S31-S36补建S09表演与S08灯光候选；从原片抽取60张代表帧，SHA 60/60通过。候选未运行独立Skill Runtime。
- Stage09-3 / S04 R0.3：整合全部36镜，9个Sequence；ShotContract 36/36 PASS、ContinuityContract 36/36 PASS、Sequence 9/9 PASS、0 findings；候选SHA-256：`fe5ba85ee9b8aab700bf44807e3aca832e2cad2b70508dacc25abd44d6acefb9`。
- Stage10-1 / S04 R0.4：完成36镜导演级首轮审查，40项定向修订；纠正S34/S35 sequence_id、移除S36推近指令跨镜污染、弱化无证据心理/功效判断、明确S01局部人物身份依据、修订S28镜面焦点边界和S34镜子持有人描述。ShotContract 36/36 PASS、ContinuityContract 36/36 PASS、Sequence 9/9 PASS、0 findings；sequence IDs 36/36对齐，camera-motion跨镜污染0。R0.4 SHA-256：`ba359fd714de38a61bacf1fc4992d7283b66e4bdf9817d0cf6674bb2979a137d`。该阶段仍未冻结、未运行生成。
- Stage10-2 / S04 R0.5 Blocking：完成21/21优先镜头独立Blocking章节，涵盖S06–S11、S14、S17–S19、S26–S36。已核验双镜资产分离、S26→S27切镜持镜者揭示、S28本体脸近景、S30屏幕左右、Wardrobe B时间跳跃、S36锁定静物、产品AssetVersion门槛及UNKNOWN标记均PASS。R0.5 SHA-256：`238f7271321fa8cd7006e88b71dd32c80c5aa69c04a78676cfb10022fe425036`。仍为候选，未冻结、未生成。
- Stage10-3 / S04 R0.6：36/36镜头静态图片Prompt、36/36视频Prompt、36/36验收标准，共72条平台无关母稿；21镜采用R0.5独立Blocking，另15镜采用R0.4合同派生保守Blocking。S08灯光覆盖36镜：16镜结构化映射+20镜专表。Validator全部PASS。R0.6 SHA-256：`5a800384ede880234ce4eb7226eeaab630593c8cc64a2939d34dc0f8800e0aae`。未进行模型适配或真实生成。
- 正式批准AssetVersion仍为0；产品实物高清图、产品身份、授权范围未核实。音轨人工听审未完成。真实生成与视觉质量验证未完成。

## Latest stage
`tasks/COMMERCIAL-FILM-METHOD-001/snapshots/STAGE_RECORD_COMMERCIAL-FILM-METHOD-001_2026-11-25_13_S04_R0.6_PROMPT_MASTER.md`

## Latest Prompt master report
`tasks/COMMERCIAL-FILM-METHOD-001/snapshots/S04_R0.6_PROMPT_MASTER_REVIEW_REPORT_2026-11-25.md`

## Next
1. 选择用户实际可用的生成模型及版本，完成模型适配；不要虚构模型专属语法/参数。
2. 对S14、S26–S30、S17/S19、S35、S36等高风险镜头进行小批静帧与视频生成测试，真实审图、诊断、修复和复测。
3. 获取真实产品图及明确第三方上传授权后建立正式AssetVersion；此前不向外部模型平台上传真实产品图。
4. 并行完成人工音轨听审、说话人和口型核验；ASR不作为最终逐字稿。
5. 完成完整成片及非护肤品类实战迁移验证。

## Protection
原始视频、V1.2-R1工作簿、S04 R0.1/R0.2历史版本、AIFILM工作区代码/Skill/Schema/Registry/Git及所有未提交成果保持不变。不得把候选设计或结构验证描述为真实生成通过。


## Model selection update — 2026-11-25
- User selected Seedance 2.5.
- Official capability details and account availability remain UNVERIFIED.
- Next: verify official/current Seedance 2.5 capability, adapt R0.6 without overwriting it, and begin small-batch real generation.
- New stage: `tasks/COMMERCIAL-FILM-METHOD-001/snapshots/STAGE_RECORD_COMMERCIAL-FILM-METHOD-001_2026-11-25_14_SEEDANCE_2.5_MODEL_SELECTION.md`
- Latest handoff: `tasks/COMMERCIAL-FILM-METHOD-001/snapshots/GLOBAL_HANDOFF_COMMERCIAL-FILM-METHOD-001_2026-11-25_R08.md`
- New-chat package: `tasks/COMMERCIAL-FILM-METHOD-001/snapshots/NEW_CHAT_PACKAGE_COMMERCIAL-FILM-METHOD-001_2026-11-25_R02.md`


## Latest handoff (2026-11-26)
- Latest full snapshot: `tasks/COMMERCIAL-FILM-METHOD-001/snapshots/GLOBAL_HANDOFF_COMMERCIAL-FILM-METHOD-001_2026-11-26_R09.md`
- Latest new-chat takeover package: `tasks/COMMERCIAL-FILM-METHOD-001/snapshots/NEW_CHAT_TAKEOVER_PACKAGE_COMMERCIAL-FILM-METHOD-001_2026-11-26_R03.md`
- Stage record: `tasks/COMMERCIAL-FILM-METHOD-001/snapshots/STAGE_RECORD_COMMERCIAL-FILM-METHOD-001_2026-11-26_15_NEW_CHAT_HANDOFF_R09.md`
- Current model: Seedance 2.5 selected by user; adaptation and actual generation not started.
