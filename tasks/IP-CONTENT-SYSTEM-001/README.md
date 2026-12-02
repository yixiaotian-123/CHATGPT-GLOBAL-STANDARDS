# IP-CONTENT-SYSTEM-001｜个人IP与企业IP短视频内容中枢

## Task identity
- **Task ID:** `IP-CONTENT-SYSTEM-001`
- **ChatGPT Project:** `个人IP与企业IP短视频内容中枢`（用户已要求创建；原生 Project UI 尚未创建/回读验证）
- **Status:** `BOOTSTRAP_IN_PROGRESS`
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
- **VERIFIED:** 只读清单共685个普通文件（12,676,350 bytes）；582 Markdown、46 JSON、22 YAML、22 Python、2 HTML、11 DS_Store类文件；另有823个系统元数据项及243个潜在重复命名线索。
- **VERIFIED:** 首轮读取了两套资料包的索引、部分Skill入口、来源索引及验证说明；原始文件未修改。
- **UNVERIFIED:** 文件权属/再分发许可、重复文件实际相同性、Skill方法有效性及ChatGPT宿主运行效果。
- **范围限制:** 本Task只以该全新IP课程资料为初始来源；此前独立IP项目资料不自动导入或混用。
- **最新盘点记录:** `tasks/IP-CONTENT-SYSTEM-001/notes/2026-12-02-ip-course-source-inventory-initial.md`。

## Completed
- 2026-12-02：读取Task Hub当前main治理资料，包括`GLOBAL_STANDARDS.md`、`PROJECT_REGISTRY.md`、`README.md`、`CHANGELOG.md`、`AGENTS.md`、`CHATGPT_HANDOFF_POLICY.md`、`PROJECTS.md`、`registry.json`。
- 2026-12-02：读取当前main Commit `5d7bb1b9d99e0dfbae206ca8cf1a6746588604fc`。
- 2026-12-02：确认本Task在当前权威注册表中未见重复Task ID。
- 2026-12-02：读取官方Project与GitHub连接说明，确认Project Sources和GitHub不是自动双向同步关系。


- 2026-12-02：定位用户指定的全新IP课程资料目录，Remote访问范围收窄至该目录；完成685个文件的只读清单及首轮抽样分析，记录见 `tasks/IP-CONTENT-SYSTEM-001/notes/2026-12-02-ip-course-source-inventory-initial.md`。

## Outstanding
1. 用户在ChatGPT UI创建原生Project并部署Project Instructions。
2. 用户指定电脑IP资料目录，并授权Remote访问该目录。
3. 用户创建并授权独立PRIVATE知识库仓库（建议：`ip-shortvideo-content-system`）。
4. 完成原始资料清单、分类、提取和知识库V0.1。
5. 选择精选知识文件部署到Project Sources，并抽查读取。
6. 用一个个人IP和一个企业/创始人IP完成真实任务验证。

## Next actions
1. 确认本地资料根目录。
2. 只读盘点，不修改原始资料。
3. 建立来源索引和知识提炼模板。
4. 按模块提炼可复用专业方法，并保留IP专属档案边界。
5. 生成Project Sources启动包。
6. 以真实案例测试后再冻结V1.0。
