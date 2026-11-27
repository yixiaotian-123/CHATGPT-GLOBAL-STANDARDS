# 原始来源与版本追溯｜Skill V0.2.0 Candidate R2

## 1. Task身份与状态
- Task ID：COMMERCIAL-FILM-CONTENT-001（PROPOSED；GitHub权威注册表尚未登记，本轮不修改注册表）。
- 所属Project：商业短片创作方法研究与实战（历史称谓：商业产品短剧创作方法研究与实战）。
- Skill：commercial-product-story-short-film V0.2.0 Candidate R2。
- 状态：CANDIDATE / NOT_RUNTIME_VALIDATED / NOT_CROSS_CATEGORY_VALIDATED。
- 仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS。
- 建设分支：feat/commercial-film-method-handoff-2026-11-25；不修改main。

## 2. 本轮直接读取的GitHub来源
| 来源 | 路径/标识 | Blob SHA | 用途 |
|---|---|---|---|
| Task README | tasks/COMMERCIAL-FILM-CONTENT-001/README.md | 68816f76a052261d12165aa260f9344b4051ba3d | 当前任务导航与状态 |
| R16交接快照 | snapshots/GLOBAL_HANDOFF_COMMERCIAL-FILM-CONTENT-001_2026-11-27_R16.md | 784b595d159f6348a3010840d1abbdc386fd3f7a | 当前接管基准 |
| R1设计与差距审查 | notes/商业产品故事短剧创作Skill_V0.2.0升级设计与差距审查_R1_2026-11-26.md | 54505c08886bf6369e4cd543b36c3f28b9178859 | R1能力设计和缺口 |
| Stage20 R1候选记录 | 阶段记录/STAGE_RECORD_COMMERCIAL-FILM-CONTENT-001_2026-11-26_20_SKILL_V0.2.0_CANDIDATE_R1.md | 14ca474189f3837d455639fa5399baa3142895ef | R1文件、静态检查和Case0证据 |
| R2升级设计 | notes/商业产品故事短剧创作Skill_V0.2.0_R2升级设计_拉片研究与方法迁移体系_2026-11-27.md | 3d850a1c5d46db85b741169e281a3a119b02c046 | R2架构提案 |
| Stage21拉片与R2设计记录 | 阶段记录/STAGE_RECORD_COMMERCIAL-FILM-CONTENT-001_2026-11-27_21_PULL_ANALYSIS_R2_DESIGN.md | 933b6ba2e9834baccfc0347fb8ba0639c97f81d2 | 样片复核程度和R2设计状态 |
| 样片拉片复核报告 | notes/参考样片_烧烤店与金色软管产品短片_拉片复核报告_2026-11-27.md | 23305592a18476e61099165ac77758201c2bb9d9 | 参考片视觉/字幕层研究 |
| Case0只读诊断 | notes/CASE0_十分钟后再走只读诊断报告_V0.2.0-CANDIDATE-R1_2026-11-26.md | d7afd3b4243a2b440f4abc4a98f2999d8f46fa9a | R1手工应用与测试污染记录 |
| R0.2.1内容方法基线 | notes/商业短片内容创作方法基线_R0.2.1_2026-11-25.md | 32b511c857b72d596d818cd5438e68c072afbb1f | 原始方法基线；CANDIDATE/NOT_FROZEN |
| 内容—导演交接标准R0.2.1 | artifacts/商业短片内容策划—导演制作交接标准_R0.2.1_2026-11-25.md | 086109526f8c84617ce86ce976975c379e8c6a1d | CONTENT_PACKAGE和职责边界 |
| 参考样片机制研究R0.1 | notes/参考商业短片内容机制与创作方法研究_R0.1_2026-11-25.md | 9502becd39e0c94756cabbc31b1284baab8432b5 | 单一样片的机制研究 |
| 参考样片逆向研究R0.2 | notes/参考商业短片内容逆向研究报告_R0.2_2026-11-25.md | 8ded3177bcb699f34dbbfb9c4b49b00332c72d6c | 原声ASR与内容层增量研究 |
| R0.2.1专业审阅 | notes/R0.2.1专业审阅与跨品类实战准入评估_2026-11-25.md | 3ffe485f6e86c40e55f2baaec46a0671b65f0545 | 原方法基线限制和准入条件 |

