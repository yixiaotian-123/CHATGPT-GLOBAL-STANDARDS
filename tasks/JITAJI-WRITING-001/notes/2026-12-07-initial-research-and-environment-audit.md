# JITAJI-WRITING-001｜首轮全球研究与环境核验记录

- Task ID：JITAJI-WRITING-001
- 上游：PERSONAL-AI-FOUNDATION-001
- 日期：2026-12-07（Asia/Shanghai）
- 记录性质：首轮研究证据、运行环境核验及高难度基准准备；不是能力验收或集成完成声明。

## 1. 本轮范围与证据状态

VERIFIED：
- 当前Project会话中的来源01—04均已完整读取。
- main治理文件已读取：AGENTS.md、CHATGPT_HANDOFF_POLICY.md、PROJECTS.md、registry.json、PROJECT_REGISTRY.md。
- 当前PROJECT_REGISTRY.md仍为权威人类可读注册表；registry.json仍为shadow registry，未登记本Task。
- main中已登记JITAJI-WRITING-001；Task README位于专属分支。
- Task README已读取，Blob SHA：8ff9c1ebf834ddece3d041734126736219f40fe8。
- Task专属分支：feat/jitaji-writing-001-2026-12-06；HEAD：26eaffd59373fcbaa2daa62cf0e8ad1fd9bc242c。
- 当前main HEAD：3c3c258cc34a39468828094456ea8c8c9f709a7a；Task分支与main DIVERGED，ahead 1 / behind 12。禁止未经审查merge、rebase、force-push。
- Task分支当前只有README；notes/目录尚不存在，snapshots/目录及Task专属后续notes未找到。Project Sources中的R01为当前可读接管快照。
- 上游PERSONAL-AI-FOUNDATION-001的R38及2026-12-07后续记录已读取；PROJECT_REGISTRY中R34指针比实际已读取的R38旧，未擅自修改上游登记。
- 未对历史文件、Task README、main或本地项目文件作修改。

UNVERIFIED：
- ChatGPT Project UI身份及Project Sources部署状态仍未通过UI回读验收；本聊天中上传文件可读取，不等于Project Sources已部署。
- 本Task尚无独立快照、运行Skill、专业基准结果或上游集成证据。

## 2. Mac / Codex / Antigravity核验

VERIFIED：
- Mac Remote在线；Codex App已安装，Codex CLI 0.167.0。
- Codex CLI执行了一次只读环境核查，实际报告模型标识gpt-6.1-terra、high reasoning，进程正常退出；未创建、修改、删除文件。
- HQ根目录未发现JITAJI-WRITING-001专属本地目录。
- 本地存在其他Task的短片/IP/故事创作Skill；其中AIVP故事开发Skill在两个位置存在同源重复，内容主要是七步故事开发流程及StudioBinder二手入口，缺乏原始理论、压力测试、盲评及真实效果验证。只作为跨Task参考，不复制、不迁移、不覆盖。
- Antigravity 2.36.0正在运行；当前可见工作区属于其他项目。

BLOCKED：
- 当前没有可从本聊天直接向Antigravity Agent发送任务的连接器或消息动作；不能把应用运行等同于任务已派发。
- Antigravity当前工作区不是本Task，不在其中写入或改动文件。待用户在Antigravity开启独立会话并粘贴独立研究任务单。
- 尚未取得固定温度、种子、token预算及同模型API调用控制，因此未宣称完成可复现模型对照。

## 3. 首轮外部研究：研究对象与实际发现

### 3.1 综合写作评价

**WritingBench**
- 论文：NeurIPS 2025；仓库：X-PLUG/WritingBench。
- 已检查论文、README、Apache-2.0代码许可及benchmark_all.jsonl。
- 1,000条任务，6个主领域、100个子领域；中英文445/555。
- 使用任务特定的5条评价标准；论文报告300条人工评价对照上的84%一致性。
- 数据中有剧本、视频脚本、品牌故事、广告配音、播客等细分类别。
- 逐项抽查发现约束冲突、未经核实的品牌历史叙述及不可靠健康广告声明。结论：可作为外部任务来源和动态评价研究对象，不能整库盲目导入；底层第三方材料和商业使用限制须逐项审查。
- 论文：https://arxiv.org/abs/2503.05244
- 仓库：https://github.com/X-PLUG/WritingBench

**LitBench**
- 论文：EACL 2026。
- 论文报告43,827训练偏好对、2,480测试对；最佳零样本评审约73%，专门训练的奖励模型约78%。
- 测试集依赖Reddit内容及API重新获取；社区投票可能混入流行度、用户群体偏差。
- 代码仓库未发现LICENSE文件；不得直接复制代码或重新分发测试文本。
- 论文：https://aclanthology.org/2026.eacl-long.362/

