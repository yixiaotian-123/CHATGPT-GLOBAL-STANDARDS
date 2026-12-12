# JITAJI-WRITING-001｜全球成熟写作系统研究与评价方法扩展 V0.1

- Task ID：JITAJI-WRITING-001
- 所属Project：吉他吉写作智能体 V0.1
- 日期：2026-12-12
- 继承：R52
- 当前分支：feat/jitaji-writing-001-2026-12-06
- 本轮性质：成熟系统扩展研究、外部证据交叉核验、强模型基线准备；不是产品试用验收、模型生成验收或Skill实现。
- 范围约束：完整继承来源01—04。八大核心能力、十二个跨学科研究领域、四大通用创作能力、八类专项写作能力及专业知识/大师方法/案例/独立审稿闭环均不缩减。

## 1. 本轮结论

**没有发现一个可直接复用、且已有证据证明覆盖本Task完整目标的全球写作系统。** 已有方案的有效能力集中在若干局部：

1. 长篇叙事：故事圣经、分层大纲、场景卡、人物/世界设定、长期状态、滚动规划。
2. 品牌与商业内容：持久品牌知识、品牌声音、受众、术语、合规规则与任务指令分离。
3. 工程化创作流程：阶段交接、角色边界、候选稿与正史隔离、修订复审、版本/回滚和来源账本。
4. 评价技术：任务特定Rubric、盲评、人工偏好、结构化质量维度与硬性否决项。

这些能力不能简单相加成“一个全能写作Agent”。小说系统不能直接替代纪录片事实研究、商业广告转化、短视频传播判断或专业编辑；品牌系统也不能证明文学审美和原创叙事能力。

本轮推荐：**先复用成熟工作方法与可验证的流程部件，不复制任何单一产品的整体架构；以高难度任务建立强模型基线，再用真实差距决定需要自建什么。**

## 2. 研究边界与证据状态

### 2.1 已核验

- 本轮重新读取Task R52、Task README、R08-A03四机制综合诊断、BENCH-01原始基线及来源忠实度诊断。
- 当前对话中的来源01—04四份Markdown已实际读取。
- 对商业产品使用官方帮助文档；对研究使用论文/会议原文；对开源系统静态检查README、架构/实验说明、许可和项目状态。
- 对开源仓库的检查是公开资料静态检查；没有克隆、安装、运行代码或调用其模型。
- 当前没有完成任何新模型生成，也没有进行任何产品账户内实测。

### 2.2 证据标签

- VERIFIED：本轮实际读取到的官方文档、论文、仓库文件、版本/许可声明及GitHub发布记录。
- SOURCE_REPORTED：论文报告的实验结果、产品厂商描述、维护者自述的运行量/测试量。
- INFERRED：对不同系统可复用性、风险和架构价值的专业判断。
- PROPOSED：本轮提出的基线协议及复用建议。
- UNVERIFIED：未实际安装/运行的产品功能、未复现的实验结果、未实测的模型效果/成本。
- BLOCKED：跨产品真实运行、外部专家盲评、跨模型API调用及实际业务任务授权尚未完成。

## 3. 商业写作与叙事产品

### 3.1 Sudowrite｜长篇创作工作流

来源：官方文档。
- Story Bible：将Braindump、Genre、Synopsis、Characters、Worldbuilding、Outline、Scenes等长期项目资料集中管理，作为作者和AI共同参考的故事事实来源。
- 生成链条存在明确依赖：Braindump/Genre影响Synopsis；Synopsis影响人物、世界观、大纲和场景；场景再进入章节正文。
- 2026-12-08更新的文档明确支持全书或按章节设置POV和Tense。
- Scenes是章节正文生成的结构单元；生成前可检查场景是否过短、过宽或包含过多事件/人物/地点。
- 正文生成仍是初稿，官方明确要求作者继续指导、审查和编辑；场景/正文只读取明确提及的角色与世界观条目。

