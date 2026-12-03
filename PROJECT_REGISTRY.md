# 项目与任务注册表
**版本：** 1.4.47  
**更新日期：** 2026-12-03

本文件只登记已知且有证据的项目。未确认的仓库、Task ID、目录不作推断。

| 项目 | Project / Repository | Task ID | 用途 | 当前状态 |
|---|---|---|---|---|
| 匠仓文化｜非遗故事化内容系统建设 | ChatGPT Project：匠仓文化｜独立商业影像品牌与AI制作体系建设；项目专属仓库：[jiangcang-heritage-content-system](https://github.com/yixiaotian-123/jiangcang-heritage-content-system)（PRIVATE，项目文档/架构/原型/源码）；Task Hub：`yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`（PUBLIC，仅治理/登记/非敏感交接） | `JCH-CULTURE-CONTENT-SYSTEM-001` | 匠仓中国文化/非遗故事内容系统建设；先建可运行系统，再以真实案例验证 | ACTIVE / FIX01_ACCEPTED / FIX02_ACCEPTED / FIX03_ACCEPTED / FIX04_ACCEPTED / FIX05_AUDIT_COMPLETE / FIX05_DESIGN_PROPOSED / WAITING_USER_DECISION / NO_CODE_CHANGES / NO_DATABASE_ACCESS / SOURCE_UNCOMMITTED_NOT_PUSHED / NO_PRODUCTION_DEPLOYMENT。Fix-05迁移与版本关联审计已完成，推荐director_production_freeze_id引用freezes.id，并先建立user_version版本迁移器；等待用户批准，未修改源码/Schema/数据库。真实SQLite未访问。 |
| 全局任务交接中枢｜GLOBAL-HANDOFF-OPS | ChatGPT Project；沿用共享治理仓库，不代表项目专属仓库 | GLOBAL-HANDOFF-OPS-001 | 全局交接中枢运行能力审计与闭环完善 | ACTIVE / ACCOUNT-WIDE ROLLOUT IN PROGRESS。当前Project的GitHub动态读取、Task识别、逐轮增量写入与回读VERIFIED；GitHub App为GLOBAL/ENABLED/installed，App-specific permission=Allow all actions（2026-11-28核验）；Mac AUTO-MIRROR已自然拾取最新main并通过HEAD/origin/clean及文件Blob核验。账号级指令要求GPT在生成长期Project Instructions时整合Task Hub模块；仓库统一继承模块与Onboarding模板已更新。新建Project默认整合仍待独立Project验收。既有Project设置未完成全量部署验收：匠心Talk协议添加为用户报告但设置回读/新聊天验收未完成；COMMERCIAL-FILM-CONTENT-001已注册但Project指令部署未独立验证；AIVP、AI-AUTO-EDIT、RSM及其他既有Project仍需逐项核验。不得以仓库更新代替Project设置部署。全账号后台捕获NOT IMPLEMENTED；n8n暂停。 |
| 商业产品短剧创作方法研究与实战｜商业短片内容策划 | ChatGPT Project：商业产品短剧创作方法研究与实战；沿用共享治理仓库，不代表项目专属业务仓库 | `COMMERCIAL-FILM-CONTENT-001` | 商业目标、受众洞察、品牌/产品价值、创意概念、故事结构、人物关系、文案/旁白/对白/字幕、产品商业整合及AV Script，向独立导演制作Task交付 | REGISTERED / R2_SKILL_UPGRADE_ACTIVE / USER_ASSET_CROSSWALK_COMPLETED / CASE_001_15_IMAGES_INDEXED / R2_CASE_DERIVED_CANDIDATE_METHODS_INTEGRATED / P3_BOUNDARY_REVIEW_VERIFIED_35_OF_35 / P4_TARGETED_PRODUCT_ACTION_REVIEW_OBSERVED_ONCE / P3_EXACT_CUT_RECONCILIATION_VERIFIED_35_OF_35 / P1_STRICT_CONTINUOUS_NOT_PASSED / P5_PARTIAL_MANUAL_AUDIO_LISTEN_PENDING / P6_CANDIDATE_MECHANISMS_ONLY / R2_REFERENCE_08_DUPLICATE_SECTION_NUMBER_FIXED / MAC_R2_CANDIDATE_STALE_16_REFERENCES / CODEX_CLI_AVAILABLE_RUNTIME_NOT_RUN / NOT_HUMAN_TEST_VALIDATED / RUNTIME_NOT_VALIDATED / NOT_PLATFORM_ADAPTER_VALIDATED / NOT_GROWTH_OUTCOME_VALIDATED / NOT_CROSS_CATEGORY_VALIDATED / ZMS_500ML_14_5_SINGLE_SKU_AUTHORIZED_BUT_V0_1_REJECTED / RETURN_TO_REFERENCE_SAMPLE_METHOD / NO_REWRITE_YET / GITHUB_MAIN_SYNCED / MAC_AUTO_MIRROR_NOT_RECHECKED / PROJECT_SOURCES_NOT_UPDATED。Task入口：`tasks/COMMERCIAL-FILM-CONTENT-001/README.md`；最新交接R27；最新阶段记录Stage37：`snapshots/STAGE_RECORD_COMMERCIAL-FILM-CONTENT-001_2026-12-01_37_P3_35_BOUNDARY_REVIEW.md`；最新Note：`notes/2026-12-01-P3-35-boundary-review.md`。R2候选补强分支`feat/commercial-film-r2-human-voice-2026-11-29`最新已登记HEAD `208e7af9692bd30c522bd44245f77d5817ae0a93`，22文件（SKILL 1、agents 1、references 19、cases 1）；与main仍DIVERGED，禁止merge/rebase/force-push。CASE-001和references/19十项候选机制已接入；单样片候选机制未通过跨品类验证。Mac本地R2候选目录只有references 01–16且SKILL.md有过时规则，尚未同步；正式V0.1未修改。R2 Runtime、真人盲评、平台Adapter、真实增长结果、跨品类实战和真实成片未验证。原始用户Excel/原片哈希已复核，P3 35/35条相邻边界已完成源帧复核（31硬切、2黑场衔接、1叠化、1前景遮挡复合转场；B11/B16/B24/B30精确单帧切点UNKNOWN），P1连续完整观看未通过，P5人工听审待完成。紫梅山500mL/14.5%vol历史授权仅限该SKU，情感故事V0.1已被用户拒绝；当前不重写、不自行选择其他SKU。
| 吉他吉叙事工坊｜NarrativeFlow Studio系统优化 | ChatGPT Project：NOT PROVIDED（待用户确认）；权威可编辑工程：Google AI Studio App `67ceff33-492d-4107-85a0-e8e3ea489e69`；GitHub应用源码仓库：当前账户6个仓库main默认分支审计未发现 | `NARRATIVEFLOW-STUDIO-001` | NarrativeFlow Studio软件产品与工程优化：前端/后端、Gemini工作流、创作质量、数据保存、GitHub集成、运行与验收 | ACTIVE / AI_STUDIO_PROJECT_IDENTITY_VERIFIED / ZIP_EXPORT_ID_MATCHED / GITHUB_APP_SOURCE_REPO_NOT_FOUND_IN_DEFAULT_BRANCH_AUDIT / AI_STUDIO_NATIVE_GITHUB_SYNC_UNVERIFIED / ZIP_TO_LIVE_FILE_PARITY_UNVERIFIED / NO_CODE_CHANGE。Task入口：`tasks/NARRATIVEFLOW-STUDIO-001/README.md`；最新源码定位记录：`tasks/NARRATIVEFLOW-STUDIO-001/notes/2026-11-30-ai-studio-source-identification-and-github-sync-boundary.md`；初始审计：`tasks/NARRATIVEFLOW-STUDIO-001/notes/2026-11-30-initial-source-audit.md`。ZIP SHA-256：`6527b7867b7a3a8505482aab25406456f1c250a21f84ed1b8378db03c79c37a4`。当前编辑源为AI Studio App；ZIP为同App ID导出快照，逐文件Parity未验证。应用内GitHub功能只推送脚本/发布包Markdown和读取技能文档，不是源码同步。建议获批后创建专属私有源码仓库并通过AI Studio原生Settings > GitHub双向同步；未经授权不创建、不推送、不改设置。与COMMERCIAL-FILM-CONTENT-001及AIVP-AGENT-001保持独立，通过接口协作。产品最终定位与所属ChatGPT Project待确认。 |
| AIVP｜AI电影导演与跨平台视觉制作总监 | `yixiaotian-123/AIFILM-SKILL-001` | `AIVP-AGENT-001` | 电影创作、视觉制作、模型适配与评估 | 六模块治理与九份原始专业文件已导入；ChatGPT Project Sources部署待验收 |
| AI自动剪辑｜专业 Skill 与真实商业影片实战验证 | ChatGPT Project：AI自动剪辑项目；本地工作区：`/Users/jitaji/Documents/ChatGPT/AI自动剪辑项目`；共享治理归档仓库，不代表业务代码仓库 | `AI-AUTO-EDIT-V2-001`（PROVISIONAL，待用户确认） | 专业剪辑 Skill 整合、成熟方案复用、真实完整商业影片端到端实战验证 | HANDOFF_R01_CREATED：2026-11-24；Skill Professional Edition 1.0 文档已整合，尚未完成完整真实影片实战验收；十周年盛典素材为待授权分析的商业基准候选。快照：`GLOBAL_HANDOFF_AI-AUTO-EDIT-V2-001_2026-11-24_R01.md`；阶段：`STAGE_RECORD_AI-AUTO-EDIT-V2-001_2026-11-24_01_BASELINE_RESET_AND_COMMERCIAL_BENCHMARK_DISCOVERY.md`。 |
| 匠心Talk｜Bot与n8n团队建设与能力升级 |
| 匠心Talk｜栏目采访方法体系升级 | ChatGPT Project：匠心Talk｜Grok Bot团队建设与能力升级 | `JT-METHOD-INTERVIEW-001` | 栏目共用采访方法升级：破冰、匠心宣言、匠心时刻、A/B/C问题体系与现场执行标准 | PROPOSED / V0.2完整正文已同步至GitHub main并精确回读；Task Hub与Library已验证；用户审阅待进行；Project Sources未部署；跨嘉宾验证未完成。最新交接R03；最新阶段记录03。 |
| 匠心Talk｜三类内容产品定义与GPT专业制作方法 | ChatGPT Project：匠心Talk｜Grok Bot团队建设与能力升级；专业方法仓库：[jiangxintalk-grok-knowledge](https://github.com/yixiaotian-123/jiangxintalk-grok-knowledge)（PRIVATE，专业方法原件）；Task Hub：`yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`（任务登记/非敏感交接） | `JT-METHOD-PRODUCT-001` | 建立人物故事向专访、商业思想向专访、个人高端名片片三类产品的独立定义、制作方法、GPT统一入口与Sources/Skill建议 | PROPOSED / 总体三类产品定义与GPT专业制作方法V0.1已写入PRIVATE专业方法仓库并完成回读；个人高端名片专项V1.0完整审阅稿已写入并回读；五模块按嘉宾内容适配，明确M1身份、M2事业背景、M3具体载体、M4价值证明、M5条件性合作连接的职责边界，新增M2/M3/M4去重规则，并区分三项产品功能与五模块；个人高端名片时长已由用户确认（通常2–3分钟、内容丰富2分30秒–3分钟、内容精简2–2分30秒、最低2分钟、常规不超过3分钟）；五模块适配原则为用户确认方向、V0.5模块职责边界与去重方法、V0.6开头钩子设计方法、V0.7去AI感实操方法及V1.0完整方法均待用户/栏目审阅；去AI感仅完成脚本级应用观察，真实成片验证未完成；第五模块条件性呈现与CTA细节仍待栏目审阅；GPT Skill未创建/安装；Project Sources未部署；真实项目及跨嘉宾验证未完成。总体方法：`02_专业方法/JT-METHOD-PRODUCT-001/匠心Talk三类内容产品定义与GPT专业制作方法_整合审查_V0.1.md`；Commit `f9cd9a5abbf52feea28746f46d1a2504ef1634e7`；Blob `6de8bccc7b081794551c0998ab8eee3069b889e3`。个人名片专项当前完整审阅稿：`02_专业方法/JT-METHOD-PRODUCT-001/个人高端名片片创作方法_V1.0_完整审阅稿.md`；Commit `e223f6e164eea07eb76633d768dde3b67d587e27`；Blob `af787c009d3959651540f1e854ff07b9907c44d9`。状态METHOD_COMPLETE / READY_FOR_REVIEW / NOT_FROZEN。V0.6及更早版本保留。V0.5及更早版本保留。V0.3/V0.4/V0.4-R1历史版本保留。Task入口：`tasks/JT-METHOD-PRODUCT-001/README.md`；最新增量：`tasks/JT-METHOD-PRODUCT-001/notes/2026-12-01_12_personal_profile_method_v1_0_complete_and_final_test.md`；Commit `731b62f9fe56131edf42db2566bb9c5aaaf604da`；Blob `002e9bb97bf8680abe122715b9b8e0951ce1e27b`。最后测试报告：`02_专业方法/JT-METHOD-PRODUCT-001/案例验证/十分钟后再走_去AI感实操应用测试_R0.1.md`；Commit `53f8555ef2451e09787aeb9d0c076d1eac10d986`；Blob `e45da44a42c9bfac6a472e037a8a9fd2e2d8c5c6`。第一轮拟以JT-GUEST-LX-001应用，须先完成音频校听、事实和授权检查。 |
| 匠心Talk｜张超元（张校）第一位嘉宾采访与人物内容制作 | ChatGPT Project：匠心Talk｜Grok Bot团队建设与能力升级 | `JT-GUEST-ZCY-001` | 第一位嘉宾独立任务；人物研究、正式采访、拍摄执行、拍后素材与成片策划 | HANDOFF_R01_CREATED：2026-11-19；采访大纲V1.0-R2于2026-11-08正式冻结（以冻结文件为准）；执行准备包V0.1状态PREPARING；四份嘉宾沟通文件及四份独立单页PPT已制作，发送话术与实际采访排期需新对话核实。最新快照：`GLOBAL_HANDOFF_JT-GUEST-ZCY-001_2026-11-19_R01.md`。 |
| 匠心Talk｜雷旭第三位嘉宾采访与人物内容制作 | 原始登记Project：匠心Talk｜Grok Bot团队建设与能力升级；当前挑战者Project B沿用同一Task ID继续执行 | `JT-GUEST-LX-001` | 正式采访后的内容开发：3–4条账号流量视频 + 1条独立个人高端名片片 | 正式采访已完成（用户确认）/不再安排采访/功夫古雕为主营项目但不是唯一内容/个人高端片纳入太极与练桩等功夫视觉方向（素材待核）/医生相关经历仅按采访文稿/ M3_PARTIAL / 故事卡V0.3已否定 / 高端片V0.1为初稿 / 完整脚本待方向批准 / 医疗及第三方案例HOLD / 私人排除段EXCLUDE。最新会话交接：`tasks/JT-GUEST-LX-001/notes/2026-12-03_23_current_chat_session_handoff_v0_1.md`；README已更新。A系统保持独立，未修改。 |
| 汝山明｜李可明创始人IP与商业增长 | ChatGPT Project：当前可读取Project-backed Sources（本轮已读取02/03/04/05核心文件；完整Sources清单未审计）；Library：`/汝山明｜李可明创始人IP与商业增长`；暂无独立项目仓库 | `RSM-FOUNDER-IP-001` | 李可明真实人物价值、汝山明品牌、客户信任与多业务商业转化研究 | 第二阶段北京市场与「汝醉」案例研究V0.1-R1已完成；创始人深度访谈提纲V0.1-R1已创建并回读，实际访谈尚未进行；当前客户购买路径与经营数据待验证。最新交接：Library `RSM-FOUNDER-IP-001_交接快照_2026-11-15_R1.md`；最新阶段报告：Library `RSM-FOUNDER-IP-001_第二阶段_北京市场与汝醉商业案例研究_V0.1-R1(1).md`；访谈提纲：Library `RSM-FOUNDER-IP-001_李可明创始人深度访谈提纲_V0.1-R1.md` 2026-11-24已完成GitHub显式增量归档（VERIFIED）：内容战略与制作兑现底线快照 `GLOBAL_HANDOFF_RSM-FOUNDER-IP-001_2026-11-24_R01.md`；阶段记录 `STAGE_RECORD_RSM-FOUNDER-IP-001_2026-11-24_01_CONTENT_STRATEGY_HANDOFF_AND_GITHUB_ARCHIVE.md`。当前优先品牌号内容差异化证据矩阵（PROPOSED/尚未完成）；2026-11-12历史交接仍保留。未验证Mac/Project Sources同步与实时后台同步。 |


| 个人IP与企业IP短视频内容中枢 | ChatGPT Project：个人IP与企业IP短视频内容中枢；专属知识库仓库：[ip-shortvideo-content-system](https://github.com/yixiaotian-123/ip-shortvideo-content-system)（PRIVATE；通用工具、视觉中心与首个实战IP分支隔离）；Task Hub：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（PUBLIC，仅非敏感登记/交接） | IP-CONTENT-SYSTEM-001 | 建设专业IP服务作业体系、内容方法与视觉设计中心，并以首个真实IP开展端到端验证 | ACTIVE / KNOWLEDGE_V1.0.2_CROSS_SOURCE_AUDIT_PASS_1_COMPLETE / SERVICE_OPERATING_SYSTEM_V0.1_ON_PRIVATE_FEATURE_BRANCH / PHASE3_TOOLS_07_08_09_10_11_12_READBACK_VERIFIED / TOOL12_PROPOSED_NOT_REAL_IP_VALIDATED / NEXT_GENERIC_TOOL13 / FIRST_REAL_IP_TEA_MULTI_PRESENTER / USER_PREFERENCE_CONFIRMED_NOT_TIEGUANYIN / WUYI_ROCK_TEA_DIRECTION_RESEARCHED / ROCK_TEA_TOPIC_CARDS_PROPOSED_NOT_APPROVED / FIRST_TOPIC_ROCK_TEA_AROMA_PROCESS / SECOND_TOPIC_SHUIXIAN_REGIONAL_AROMA / USER_REVIEW_PENDING / LIVE_ACTION_AND_AI_EXPLAINERS_SEPARATE_VISUAL_LANES / VISUAL_DESIGN_CENTER_FIRST_ROUND_V0.1_READBACK_VERIFIED / SEVEN_VISUAL_TEMPLATES / TEN_EDITABLE_SVG_COMPONENTS / PPTX_XLSX_SESSION_ATTACHMENTS_NOT_SYNCED_TO_GITHUB / IP_SPECIFIC_VISUAL_SYSTEM_NOT_FROZEN / NOT_SCRIPT_APPROVED_NOT_GENERATED_NOT_PUBLISHED / PROJECT_SOURCES_NOT_UPDATED / AUTO_SYNC_NOT_IMPLEMENTED。PRIVATE main HEAD 93db266cf179e231dd0bf4beed900621db0119a2；PRIVATE研究工具分支 feat/ip-research-tools-v0.1-2026-12-03 HEAD 2ab2ef5cf2b19e8d68119d6b526c94264a2c6b15；工具12 Blob SHA 52f1aa5bc8de9d8a7385f210325a95cb1ab3b5c4；PRIVATE视觉中心分支 feat/ip-visual-assets-center-v0.1-2026-12-03 HEAD f74eb4272f2037ee4916fec1a283af1bcd99784a；PRIVATE首个实战分支 feat/first-real-ip-tea-account-2026-12-03 HEAD 215df2eb817adc1a8c6471a9d73b6c429a07b280。最新交接R39：tasks/IP-CONTENT-SYSTEM-001/snapshots/HANDOFF_IP-CONTENT-SYSTEM-001_2026-12-03_R39.md；工具12阶段记录：tasks/IP-CONTENT-SYSTEM-001/notes/2026-12-03-phase3-content-pillars-columns-tool-v0.1.md；岩茶方向记录：tasks/IP-CONTENT-SYSTEM-001/notes/2026-12-03-wuyi-rock-tea-topic-direction.md；视觉中心阶段记录：tasks/IP-CONTENT-SYSTEM-001/notes/2026-12-03-visual-design-center-first-round-delivery-v0.1.md。用户明确不希望以铁观音作为当前茶科普选题；武夷岩茶方向研究已完成，但具体标题未获批准。V0.2铁观音/绿白茶卡保留历史，不再作为当前首发推荐。真人出镜与全AI科普共用账号级识别但不混用视觉制作标准；账号专属视觉未冻结。Project Sources未更新；Mac AUTO-MIRROR未验证；未操作账号、未脚本批准、未生成或发布。

## Task Hub Project 部署矩阵（2026-11-28）

| Project | Task范围 | 指令部署证据 | 新聊天验收 | 当前判定 |
|---|---|---|---|---|
| 全局任务交接中枢｜GLOBAL-HANDOFF-OPS | GLOBAL-HANDOFF-OPS-001 | 当前Project Instructions含Task Hub规则；当前聊天实际调用GitHub | 当前活跃聊天读写/回读通过 | VERIFIED（当前Project） |
| 匠心Talk｜Grok Bot团队建设与能力升级 | JT-METHOD-INTERVIEW-001及相关嘉宾Task | 用户曾报告添加协议；无Project设置回读 | 未完成独立写入验收 | SOURCE_REPORTED / UNVERIFIED |
| 商业产品短剧创作方法研究与实战 | COMMERCIAL-FILM-CONTENT-001 | Task已注册；无Project Instructions回读 | 未完成独立验收 | UNVERIFIED |
| AIVP｜AI电影导演与跨平台视觉制作总监 | AIVP-AGENT-001 | 无Project Instructions回读 | 未完成独立验收 | UNVERIFIED |
| AI自动剪辑项目 | AI-AUTO-EDIT-V2-001（PROVISIONAL） | 无Project Instructions回读 | 未完成独立验收 | UNVERIFIED |
| 汝山明｜李可明创始人IP与商业增长 | RSM-FOUNDER-IP-001 | 无Project Instructions回读 | 未完成独立验收 | UNVERIFIED |

本矩阵是已识别Project清单，不代表账号内Project全集。其他Project必须先核对真实Project身份和Task ID，不得猜测、合并或改派。

## 注册规则

1. 一个项目可包含多个独立任务。
2. Task ID 必须唯一稳定；新任务先查询现有索引，避免重复。
3. 任务登记应包含目标、所属项目、状态、交接路径和最后验证时间。
4. 不因同一 Project 中的多个聊天而合并任务。
5. 不因仓库创建而推断 ChatGPT Project Sources 已部署。

## Latest final acceptance audit｜2026-11-28

- Task: `GLOBAL-HANDOFF-OPS-001`.
- Latest audit note: `tasks/GLOBAL-HANDOFF-OPS-001/notes/2026-11-28-final-acceptance-gate-and-execution-decision-30.md` — Blob `ede59da00e3b220e589d2c0bae2b3f58826b4c50`.
- Unified inheritance module and onboarding template are present in GitHub main.
- Current Project active-chat GitHub dynamic read/write/read-back is VERIFIED.
- Existing Project native Instructions rollout remains NOT COMPLETE; the known Project matrix above remains the acceptance inventory, not proof of full account coverage.
- Independent fresh-chat acceptance for existing and newly created Projects remains UNVERIFIED.
- Full-account background capture of native ChatGPT conversations remains NOT IMPLEMENTED.
- No Project settings or Project Sources were changed during the final-gate revalidation.