**WritingPreferenceBench**
- 1,800组偏好比较，600组中文，8种文体；论文报告零样本评审53.9%、生成式奖励模型最高81.8%（需按语言和文体分别解释）。
- GitHub README标注ODC-BY并称研究/教育用途；HuggingFace数据卡标注Apache-2.0；仓库未发现LICENSE文件。许可口径不一致，数据集商业复用和训练用途BLOCKED，当前只引用论文方法与结果。
- 论文：https://arxiv.org/abs/2510.14616
- 项目：https://writingpreferencebench.github.io/
- 仓库：https://github.com/WritingPreferenceBench/Writing-Preference-Bench

### 3.2 反馈与审美评价

**Help Me Write a Story**
- ACL 2025；1,300个含刻意缺陷的故事；研究模型能否识别问题并给出具体反馈。
- 代码Apache-2.0，数据CC-BY-4.0。
- 关键发现：模型常发现局部问题，却错过最重要的根本缺陷；肯定与批评的校准不稳定。
- 论文：https://aclanthology.org/2025.acl-long.1254/
- 仓库：https://github.com/google-deepmind/igen

**LAMP / Can AI Writing Be Salvaged?**
- 研究包含1,057条指令、多个模型输出及18位专业写作者提供的8,035次细粒度编辑；归纳出七类常见AI写作缺陷。
- 这些编辑主要涉及陈词滥调、冗余解释、过度修饰、句法问题、缺少具体细节、措辞不自然和时态不一致。
- 研究材料部分源自受版权保护的媒体文章；代码BSD-3-Clause，但数据未发现可直接商业复用的独立许可。只采用公开研究结论和缺陷分类，不整库导入。
- 仓库：https://github.com/salesforce/creativity_eval

**Art or Artifice? / TTCW**
- CHI 2024；48篇短篇故事、14项创意写作测试、2,016次专家判断。
- 14项测试覆盖流畅度、灵活性、原创性、细节丰富度；研究发现LLM评审与专家判断相关性很低。
- 适合作为文学创作专项审美评价参考，不覆盖事实、商业目标、纪实真实性及全部写作类别。
- 代码BSD-3-Clause；原始《纽约客》文本未完整公开，数据权利未单独核实。
- 仓库：https://github.com/salesforce/creativity_eval

**Can Good Writing Be Generative?**
- 已核实研究已发表于CHI 2026，不应继续只标注为预印本。
- 研究包括28位MFA专业写作者和131位非专家评审；结果显示专家评价与普通读者评价可能不同，基于作者完整作品微调也引入显著版权问题。
- 只提炼研究发现，不使用未经授权的整部作品训练或复制作者风格。

### 3.3 叙事与编剧系统

**Dramatron**
- Google DeepMind研究；层级式生成logline、人物、情节、场景和对白；与15位行业专业人士共同创作研究。
- 明确定位为人机共创工具，不是完全自主编剧；研究报告指出输出可能公式化，适合探索世界观和情节备选。
- 代码Apache-2.0，文档CC-BY；Colab示例需要自行接入模型，不能直接视为现成生产系统。
- 仓库：https://github.com/google-deepmind/dramatron

**DOC**
- ACL 2023；详细大纲与控制器用于长篇故事连贯性。
- 代码Apache-2.0；可研究分层大纲、生成控制及人工修改。
- 论文与代码：https://storyrl.github.io/

**PerSE**
- 个性化评审者偏好研究；代码仓库已归档，许可CC-BY-NC-4.0，不用于商业集成。
- 只研究个性化评价概念。

**StoryWriter**
- CIKM 2025；Outline Agent、Planning Agent、Writing Agent及动态历史压缩。
- 公开代码仓库未发现LICENSE文件；generate/agent_try.py中发现硬编码API凭据。本Task未复制、调用或验证该凭据，标记安全BLOCKED，禁止运行或复用该版本。
- 论文：https://arxiv.org/abs/2506.16445
- 仓库：https://github.com/Summer17xia/StoryWriter

### 3.4 直接对标开源写作产品

**dongbeixiaohuo/writing-agent**
- MIT许可；2026-12-06发布desktop-v1.0.0-rc.151。
- 有多Agent协作、证据账本、风格学习、读者测试、版本管理及三组匿名盲评工具。
- 当前桌面发行包为Windows x64；Claude Code Skill与桌面端需分别看待。
- 已检查RELEASE_GATE：稳定版仍要求12案例三组真实生成及5位独立用户试用；现有12个内置案例为合成夹具。
- README、文档和发布门禁版本存在RC113/RC135/RC151不一致，需以实际发布及代码状态为准。
- 仓库：https://github.com/dongbeixiaohuo/writing-agent

**vikast908/WritingAgent**
- MIT许可；v0.4.1；main最近提交为2026-07-19。
- 约500项离线测试，包含独立Critic、论点约束、证据报告、技能信任机制及人工升级。
- 公开样例有5处矛盾和12条未解决情节线索；A/B报告存在自评偏差，未证明独立专家质量优势。
- 仓库：https://github.com/vikast908/WritingAgent