专业判断：
- 值得复用：故事圣经、结构化创作资产、章节/场景层级、POV/时态控制、先场景后正文。
- 不应误读：Story Bible不等于事实核验器；它是项目上下文与创作组织工具。未明确写入/关联的事实不会自动得到保证。
- 适用范围：长篇文学、系列故事和部分影视前期叙事；不是八类专项的统一引擎。
- 证据：产品官方说明，非独立写作质量对照。

来源：
- https://docs.sudowrite.com/using-sudowrite/1ow1qkGqof9rtcyGnrWUBS/what-is-story-bible/jmWepHcQdJetNrE991fjJC
- https://docs.sudowrite.com/using-sudowrite/1ow1qkGqof9rtcyGnrWUBS/setting-pov-and-tense/5gKBNzBQLB7C8yuBhHQ983
- https://docs.sudowrite.com/getting-started/dQph1snuwbfMWG9wRjsNug/features/dq7YUMNy5ZMvKUJiRAisyT
- https://feedback.sudowrite.com/en/help/articles/2475330-scenes-and-chapter-prose

### 3.2 Novelcrafter｜结构化小说工作台

来源：官方文档。
- 以Acts / Chapters / Scenes组织作品；场景可记录摘要、节拍、POV和相关设定。
- Codex维护人物、地点、物件、世界规则、支线等项目资料，并可追踪人物/地点/关系随时间变化的Progressions。
- Matrix/Timeline视图用于查看人物、地点、支线与场景之间的关系。
- 可将特定Codex条目挂接到具体场景，预览这些条目如何进入AI提示上下文。
- 官方文档明确提醒：一次附加过多Codex条目，或把关键信息埋在过长条目中，会使模型忽略重点。

专业判断：
- 值得复用：项目知识的结构化条目、场景级上下文选择、人物状态变化、时间线/支线可视化、提示预览。
- 不应照搬：把“建好资料库”误当作模型已经正确读取；上下文选择本身仍需测试。
- 适用范围：长篇/系列叙事，尤其适合持续性人物和世界观管理。

来源：
- https://www.novelcrafter.com/help/docs?refer=similarlabs_novel-writing_novelcrafter
- https://www.novelcrafter.com/features/codex
- https://www.novelcrafter.com/help/docs/plan/plan-views
- https://www.novelcrafter.com/courses/codex-cookbook/codex-scenes
- https://www.novelcrafter.com/help/getting-started/quick-start/organizing-in-novelcrafter

### 3.3 WRITER Enterprise Brain｜企业品牌与组织知识

来源：WRITER官方文档（2026-11更新）。
- Enterprise Brain包含Content Library、Brand & Guidelines、skills等不同用途的组织知识；Knowledge Graph是独立的图式RAG功能，不等同于品牌规则。
- Brand Guidelines承载全组织共用的声音、语气、信息、编辑标准和视觉识别；Skills承载任务专用或个人级指令。
- 规则有Must / Should / Avoid / Never等强度标签。
- 品牌规则、术语与Voice必须正确关联，才能保证相关输出实际应用这些约束；未关联时不会自动生效。
- 文档特别警告：同一条规则不要在Brand Guideline和Skill里重复建立两份冲突的事实源。

专业判断：
- 值得复用：组织级品牌事实与任务级创作能力分离；规则优先级显式化；品牌知识、术语、已批准资产与任务技能分别管理。
- 适用范围：品牌叙事、商业表达、广告文案、组织内容生产与合规流程。
- 限制：Enterprise功能；官方功能说明不是独立创意质量证据。

来源：
- https://support.writer.com/articles/5542422490-building-enterprise-brain
- https://support.writer.com/articles/8686962756-how-to-create-and-manage-voices-terms-and-style
- https://support.writer.com/articles/3099016123-what-is-writer

### 3.4 Jasper IQ / Studio Agents｜商业营销内容

来源：Jasper官方文档（2026-10更新）。
- Jasper IQ持久保存Brand Voice、Audiences、Style Guide、Knowledge Base、Products等共享业务上下文。
- Agent Instructions负责本次具体工作：目标、步骤、渠道要求、长度和输出结构。
- 官方明确建议：把品牌/受众/产品事实放在共享上下文，把每次变化的活动、地区、优惠放在运行输入，把任务步骤放在Agent Instructions。

