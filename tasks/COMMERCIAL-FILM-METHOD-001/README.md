# COMMERCIAL-FILM-METHOD-001

- Task ID: COMMERCIAL-FILM-METHOD-001
- Task name: 商业短片参考视频逆向拆解、跨品类方法提炼与导演制作实战验证
- Current ChatGPT Project: 商业短片创作方法研究与实战（用户报告已创建并迁入；本轮未独立核验UI/Sources）
- Target ChatGPT Project: 商业短片创作方法研究与实战（用户报告已设置并运行双对话；证据状态SOURCE_REPORTED）
- Status: ACTIVE / PROJECT_SETUP_USER_REPORTED; UI/SOURCES_READBACK_NOT_INDEPENDENTLY_VERIFIED
- Archive branch: feat/commercial-film-method-handoff-2026-11-25（独立任务分支，未合并main）
- Latest snapshot: tasks/COMMERCIAL-FILM-METHOD-001/snapshots/GLOBAL_HANDOFF_COMMERCIAL-FILM-METHOD-001_2026-11-25_R05.md
- Latest stage: tasks/COMMERCIAL-FILM-METHOD-001/snapshots/STAGE_RECORD_COMMERCIAL-FILM-METHOD-001_2026-11-25_09_AUDIO_AND_REMAINING20_PLANS_R0.1.md
- New-chat package: tasks/COMMERCIAL-FILM-METHOD-001/snapshots/GLOBAL-HANDOFF-COMMERCIAL-FILM-METHOD-001_NEW_CHAT_PACKAGE_2026-11-25_R01.md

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
- S04导演整合R0.1已完成：16/16 ShotContract、16/16 ContinuityContract通过现有validator；A/B两组sequence均0 findings；S04 SkillResult结构验证通过。实际Codex独立Runtime及图像/视频生成尚未执行，不能视为真实视觉质量通过。阶段记录：`tasks/COMMERCIAL-FILM-METHOD-001/snapshots/STAGE_RECORD_COMMERCIAL-FILM-METHOD-001_2026-11-25_02_S04_DIRECTOR_INTEGRATION_R0.1.md`。
- AIFILM工作区有大量未提交修改和未跟踪文件，必须保护。
- Stage03：已建立终局质量标准、现有Skill能力审计及终局能力-Skill映射矩阵R0.1；63份指定范围Skill清单；S04未充分消费S08/S09的真实字段缺口已确认。标准仍PROPOSED。
- Stage04：恢复原视频六层结构，映射36个成片镜头、31段讲解内容，记录可辨情绪弧线并建立17个关键镜头PROPOSED时间轴；S25膏体动作冲突按V1.2-R1明确修订处理。
- Stage05：确认S04 R0.1仅16/36镜，performance与lighting字段为摘要，资产版本绑定为空；建立R0.2整合接口设计、36镜连续性/资产审查、上游字段消费审计。
- Stage06：S04 R0.2候选16镜整合，S09逐镜JSON快照16/16保真，S08原始表格行16/16保留；结构验证通过。
- Stage07：S08 16镜结构化映射、29张源帧及SHA校验、S14/S26-S30镜面审查、20项候选资产身份清单（批准视觉AssetVersion=0）；S04 R0.2.1候选合同16/16结构通过。
- Stage08：纠正S26右食指点涂/左手持管/丈夫画外持镜；S26→S27持镜人未变化；S28保留镜中面部检查语义。S04内部版本0.2.2候选，16/16结构通过。
- Stage08B：S26/S27/S28屏幕空间Blocking SVG完成，XML parse PASS；非比例示意，未做3D/物理验证。
- Stage08C：S14、S29/S30镜面空间审查；S04内部版本0.2.3候选，16/16 Shot/Continuity及两组Sequence均PASS。无真实媒体生成。
- Stage09-2A：从原片提取16kHz mono音轨，本机Whisper small生成33段ASR时间戳及TXT/SRT/TSV/JSON/VTT；与内嵌字幕初核，识别“书梅/淑梅”“喝个饮/合个影”“精力被家庭琐事耗尽”等冲突。ASR不是人工听审，说话人/口型/音乐/环境声未核。
- Stage09-2B：为剩余20镜S01-S11、S17-S19、S31-S36补建S09表演与S08灯光候选；从原片抽取60张代表帧，SHA 60/60通过。候选未运行独立Skill Runtime、未整合进S04、未生成媒体。

## Latest stage record
`tasks/COMMERCIAL-FILM-METHOD-001/snapshots/STAGE_RECORD_COMMERCIAL-FILM-METHOD-001_2026-11-25_09_AUDIO_AND_REMAINING20_PLANS_R0.1.md`

## Next
1. 人工听审ASR冲突片段，确认说话人、准确对白和音效；继续S12-S36声音时间轴。
2. 审核/修订剩余20镜S08/S09候选。
3. 将完整S08/S09字段接入S04，建立36镜ShotContract/ContinuityContract候选并运行现有validator。
4. 完成36镜平台无关图片/视频Prompt母稿。
5. 取得真实产品正反面高清图和明确授权范围后建立正式产品AssetVersion；建立最小人物/服装/场景/道具视觉资产。
6. 选择高风险代表镜头真实生成/拍摄，执行问题诊断、定向修复和复测；最终完成完整成片及跨品类迁移验收。

## Protection
原始视频、V1.2-R1工作簿、S04 R0.1/R0.2历史版本、AIFILM工作区代码/Skill/Schema/Registry/Git、所有未提交成果均保持不变。不得把候选设计或结构验证描述为真实生成通过。