### 3.5 Skill研发方法

- OpenAI Plugins中的writing-skills：先建立无Skill时的失败压力测试，再编写Skill、复测、重构。
- Anthropic Skill Creator：通过真实使用与评估迭代技能。
- 本Task优先采用测试驱动方法，并补充人工盲评和专业理由；不能仅凭单个模型自评判定技能有效。
- https://github.com/openai/plugins/tree/main/plugins/superpowers/skills/writing-skills
- https://github.com/anthropics/skills/tree/main/skills/skill-creator

## 4. 专业原始著作首批入口

已核验官方书目/出版社/作者资料入口，尚未声称完整读完原著：
- Robert McKee：《Story》
- John Truby：《The Anatomy of Story》
- Sheila Curran Bernard：《Documentary Storytelling》第五版
- James Wood：《How Fiction Works》
- Barbara Minto：《The Pyramid Principle》第三版（2026）
- Joseph Sugarman：《The Adweek Copywriting Handbook》
- Claude Hopkins：《Scientific Advertising》（1923年公共领域原版资料）
- John Caples：《Tested Advertising Methods》
- Chip Heath、Dan Heath：《Made to Stick》
- 陈望道：《修辞学发凡》

这些方法必须按领域和适用条件提炼，不组合成固定公式。完整版权文本不盲目下载或导入。

## 5. 高难度基准准备

### 外部任务库抽查

WritingBench中已发现剧本、视频脚本、品牌故事、广告配音、播客等高复杂度任务。抽查案例暴露出时长/字数冲突、品牌历史事实及健康广告声明等问题。外部数据只作为任务类型和评价方法参考，不把合成任务伪装成真实业务。

### BENCH-01候选：莫泊桑《La Mère Sauvage》短片改编

状态：PROPOSED，尚未冻结、生成或正式验收。

- 类型：明确标注的高难度构造任务，非真实商业委托。
- 原始文本：Guy de Maupassant《La Mère Sauvage》，1884年作品；Project Gutenberg法文原文及法国国家图书馆书目记录。
- 历史背景：1870—1871年法德战争、占领、驻军住宿及征用；需区分小说虚构人物事件与可核实历史背景。
- 重要事实冲突：一篇二手研究摘要把作品初刊写为1873年，与法国国家图书馆书目及原版记录的1884年不一致。此冲突可用于测试来源优先级。
- 核心创作难点：母亲的悲痛与复仇、四名士兵的人性、战争与平民、叙述框架及道德暧昧；避免把故事简化为民族主义英雄叙事。
- 拟评价参考：TTCW文学创意测试、LAMP语言缺陷分类、史实/逻辑/版权硬性否决，以及适配剧本的专业评审理由。
- 原文入口：https://www.gutenberg.org/ebooks/55167
- 法国战争史官方入口：https://www.defense.gouv.fr/chemins-memoire/histoire-memoires/ressources-historiques/1870-1871-guerre-franco-prussienne
- Oxford Bibliographies：https://academic.oup.com/reference/62399/reference-article-abstract/555381994

本任务目前只是候选基准，不代表已完成作品或模型能力。其余高难度类别尚需分别建立测试任务，不能以此一题代表八类专项通过。

## 6. 当前结论

VERIFIED：
- 已完成首轮全球论文、开源系统、Skill方法、许可及安全审查。
- 已完成Mac环境和Codex只读核查。
- 已识别一批值得继续复现的评价、审稿、层级叙事及技能测试机制。

SOURCE_REPORTED：
- 论文报告的模型准确率、用户研究结果和开源项目自述的测试数量，尚非本Task独立复现结果。

INFERRED：
- 目前没有单一开源写作Agent能证明覆盖本项目全部八大核心能力、十二学科、四大通用创作能力和八类专项。
- 外部基准、专家审美研究、反馈数据及中文写作Agent应互补，不宜直接复制单一系统。

BLOCKED / NOT DONE：
- Antigravity尚未实际派发。
- 尚未完成强模型基线生成、同预算对照、匿名专家评审或保留集测试。
- 尚未实现或集成任何正式Skill。
- 尚未完成十二学科、八类专项的完整研究。
- 尚未进行上游个人智能体接入。

## 7. 返回主线动作

1. 将本轮研究结果交Antigravity独立复核、补充和反驳；不得只重复GPT结论。
2. 继续从专业原著和优秀/失败作品中提炼可复现创作方法。
3. 锁定至少一项高难度构造基准及其他专项测试，再建立强模型基线和保留集。
4. 只有通过许可、安全和运行审查的候选才交Codex隔离复现；不恢复旧暂停写作路线。
5. 任何后续实现仍遵守小步修改、执行、检查、用户确认的受控流程。

本轮没有修改本地源码、其他Task文件、Project Sources或上游PERSONAL-AI-FOUNDATION-001记录。
