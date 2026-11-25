# COMMERCIAL-FILM-METHOD-001

- Task ID: COMMERCIAL-FILM-METHOD-001
- Task name: 商业短片参考视频逆向拆解、跨品类方法提炼与导演制作实战验证
- Current ChatGPT Project: 商业短片创作方法研究与实战（用户报告已创建并迁入；本轮未独立核验UI/Sources）
- Target ChatGPT Project: 商业短片创作方法研究与实战（用户报告已设置并运行双对话；证据状态SOURCE_REPORTED）
- Status: ACTIVE / PROJECT_SETUP_USER_REPORTED; UI/SOURCES_READBACK_NOT_INDEPENDENTLY_VERIFIED
- Archive branch: feat/commercial-film-method-handoff-2026-11-25（独立任务分支，未合并main）
- Latest snapshot: tasks/COMMERCIAL-FILM-METHOD-001/snapshots/GLOBAL_HANDOFF_COMMERCIAL-FILM-METHOD-001_2026-11-25_R04.md
- Latest stage: tasks/COMMERCIAL-FILM-METHOD-001/snapshots/STAGE_RECORD_COMMERCIAL-FILM-METHOD-001_2026-11-25_08B_SCREENSPACE_BLOCKING_DIAGRAM.md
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

- 2026-11-25 Stage04：已回到两段原视频及V1.0/V1.2-R1工作簿，恢复原视频六层结构，映射36个成片镜头、31段讲解内容，记录可辨情绪弧线并建立17个关键镜头PROPOSED时间轴；S25膏体动作冲突按V1.2-R1明确修订处理。详细文件：`tasks/COMMERCIAL-FILM-METHOD-001/artifacts/REFERENCE_METHOD_PRODUCTION_MAPPING_R0.1.md`。Excel交付件已在对话提供下载，未声称已部署到Project Sources。

- 2026-11-25 Stage05：只读复核AIFILM S08/S09与contracts.py/continuity.py，发现S04 R0.1的16/16 performance与lighting仅保留摘要字段，16/16资产版本绑定为空；S04仅覆盖36镜头中的16镜，其余20镜无上游S08/S09计划。已在本Task目录建立R0.2整合接口设计、36镜头连续性/资产审查、上游字段消费审计，均已回读；三份文件归档于本分支artifacts目录并逐份回读。未修改AIFILM工作区、Skill、Schema、Registry或Git状态。Stage05快照：`tasks/COMMERCIAL-FILM-METHOD-001/snapshots/STAGE_RECORD_COMMERCIAL-FILM-METHOD-001_2026-11-25_05_S04_R0.2_INTEGRATION_DESIGN_R0.1.md`。

- Stage06候选合同归档：原始JSON本地467,437 bytes；GitHub采用gzip+base64四段归档（part01–part04）及manifest，逐段回读一致。原先一次性写入的截断文件已删除。原始JSON SHA-256：`4473533db839f88f0a7b874ff70ab86619f963f41549fb02c0ed9343cdb4409f`；gzip SHA-256：`20c2cee68be0a485124a6203358e4fab0d67fe76cb57a0b9fcf54ccaee57fd92`。

- 2026-11-25 Stage07：S08 16镜Markdown灯光行结构化映射并保留源行；原片29帧抽取及SHA校验；S14/S26-S30镜面审查；20项候选资产身份登记（无批准AssetVersion）；生成S04 R0.2.1候选合同，16/16 Shot/Continuity及两组Sequence结构验证通过。无实际媒体生成。Stage07报告与镜面审计已归档；R02交接快照已归档。候选合同及S08/资产/源帧Manifest使用gzip+base64分段归档，并提供SHA清单。

## Next
1. 扩展S14、S29/S30镜面与空间审查。
2. 取得真实产品正反面高清图和明确授权范围，之后才建立产品AssetVersion。
3. 建立最小必要人物/服装/镜面/场景视觉资产。
4. 为剩余20镜分批补齐S09/S08，扩展完整36镜S04。
5. 资产批准后，以明确模型/版本测试高风险镜面镜头。

- 2026-11-25 Stage08：复核原片与V1.2-R1，纠正S26右食指点涂/左手持管/丈夫画外持镜；S26→S27持镜人未变化；S28保留镜中面部检查语义。S04内部版本0.2.2候选，16/16 Shot/Continuity通过。报告、纠错审计及Stage08快照已归档。
- 2026-11-25 Stage08B：完成S26/S27/S28屏幕空间Blocking SVG（XML parse通过；非比例、非3D测量图）。SVG、Stage08B记录、R04交接快照已归档；S04纠错候选6段压缩归档和manifest已刷新并回读。

- 2026-11-25 Stage08B：S26/S27/S28屏幕空间Blocking SVG完成，XML parse PASS；非比例示意，未做3D/物理验证。
- 2026-11-25 Stage08C：重审S14/S29/S30。S14独立圆角矩形镜，holder/mount unknown；S29镜中妻子局部在右，握镜手不在画面；S30丈夫左、妻子右，丈夫一手举镜，解剖学左右未知。S04内部版本0.2.3候选，16/16 Shot/Continuity及两组Sequence均PASS；候选6段归档及manifest已刷新并回读。