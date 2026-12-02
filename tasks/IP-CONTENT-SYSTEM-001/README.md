# IP-CONTENT-SYSTEM-001｜个人IP与企业IP短视频内容中枢

## Task identity
- **Task ID:** `IP-CONTENT-SYSTEM-001`
- **当前所属 ChatGPT Project:** `全领域专家`。
- **未来拟创建的独立 ChatGPT Project:** `个人IP与企业IP短视频内容中枢`（用户尚未创建；本轮尚不进入Project部署）
- **Status:** `BOOTSTRAP_IN_PROGRESS / SOURCE_AUDIT_STAGE_3_VERIFIED / SOURCE_LICENSE_UNVERIFIED / ENTERPRISE_FOUNDER_RESEARCH_STAGE_2 / DOUYIN_OFFICIAL_COURSE_CATALOG_VERIFIED_CONTENT_UNVERIFIED / ARCHITECTURE_DELTA_V0.2_PROPOSED_NOT_APPROVED`
- **Task Hub:** `yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`（仅存非敏感登记、交接和状态）
- **Private knowledge repository:** NOT CREATED。建议仓库名：`ip-shortvideo-content-system`；应设为 PRIVATE。当前连接未暴露创建 GitHub repository 的操作，需用户创建后授权。
- **Last verified:** 2026-12-02

## Goal
建设一套可服务个人IP、创始人IP、企业IP、品牌IP、专家IP等不同类型对象的短视频内容战略与创作系统。系统通过专业方法库、独立IP档案、案例研究、来源管理和内容生产工作流，支持从商业目标、IP定位、受众洞察、内容战略、选题、脚本、导演制作指导到发布复盘的完整工作。

第一阶段定位为**知识驱动的专业内容工作台**，不是全自动视频生成、自动剪辑或自动发布软件。

## Scope and architecture — proposed
1. **核心专业方法库：** IP战略与商业模型、人物/品牌定位、受众洞察、内容增长、选题与栏目、叙事与脚本、导演与视听表达、平台运营、商业转化与复盘。
2. **独立IP档案：** 每个个人/企业/品牌/创始人分别建立档案，记录真实身份、商业目标、受众、价值主张、证据、表达风格、内容支柱、转化路径、限制和来源。
3. **案例与研究库：** 真实作品、平台案例、行业研究、失败案例与可迁移机制；区分原始事实、观察、推断和可复用方法。
4. **工作流与模板：** IP诊断、策略简报、内容矩阵、选题评估、脚本、拍摄/导演方案、发布包、数据复盘。
5. **知识更新闭环：** 来源盘点 → 读取/提取 → 分类去重 → 交叉核验 → 提炼知识卡 → 真实案例验证 → 版本发布 → GitHub回读。

## Task boundaries
- 本Task是多IP共用的专业内容系统，不替代任何单一IP运营任务。
- `RSM-FOUNDER-IP-001`（汝山明创始人IP）、`JCH-CULTURE-CONTENT-SYSTEM-001`（匠仓文化内容系统）、`COMMERCIAL-FILM-CONTENT-001`（商业产品短剧创作方法）、`AIVP-AGENT-001`（AI影视专业能力）均保持原Task身份；只在授权范围内作为案例或能力接口，不迁移、不合并、不覆盖。
- 《吉他吉导演》作为个人IP实战案例独立管理；其候选Task身份未在当前权威注册表中完成正式登记，不在本Task中替代或合并。
- `DOUYIN-AUTO-001` 属于另一个自动化制作中心的历史候选方向；本Task不接管其自动化平台范围。
- 不把一个IP的定位、人物性格、商业模式或内容模板直接复制给另一个IP。

## Source and evidence rules
- 原始资料只读保留，不覆盖、不改写、不擅自删除。
- 原始来源、外部研究、AI整理摘要、推断、项目决策和执行证据分开管理。
- 每条重要知识记录来源ID、原文件路径、版本/日期、适用对象、适用条件、证据状态和限制。
- 证据状态使用：VERIFIED、SOURCE_REPORTED、OBSERVED_ONCE、INFERRED、PROPOSED、UNVERIFIED、BLOCKED。
- 未经用户授权，不把客户机密、个人敏感资料或未授权商业资料写入公开仓库。
- 公开Task Hub只存非敏感元数据与交接；完整知识库应放在独立PRIVATE仓库。