专业判断：
- 值得复用：品牌声音、目标受众、术语风格、已批准事实/产品资料与单次活动任务分离。
- 适用范围：广告文案、品牌内容、营销活动和商业表达。
- 限制：厂商工作流说明，不证明文案转化率或创意优于专业人类。

来源：
- https://help.jasper.ai/hc/en-us/articles/18618654325787-Jasper-IQ
- https://help.jasper.ai/hc/en-us/articles/57638512082715-Best-Practices-for-Writing-Agent-Instructions

## 4. 开源写作Agent与可复用工作流

### 4.1 StoryDaemon｜长篇自主叙事与结构实验

来源：公开仓库、路线图、研究记录；MIT。
- Python长篇小说Agent，采用plan → tools → write → evaluate的story-tick循环；维护人物、地点、关系、故事状态和记忆。
- 支持多模型后端、plot-first、张力/连贯性约束、检查点和恢复。
- 21部经典小说、38,495个段落的block-grammar研究使用单一DeepSeek评审器；作者明确指出分类有噪声、语料以维多利亚/爱德华时期对话型小说为主，需要更多体裁条件化研究。
- Scene Skeleton生产A/B：同一题材下GPT-5.5修复/控制各4个场景；指标显示段落结构更接近所选经典语料，13个生产修复场景的标记遵循为16/16。
- 重要自我限制：scene skeleton仍默认关闭；作者承认“统计更接近经典语料”不等于“作品更好”，阅读记录没有证明它自动改善人物/场景质量。文档还发现段落目标曾有硬编码统计错误，后续修正为均值59.8、中位数35。
- 更长的分段生成中，接缝质量、声音连续性和每场景成本仍未验证；部分A/B仍待执行。

专业判断：
- 值得复用：可审计的状态记忆、规划/写作/评估分离、功能开关默认关闭、实验门（统计→遵循→结果A/B）、把指标错误和副作用公开记录。
- 不应复制：把某一经典语料的段落分布当成普遍审美标准；用单一LLM裁判代替专业审稿；把标记遵循率当作文学质量。
- 结论：高价值研发案例，不是可直接移植的全球通用写作系统。

来源：
- https://github.com/EdwardAThomson/StoryDaemon
- https://github.com/EdwardAThomson/StoryDaemon/blob/main/ROADMAP.md
- https://github.com/EdwardAThomson/StoryDaemon/blob/main/docs/SLICE4_SCENE_SKELETON_RESULTS.md
- https://github.com/EdwardAThomson/StoryDaemon/blob/main/docs/MASTERS_BLOCK_GRAMMAR_STUDY.md
- https://github.com/EdwardAThomson/StoryDaemon/blob/main/docs/EMERGENT_COHERENCE_PLAN.md

### 4.2 NovelAgent｜监督式长篇小说状态与正史管理

来源：公开仓库README；GPL-3.0-only。
- 项目自述完成约1,000章连续生成、后续100+章连续测试；这些是维护者报告，不是标准化基准，也不意味着每章无错误或不需人工监督。
- 核心机制包括Plan/Draft/Review/Revision/Summary/Memory阶段、SQLite记忆、跨章审计、候选差异、人工批准、正史账本、事务式提交、回滚和崩溃恢复。
- 公开测试集报告500 passed；项目明确没有承诺API稳定性。
- 维护者列出的失败教训包括记忆污染、状态漂移、最后一轮修订未重新审查、评审模型相关性、过度提示约束导致文风公式化。

专业判断：
- 值得复用：候选内容与Canon隔离；修订后重新审查；状态与正文事务式更新；人工批准后才写入正史；回滚和漂移保护。
- 限制：个人工程、API不稳定；GPL-3.0-only不适合未经许可直接并入闭源商业系统。
- 结论：工程治理模式有价值，写作质量优势尚未独立证明。

来源：
- https://github.com/shjkea/NovelAgent
- https://github.com/shjkea/NovelAgent/blob/main/README_EN.md

### 4.3 novel-engine｜中文本地化人机共创小说引擎