## 3. 参考片与跨Task只读来源
- 当前参考片报告：画面与字幕复核为OBSERVED_ONCE；原声逐字听审、音乐/环境声/拟音/音效/混音完整听审和全部切点逐帧核验未完成。不得称完整拉片通过。
- 独立Task COMMERCIAL-FILM-METHOD-001 的本地研究目录含S10_AUDIO_REVIEW及Stage09-2A ASR初核文件。本轮只读看到其状态为ASR_EXECUTED / HUMAN_LISTENING_NOT_DONE；这是独立Task的来源，不在本Task修改。
- 参考片原始视频、用户Excel、V1.0工作簿和关键帧保持原样；本Skill不取代导演Task的逐镜头技术工作。

## 4. 本地R1与R2资产
- 正式Skill V0.1：/Users/jitaji/.agents/skills/commercial-product-story-short-film/；本轮未修改。
- 原始V0.2.0候选：/Users/jitaji/.agents/skill-candidates/commercial-product-story-short-film-v0.2.0-candidate/；保留未修改。
- Candidate R1：/Users/jitaji/.agents/skill-candidates/commercial-product-story-short-film-v0.2.0-candidate-r1/；保留未修改。
- Candidate R2：/Users/jitaji/.agents/skill-candidates/commercial-product-story-short-film-v0.2.0-candidate-r2/；本轮新建的独立候选目录。
- 上述Skill目录不是Task Git工作树；本地文件写入不能称为Git提交。GitHub Connector与Mac Remote是不同通道。
- R2完整源文件镜像状态以Task README和Stage22回读记录为准；不能仅凭本文件声明推断已同步。

## 5. 来源优先级与冲突处理
1. 用户原始文件、原始表达和已确认决策；
2. 品牌/产品官方资料、授权资料和可核验一手证据；
3. 官方平台规则、权威专业资料、研究与行业一手案例；
4. 可追溯专业二手研究；
5. AI整理摘要；
6. 分析推断与创意建议。

Skill操作化摘编不能替代原始文件。发现冲突时保留原始资料，标记冲突并说明依据。

## 6. 版本与能力状态
- R0.2.1：USER_APPROVED_REVISION_SET / CANDIDATE / NOT_FROZEN / NOT_CROSS_CATEGORY_VALIDATED。
- V0.1正式Skill：保留；本轮未修改。
- V0.2.0原候选：保留；本轮未修改。
- Candidate R1：保留；本轮未修改。
- Candidate R2：独立候选；尚未安装、启用或完成Runtime测试。
- Case0：MANUAL RUBRIC APPLICATION / OBSERVED_ONCE；不是Runtime验证，且有测试污染风险。
- 跨品类创作、真人试读、导演交接、真实拍摄/生成、成片质量和商业数据仍须分别验证。
- 用户已暂停新产品测试；未重新明确要求前不得执行Case D的具体产品创意迁移。

## 7. OpenAI Agent Skill格式规范
- OpenAI Build skills： https://learn.chatgpt.com/docs/build-skills（2026-11-27读取）。
- OpenAI Skills仓库的agents/openai.yaml字段规范： https://github.com/openai/skills/blob/main/skills/.system/skill-creator/references/openai_yaml.md（2026-11-27读取）。
- 规范要点：SKILL.md使用YAML frontmatter，至少包含name和description；agents/openai.yaml为可选UI元数据；字符串值需加引号；short_description长度为25—64字符；default_prompt应是一句简短示例并显式提及$skill-name；references用于渐进式披露，按当前任务需要读取。
- 该规范用于文件格式和元数据检查，不证明Skill Runtime已加载、触发或具备实际任务能力。