## GitHub and Project Sources boundary
- GitHub是版本化知识资产的权威存储；新私有仓库尚未创建。
- ChatGPT Project Sources只部署精选的当前版本资料，不等于GitHub实时同步。
- 标准ChatGPT GitHub app按需读取，不创建同步索引；当前聊天中另有GitHub文件写入工具，但必须在目标Project新聊天中单独验证可用性。
- 不声称具备后台自动监听、自动训练或Project Sources自动跟随GitHub更新的能力。
- 每次GitHub写入后必须回读并核验正文、Task ID、路径、Commit SHA和Blob SHA。

## Local source intake status
- **VERIFIED:** 用户指定的全新来源目录 `吉他吉素材/吉他吉AI资料/IP课程资料` 已在本地外接素材卷中定位；绝对路径仅保留在当前受限Remote配置中，不写入公开Task Hub。
- **VERIFIED:** Remote `allowedDirectories` 已收窄为仅允许访问该目标目录，并已回读确认。
- **VERIFIED:** 精确复核后共674个内容文件（582 Markdown、46 JSON、22 YAML、22 Python、2 HTML）；另排除834个系统/元数据文件（823个AppleDouble项及11个DS_Store副本项）。先前685的统计包含11个DS_Store副本，已更正。
- **VERIFIED:** 首轮及第二轮核心资料审查已完成：JH包210个内容文件且无完全重复；安先生包464个内容文件、209份唯一内容、255个额外重复副本。详细链接、哈希清单、版本异常、方法冲突和外部研究见`tasks/IP-CONTENT-SYSTEM-001/notes/2026-12-02-source-audit-and-external-research.md`。
- **VERIFIED:** Remote访问范围仅允许指定的IP课程资料目录；本地原始文件未修改。
- **UNVERIFIED:** 两套资料的完整作者/原始出处/授权范围；两份An Skill manifest哈希不一致原因；JH知识库15份文件差异；Skill实际运行效果；巨量学视频正文；中国其他行业创始人IP研究的普遍性。原始资料不得公开分发或上传Project Sources，直至许可核验。
- **范围限制:** 本Task只以该全新IP课程资料为初始来源；此前独立IP项目资料不自动导入或混用。
- **最新初始盘点记录:** `tasks/IP-CONTENT-SYSTEM-001/notes/2026-12-02-ip-course-source-inventory-initial.md`。
- **最新第二轮审查记录:** `tasks/IP-CONTENT-SYSTEM-001/notes/2026-12-02-source-audit-and-external-research.md`。
- **最新交接快照R02:** `tasks/IP-CONTENT-SYSTEM-001/snapshots/HANDOFF_IP-CONTENT-SYSTEM-001_2026-12-02_R02.md`。
- **最新架构草案V0.1:** `tasks/IP-CONTENT-SYSTEM-001/notes/2026-12-02-architecture-draft-v0.1.md`（PROPOSED / NOT FROZEN）。
- **历史交接快照R03:** `tasks/IP-CONTENT-SYSTEM-001/snapshots/HANDOFF_IP-CONTENT-SYSTEM-001_2026-12-02_R03.md`。
- **最新交接快照R04:** `tasks/IP-CONTENT-SYSTEM-001/snapshots/HANDOFF_IP-CONTENT-SYSTEM-001_2026-12-02_R04.md`。
- **第三阶段来源/企业IP/抖音研究:** `tasks/IP-CONTENT-SYSTEM-001/notes/2026-12-02-phase3-provenance-enterprise-douyin-research.md`。
- **架构增量提案V0.2:** `tasks/IP-CONTENT-SYSTEM-001/notes/2026-12-02-architecture-delta-proposal-v0.2.md`（PROPOSED / NOT APPROVED / NOT FROZEN）。