来源：公开仓库README；AGPL-3.0；当前状态自称experimental。
- 本地运行、中文提示和中文界面；按蓝图、人物、细纲、章节、设定库和全局状态分层。
- 工作循环为写作→修订→作者批准→状态回写→下一章；质量门默认较宽松，不强制阻断作者定稿。
- 项目明确不保证出版级质量，架构仍在变化。

专业判断：
- 值得复用：本地项目资料、逐章迭代、人类批准、人物声音与全局状态分离。
- 限制：小规模早期项目；AGPL-3.0与第三方Apache素材并存，需按文件核查许可；没有独立质量基准。
- 结论：中文工作流参考，不是成熟能力基准。

来源：
- https://github.com/Huaji-Wang/novel-engine

### 4.4 Auto-Graph｜云端多角色长篇生产流水线

来源：公开仓库README；MIT。
- 六角色：outline、chapter planner、writer、editor、reviser、continuity checker/auditor；AWS Lambda、Fargate、SQS、Step Functions、DynamoDB与GitHub PR组成自动化流程。
- 维护者自述三部完整小说约255K词，其中一部公开作品约103,751词；该产量与发布过程属于维护者自述，不是独立出版质量评审。
- 章节先经字数门、编辑审查、最多五轮修订，再合并；连续性检查报告为non-blocking，不会阻止流程继续；全书完成后另做整体连续性审计。

专业判断：
- 值得复用：长任务DAG、角色分工、PR审稿、依赖感知并行、修订轮数上限、全书最终审计。
- 不应复制：把流程自动跑完等同于成稿质量通过；非阻断的连续性报告不能当硬质量门。
- 限制：AWS部署复杂、依赖Claude Code CLI；本Task未部署或运行。
- 结论：生产编排案例，不是专业创作能力证明。

来源：
- https://github.com/tdrml/auto-graph

### 4.5 DTSFO/novel-agent-workflow｜小型可复现的Codex小说工作流

来源：公开仓库README；MIT。
- 五个固定角色：story_planner、writer、reviewer、plot keeper、entity keeper。
- 明确writer只写正文目录，reviewer只写审稿记录，知识维护角色分别更新情节和实体资料。
- 使用角色级上下文选择，而非每次加载整个知识库；工作区初始化、修复和安全扫描在Python 3.10/3.12的GitHub Actions中自动测试。
- 仓库明确说明：CI不运行真实模型写作回合；生成正文仍依赖运行时和模型访问。

专业判断：
- 值得复用：低依赖、可审计角色边界、角色化检索、审稿通过后才回写知识。
- 限制：CI通过只证明工作区/脚本可复现，不证明生成文学质量。
- 结论：流程治理参考，非生成质量基准。

来源：
- https://github.com/DTSFO/novel-agent-workflow

### 4.6 Writing Agent（dongbeixiaohuo）｜中文多Agent写作工作台

来源：公开仓库、发布记录、评价/发布门禁文档；MIT。
- 2026-12-12公开最新桌面Release为desktop-v1.0.0-rc.159；本轮通过GitHub发布API核对。仓库README中描述的RC状态仍有旧版本信息，不能用README中的旧RC号代替最新Release。
- 工作流包含写作导演、主笔、审校/读者反馈、事实核查、去AI味、阶段确认、版本保存、恢复与运行记录。
- evaluations/README.md明确：12个内置样本是合成评测夹具，不是真实用户/客户任务；工具是纯本地人工盲评，不调用LLM。
- 三组盲评要求同一简报、材料、模型、采样参数和上下文预算，只改变流程/提示词；评分维度包括信息增量、结构、具体细节、作者声音、阅读吸引力和事实可信度，重大事实错误单独否决。
- 稳定版门禁要求12例×三组真实生成与人工盲评、5位独立用户上手、模型/协议兼容实测、完整桌面旅程及严重问题复核。当前公开RC并不等于稳定版门禁已完成。

专业判断：
- 值得复用：三组同输入盲评、把合成夹具与真实任务分开、版本/运行记录、用户确认节点、硬事实否决。
- 限制：当前仍为RC；12个合成夹具不是真实用户验收；不能把软件测试或安装升级测试等同于写作质量。
- 结论：本轮看到的中文写作产品中，工程化Harness与人工评测门禁最值得继续拆解；尚不能据此认定其生成质量优于强基础模型。

