# COMMERCIAL-FILM-METHOD-001

- Task ID: COMMERCIAL-FILM-METHOD-001
- Task name: 商业短片参考视频逆向拆解、跨品类方法提炼与导演制作实战验证
- Current ChatGPT Project: 商业短片创作方法研究与实战（用户报告已创建并迁入；本轮未独立核验UI/Sources）
- Target ChatGPT Project: 商业短片创作方法研究与实战（用户报告已设置并运行双对话；证据状态SOURCE_REPORTED）
- Status: ACTIVE / PROJECT_SETUP_USER_REPORTED; UI/SOURCES_READBACK_NOT_INDEPENDENTLY_VERIFIED
- Archive branch: feat/commercial-film-method-handoff-2026-11-25（独立任务分支，未合并main）
- Latest snapshot: tasks/COMMERCIAL-FILM-METHOD-001/snapshots/GLOBAL_HANDOFF_COMMERCIAL-FILM-METHOD-001_2026-11-25_R01.md
- Latest stage: tasks/COMMERCIAL-FILM-METHOD-001/snapshots/STAGE_RECORD_COMMERCIAL-FILM-METHOD-001_2026-11-25_03_TERMINAL_STANDARD_AND_SKILL_AUDIT_R0.1.md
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


- 2026-11-25 Stage03：已建立终局质量标准、现有Skill能力审计及终局能力-Skill映射矩阵R0.1；本地文件已回读，GitHub归档分支已写入并回读。63份指定范围Skill清单；S04未充分消费S08/S09的真实字段缺口已确认。该标准为PROPOSED，未冻结。

## Next
1. 完成参考样片知识→制作能力全映射：六层结构、情绪字典/弧线、人物资产、逐镜执行要求。
2. 以新版本修正S04，使每镜真实消费S08/S09完整专业方案，并补齐正式资产版本绑定规则。
3. 核对36镜头完整覆盖与音轨/说话人证据；不把局部16镜等同完整复做。
4. 与COMMERCIAL-FILM-CONTENT-001协作，把已确认的原创商业故事送入终局导演制作链。
5. 完整成片制作与终局验收；不以低复杂度样片替代。