## Completed
- 2026-12-02：完成来源权属初审，确认未发现整包再分发许可；原始资料保持本地只读，未经授权不上传或公开分发。详见`tasks/IP-CONTENT-SYSTEM-001/notes/2026-12-02-phase3-provenance-enterprise-douyin-research.md`。
- 2026-12-02：完成企业/创始人IP、B2B购买小组和巨量学官方企业号课程目录的第二轮研究；课程目录已核验，动态视频正文未读取。详见`tasks/IP-CONTENT-SYSTEM-001/notes/2026-12-02-phase3-provenance-enterprise-douyin-research.md`。
- 2026-12-02：形成架构增量提案V0.2，建议增加购买小组共识、思想领导、外部可信声音、客户生命周期和抖音企业号运营层；尚未获批或冻结。详见`tasks/IP-CONTENT-SYSTEM-001/notes/2026-12-02-architecture-delta-proposal-v0.2.md`。
- 2026-12-02：形成统一IP主体/内容模式/商业目标/平台四维路由的专业架构草案V0.1，含主体档案、战略层、内容生产、平台适配、效果评估和证据治理；仅为PROPOSED，不是冻结架构。详见`tasks/IP-CONTENT-SYSTEM-001/notes/2026-12-02-architecture-draft-v0.1.md`。
- 2026-12-02：完成两套资料的核心方法审查、精确去重、manifest哈希核验、相对链接检查和宿主兼容性检查；完成首轮企业/创始人IP外部研究。证据与限制见`tasks/IP-CONTENT-SYSTEM-001/notes/2026-12-02-source-audit-and-external-research.md`。
- 2026-12-02：读取Task Hub当前main治理资料，包括`GLOBAL_STANDARDS.md`、`PROJECT_REGISTRY.md`、`README.md`、`CHANGELOG.md`、`AGENTS.md`、`CHATGPT_HANDOFF_POLICY.md`、`PROJECTS.md`、`registry.json`。
- 2026-12-02：读取当前main Commit `5d7bb1b9d99e0dfbae206ca8cf1a6746588604fc`。
- 2026-12-02：确认本Task在当前权威注册表中未见重复Task ID。
- 2026-12-02：读取官方Project与GitHub连接说明，确认Project Sources和GitHub不是自动双向同步关系。


- 2026-12-02：定位用户指定的全新IP课程资料目录，Remote访问范围收窄至该目录；完成685个文件的只读清单及首轮抽样分析，记录见 `tasks/IP-CONTENT-SYSTEM-001/notes/2026-12-02-ip-course-source-inventory-initial.md`。

## Outstanding
1. 继续核验两套资料的原作者、原始来源、版本和授权；JH知识库15份文件差异及An两份manifest不一致仍待解释。
2. 通过用户可访问的官方课程页面/课件或授权学习入口，核验巨量学企业号课程正文；当前只完成目录核验。
3. 补充中国非新能源车行业、不同B2B行业的创始人/CEO IP、组织信任和企业品牌研究。
4. 用户评审架构增量提案V0.2；V0.1和V0.2均未冻结。
5. 用户创建并授权独立PRIVATE知识库仓库（建议：`ip-shortvideo-content-system`）。
6. 准备独立Project部署包；用户在UI创建独立ChatGPT Project后再部署Project Sources并回读验收。
7. 以一个个人IP和一个企业/创始人IP完成真实任务验证。

## Next actions
1. 继续追溯来源权属并标注不可再分发的材料；不因缺少授权而停止对公开思想进行独立研究。
2. 核验巨量学课程正文与最新企业号产品帮助文档；无法读取时保持UNVERIFIED。
3. 深入研究中国多行业创始人IP、企业品牌声誉和B2B购买小组共识。
4. 整合V0.1与V0.2增量提案，形成完整架构评审版供用户审阅。
5. 用户确认后再建立PRIVATE知识库与独立Project部署包。
6. 真实任务验证后再冻结V1.0。