来源：
- https://github.com/dongbeixiaohuo/writing-agent
- https://github.com/dongbeixiaohuo/writing-agent/releases/tag/desktop-v1.0.0-rc.159
- https://github.com/dongbeixiaohuo/writing-agent/blob/main/docs/testing/RELEASE_GATE.md
- https://github.com/dongbeixiaohuo/writing-agent/blob/main/evaluations/README.md

## 5. 学术方法与评价基准

### 5.1 DOC（ACL 2023）

- 详细大纲 + 详细控制器，针对几千词长篇故事的远距离情节连贯性。
- 论文的人类评估相对Re3报告：情节连贯性+22.5个百分点、大纲相关性+28.2%、趣味性+20.7%。
- 专业价值：将长篇规划与正文生成拆开，并让正文受结构约束。
- 限制：研究任务和基线属于当时的长篇故事生成环境；不能直接外推到当前前沿模型、中文剧本、广告或纪录片。

来源：https://aclanthology.org/2023.acl-long.190/

### 5.2 StoryWriter（2025）

- Outline Agent、Planning Agent、Writing Agent；按事件生成层级大纲、章节计划，并按当前事件动态压缩历史。
- 论文报告人类与自动评估优于所测长篇故事基线。
- 公开仓库目前可见提交/发布/许可信息不足以作为生产依赖；本Task不复制代码，不运行不明来源的凭据或API配置。
- 专业价值：动态历史压缩、事件关系和章节规划。
- 限制：故事生成领域；论文结果不能替代本Task的跨专项验收。

来源：https://arxiv.org/abs/2506.16445

### 5.3 LitBench（EACL 2026）

- 43,827组训练故事偏好对、2,480组测试对，测试数据来自Reddit。
- 论文报告最强零样本评审模型与人类偏好一致约73%，训练后的Bradley–Terry/生成式奖励模型约78%。
- 专业价值：说明即使在创意写作，零样本LLM裁判仍有明显误差；针对性偏好训练可能提高判断。
- 限制：故事级评估；Reddit投票/社区偏好不能等同专业审美；主要是英文数据，不能直接覆盖中文与八类专项；数据/代码许可需单独核验，不能直接导入或再分发。

来源：
- https://aclanthology.org/2026.eacl-long.362/
- https://aclanthology.org/2026.eacl-long.362.pdf

### 5.4 WritingPreferenceBench（2026预印本）

- 1,800组人工偏好对：1,200英语、600中文；覆盖8个宏观类别和51个细分类。
- 11名经过筛选/培训的标注者（英语4、中文7）；最终偏好对要求至少2/3方向一致、评分差至少1，并检查显著长度差异。
- 论文报告：零样本LLM评审平均约53.9%；生成式奖励模型最佳英语约81.8%、中文约73.3%；结果存在明显体裁波动。
- 重要审查：论文声称对单对样本进行长度混杂筛查，但聚合统计中chosen/rejected平均长度仍有明显差异（英文约1450/840词，中文约1874/1458词）。这不直接证明筛选无效，但说明长度偏差仍应作为复核项。
- 许可：此前Task研究记录发现GitHub README与Hugging Face数据卡许可标注不一致；未澄清前不下载复用、不训练、不再分发。
- 专业价值：主观审美必须和语法/事实/长度等客观指标分开评价；中文偏好不能只用英文标准替代。

来源：
- https://arxiv.org/abs/2510.14616
- https://writingpreferencebench.github.io/
- https://github.com/WritingPreferenceBench/Writing-Preference-Bench

### 5.5 POLARIS（EMNLP 2026）

- 用结构化Story Quality Rubric作为LLM奖励，并用人类参考注入作为高奖励锚点，训练Qwen3.5-9B长篇故事能力。
- 论文报告在长度泛化和多个故事基准上有提升。
- 人类评估的实际规模有限：保留两名评审者，每人完成60个评估样本；总体分数的加权κ约0.364，ICC(A,2)约0.538，作者自己将其解释为中等一致性、存在噪声。
- 专业价值：16个核心+2个补充维度的结构化故事Rubric；长度泛化作为长篇写作压力测试；人类参考锚点可能用于评估/训练。
- 限制：只聚焦长篇故事；两名评审者不足以成为稳定的通用审美裁判；训练语料来自商业购买的短篇选集，不能直接复制原文或数据；不是本Task的通用写作系统。

来源：
- https://aclanthology.org/2026.emnlp-main.627/
- https://aclanthology.org/2026.emnlp-main.627.pdf

## 6. 综合判断：可复用的能力模式

| 能力模式 | 主要证据来源 | 建议复用程度 | 适用边界 |
|---|---|---|---|
| 项目事实/世界观/品牌资料作为可维护的Source of Truth | Sudowrite、Novelcrafter、WRITER、Jasper | 高 | 需版本、来源和任务相关性管理；不是自动事实验证 |
| 任务级上下文选择而非全库塞入 | Novelcrafter、DTSFO、Jasper | 高 | 需要检索/关联正确性测试 |
| 规划、写作、审稿、修订职责分离 | Auto-Graph、NovelAgent、Writing Agent、DTSFO、StoryWriter | 高 | 角色数量不等于能力；评审必须独立且有否决权 |
| 修订后重新审查，候选与正史隔离，人工批准后提交 | NovelAgent、DTSFO、Writing Agent | 高 | 尤其适合长期叙事、品牌事实与编辑工作 |
| 结构化质量Rubric + 盲评 + 评审理由 | Writing Agent、POLARIS、LitBench、WritingPreferenceBench | 高 | LLM裁判不能单独作为最终裁判；不同文体需不同Rubric |
| 滚动大纲/动态历史压缩 | DOC、StoryWriter、Sudowrite、Novelcrafter | 中高 | 长篇/连续项目优先，短文不应强制多层规划 |
| 经典语料统计驱动的场景结构约束 | StoryDaemon | 低/实验候选 | 只作为实验，不冻结成普遍文学规则 |
| 全自动并行生产与发布 | Auto-Graph | 低/待验证 | 只有在质量门、事实门和人工审批真实阻断时才有价值 |

## 7. 对本Task架构的独立建议

### 7.1 不采用“单一万能写作Agent”

推荐的研发方向是：**统一任务识别与质量治理 + 专项方法按需调用 + 项目来源按需装载 + 独立审稿闭环**。这是研究推导出的候选原则，不是已冻结的系统架构。

### 7.2 把知识分成用途，而不是先堆知识库

需要至少区分：
- 事实/来源：用户原始资料、权威来源、经核实事实、未知项。
- 项目/品牌：长期不变的定位、人物、产品、历史、术语、禁用表达。
- 专业方法：导演/编剧、纪录片、广告、文学、短视频、商业表达、编辑审稿等。
- 本次任务：受众、目标、渠道、时长、篇幅、创意边界、交付物。
- 经验证据：真实成功/失败案例、审稿理由、修订前后差异和适用条件。

这些是语义角色，不预先规定必须采用几个Skill、几个数据库或什么技术栈。

### 7.3 质量门必须分层

1. 硬性门：事实、来源、版权、合规、用户明确约束、结构完整性。
2. 专业门：叙事因果、受众、任务目的、领域知识、可执行性。
3. 审美门：原创性、情感、语言、节奏、细节、声音、风格。
4. 效果门：真实受众/客户反应、传播/转化或业务结果（适用时）。
5. 修订门：修改后重新检查；没有可证明的增益，不把修订轮数当作质量进步。

### 7.4 经验积累必须有来源与适用条件

不把一次成功文本或模型自评直接写成永久规则。每条经验至少记录：任务类型、来源、条件、问题、修改、结果、复测情况和证据等级。

## 8. 强模型基线：截至2026-12-12的候选

官方模型目录已发生更新，不能继续沿用旧的Opus 4.8 / Gemini 3.1 Pro作为“最新最强”默认名单。

| 厂商 | 当前候选 | 官方模型ID | 本Task建议 |
|---|---|---|---|
| OpenAI | GPT-6.2 Astra | gpt-6.2-astra | 首选主基线；初始reasoning effort用high |
| Anthropic | Claude Opus 5.5 | claude-opus-5-5 | 跨厂商强模型对照；从high effort开始 |
| Google | Gemini 4 Argon | gemini-4-argon | 跨厂商挑战模型；thinking_level=HIGH |
| Anthropic可选上限 | Claude Fable 5.2 | claude-fable-5-2 | 不默认加入；若Opus 5.5 high在长任务中不足，再按实测加入 |

依据：
- OpenAI官方将GPT-6.2 Astra定位为复杂推理旗舰，支持low/medium/high/xhigh/max；官方建议high用于困难任务，xhigh/max应先经评测证明增益。
- Anthropic官方当前建议大多数任务先用Opus 5.5；Fable 5.2面向最困难的长周期工作，若Opus 5.5高努力仍不满足要求再考虑。
- Google官方模型目录列出Gemini 4 Argon，支持LOW/MEDIUM/HIGH thinking levels；它是跨厂商挑战模型，不预设其文学写作一定更强。
- ChatGPT界面中的“GPT-6.2”产品标签不能自动等同于API模型ID gpt-6.2-astra。必须记录实际调用表面和模型ID。

来源：
- https://developers.openai.com/api/docs/models/gpt-6.2-astra
- https://developers.openai.com/api/docs/guides/reasoning
- https://platform.claude.com/docs/en/models/overview
- https://platform.claude.com/docs/en/models/fable-5-2/overview
- https://docs.cloud.google.com/gemini/platform/models/gemini/4-argon

## 9. BENCH-01基线现状与局限

现有文件：
- notes/2026-12-07-BENCH-01-baseline-draft.md
- notes/2026-12-07-BENCH-01-source-fidelity-diagnostic.md

现有GPT-6.2样本：
- 单次生成；无本Task专用Skill、无其他Agent、无生成后自我修订。
- 当前记录没有temperature、seed、精确token预算、API成本和完整调用遥测；没有独立空白会话证据。
- 来源忠实度诊断指出：遗漏老妇人丈夫被宪兵杀死的前史；弱化来信人Césaire Rivot与信件细节；四名士兵个体化不足；点火行动因果不够可视；双重母亲主题铺垫不足；10–12分钟时长未验证；伦理复杂性展开不足。
- 该样本只能标记为OBSERVED_ONCE / exploratory baseline，不可作为正式模型对照胜负结论。

## 10. 本轮决定与下一步

1. 保留并扩展以上成熟方法研究；不复制任何系统整体架构。
2. 以BENCH-01为高难度构造任务，另建受控v1.1输入包；不覆盖原始v1.0和既有GPT-6.2样本。
3. 先比较同一强模型的“简明任务提示”与“专业方法提示”，识别合理专业提示本身能带来多少增益。
4. 再以同一专业提示对照GPT-6.2 Astra、Claude Opus 5.5、Gemini 4 Argon；API不可用时可用产品界面做探索性比较，但必须标记参数不可控。
5. 只有在取得有意义的增益信号后，才对优胜条件做独立重复；不能用一次输出确定胜负。
6. 后续必须补充经授权的真实业务任务。当前没有已批准用于本Task的真实任务包；不得未经授权跨Task复制客户/品牌材料。
7. HOLDOUT-01继续封存。

## 11. 本轮未完成

- 未安装/运行Sudowrite、Novelcrafter、WRITER、Jasper或任何开源Agent。
- 未克隆、运行StoryDaemon、NovelAgent、Auto-Graph、DTSFO、Writing Agent。
- 未复现DOC、StoryWriter、LitBench、WritingPreferenceBench或POLARIS论文实验。
- 未生成新BENCH-01作品；未开展人类盲评。
- 未建立正式模型对照结果；未开始真实业务任务验收。
- 未开发Skill、运行时、数据库或上游接口。
- 未解封HOLDOUT-01。

**阶段结论：** 本轮完成成熟方案与评价方法扩展研究，形成了可复用方法清单和强模型候选名单；它是研究证据，不是本Task已经获得专业写作能力提升的证明。
