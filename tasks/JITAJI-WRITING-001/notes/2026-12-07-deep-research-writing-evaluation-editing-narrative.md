# JITAJI-WRITING-001｜写作评价、专业编辑与叙事控制深度研究 R01

- 日期：2026-12-07（Asia/Shanghai）
- Task ID：JITAJI-WRITING-001
- 上游：PERSONAL-AI-FOUNDATION-001
- 研究阶段：全球成熟研究与方法原始来源核验
- 本记录性质：论文正文、官方项目页、公开仓库README/License的实际阅读与专业对标；不是本Task自建系统的实测结果。
- 本轮没有生成新剧本、没有开发Skill、没有修改本地或其他Task资产。

## 0. 研究边界与完整目标保护

本轮重新完整读取Project Sources 01—04，并重新读取main治理文件、PROJECT_REGISTRY、registry.json、Task README、此前全部BENCH-01记录及上游三份原始范围/验收文件。研究仍服务于唯一主线：全球先进方案和专业方法对标，同时建立强模型高难度基线；针对实际缺口提炼方法并实现可运行机制；独立盲评、复杂实战、保留任务后再验收。

能力范围不变：八大核心能力、十二学科、四大通用创作能力、八类专项、专业知识支撑、大师方法、优秀/失败案例、独立审美判断和自我修正闭环。以下研究只覆盖其中部分证据，不得将本轮研究范围误认为项目完整覆盖。BENCH-01《四个名字》保留为探索样本，不作为项目主基准或全域正式验收。

## 1. WritingBench｜综合写作任务评价基准

### 原始来源与实际核验
- 论文：Yuning Wu et al., “WritingBench: A Comprehensive Benchmark for Generative Writing”，NeurIPS 2025 Datasets and Benchmarks Track。
- 论文：https://openreview.net/pdf/c7c71856c92377ff9eaac9b904f61b5b04702e41.pdf
- 官方仓库：https://github.com/X-PLUG/WritingBench
- 仓库README及LICENSE已通过GitHub Connector读取；仓库LICENSE为Apache-2.0。
- 官方论文正文、评估方法、实验训练配置及仓库执行说明已阅读。

### 方法与实现
- 1,000条写作任务，6个一级领域、100个细分领域，包含多材料输入和复杂约束。
- 构造流程采用模型生成/扩展任务、人工收集材料、人工筛选和修订。
- 每条任务由模型生成5条实例化评价标准，每条标准包含名称、说明和细粒度评分规则；人工检查标准合理性。
- 评价采用按标准逐项10分制评分并给出理由；另训练专用Critic模型。
- Critic基于Qwen2.5-7B-Instruct，使用155K条由Claude-3.7评分的数据训练；论文报告训练使用16×A100，3个epoch。
- 作者还用动态评价结果筛选写作数据：生成24K查询和回答，按细分领域保留得分靠前的样本，得到12K训练样本，再微调7B模型。论文报告该实验中的过滤后模型在其基准上超过相应大参数基础模型。

### 专业判断
值得复用的是“每个具体任务动态生成评价标准”，而不是所有写作任务共用固定打分表；同时把风格、格式、长度等任务约束单独识别并可拆分分析。
限制：它是通用写作任务基准，覆盖学术、商业、教育、政治法律、文学艺术、广告营销等；不能等同于专业文学审美、人物洞察、思想原创和大师级作品评价。Critic的155K训练标签来自Claude-3.7，而非全由独立人类专家逐条标注；存在评价模型继承上游模型判断偏差的可能。数据集/代码仓库Apache-2.0不能自动推定所有外部材料或数据源均可无限制商业使用，仍须逐项核验。
复现障碍：README要求用户自行接入Writer API；LLM Judge需要自行配置API，Critic需下载模型和配置推理环境。因此仓库并非开箱即用的本项目运行系统。
证据：VERIFIED（论文正文、仓库README、代码仓库LICENSE已读）；作者效果为SOURCE_REPORTED，未在本机复现。

## 2. WritingPreferenceBench｜中英文主观创作偏好

### 原始来源与实际核验
- 论文：Shuangshuang Ying et al., “Beyond Correctness: Evaluating Subjective Writing Preferences Across Cultures”，arXiv:2510.14616（2026-01-29版本信息见论文）。
- 论文：https://arxiv.org/pdf/2510.14616
- 官方仓库：https://github.com/WritingPreferenceBench/Writing-Preference-Bench
- 官方主页：https://writingpreferencebench.github.io/
- 仓库README及中英文数据文件实际读取；README声明数据与文档采用ODC-BY，要求署名并尊重所引用数据的原始许可。仓库没有单独LICENSE文件（GitHub API返回404），故当前依据是README中的许可声明，不应写成独立LICENSE文件已核验。

### 方法与实现
- 1,800个人类偏好对：英文1,200、中文600；8个大类、51个细分类别。类别覆盖小说、非虚构、功能文档、推广传播、幽默、诗歌、剧本、角色扮演。
- 两位有创意写作教学经验的人员设计/审核任务蓝图；扩展任务平均迭代修订3—5轮。
- 使用20个模型，每个查询按T=0.8生成5份回答。
- 先筛除明显语法、事实、理解和指令遵循缺陷，再进入主观质量评价，以避免把客观错误误当审美差异。
- 11位评审者：4位英文评审、7位中文母语评审；需通过资格考核，完成8小时量表培训；每个回答由3位评审按0—3分量表评价。
- 仅保留至少2/3评审方向一致、分差Δ≥1且无显著长度混淆的偏好对；另有双语专家抽样复核跨语言标准。
- 论文报告：序列分类Reward Model均值52.7%，零样本LLM Judge均值53.9%；生成式Reward Model明显更好。表1中RM-R1-Qwen2.5-7B报告英文81.8%、中文73.3%；但论文正文另一处概括称中文最佳生成式模型64.5%，与表1数字不一致。此处应保留为论文内部数值口径冲突，不擅自挑一个数字当统一结论。生成式模型优势、类别间大幅波动是更稳健的研究发现。
- 论文报告不同模型在类别间波动很大，单个模型在某些类别准确率可低至18.2%；模型规模增大也不保证跨类别稳定。

### 专业判断
这是目前本轮找到的最直接相关中文主观审美评估资源之一。关键价值不是“81.8%”这个数字，而是实验设计：先剥离客观错误，再让具备创作能力的评审按明确标准判断主观质量，并保留中文子集和跨语言验证。
限制：数据集规模对51个细分类别而言仍有限；8类写作不等于本项目八专项完整覆盖；人工评审质量和量表训练对结果有直接影响；其模型结果不能直接转化为本Task的Critic能力。其论文/README还显示，生成式RM在该数据集上有效，不等于显式推理天然能提高所有审美判断；模型/类别差异非常明显。
复用价值：研究评审培训、偏好对构造、主观与客观信号分离、类别级报告；不应未经本Task专家校准直接复制其分数阈值或把数据集作为全部审美知识。
证据：VERIFIED（论文正文、官方README、数据样例已读取）；模型效果SOURCE_REPORTED，未本地复现。

## 3. LitBench｜创意故事偏好Reward Model

### 原始来源与实际核验
- Daniel Fein et al., “LitBench: A Benchmark and Dataset for Reliable Evaluation of Creative Writing”，EACL 2026。
- 论文：https://aclanthology.org/2026.eacl-long.362.pdf
- ACL Anthology正式出版页：https://aclanthology.org/2026.eacl-long.362/
- 论文正文、数据采集、评测、局限、许可说明已阅读。论文称代码在GitHub、数据在Hugging Face，但本轮未取得可用代码仓库地址，不能宣称已审查代码实现。

### 方法与实现
- 训练集43,827个故事偏好对，测试集2,480对，来源主要是Reddit r/WritingPrompts。
- 用upvote和发布时间构造偏好信号；筛除低互动、过短/过长故事、投票差异不足的样本，并通过长度差分布修剪减少长度偏差。
- 训练Bradley-Terry和生成式Reward Model；对零样本LLM Judge做对比。
- 论文摘要报告最强零样本Judge Claude-3.7-Sonnet约73%与人类偏好一致，训练后的专用Reward Model约78%。
- 在线人类实验中，Reward Model偏好的故事被46位英美受试者选中的比例为56.4%，不是压倒性优势。

### 重要局限与反证
- 作者明确承认：Reddit upvote只是写作质量的噪声代理，会受到社区文化、幽默、发布时间、作者声誉等影响；把多维创作质量简化成单一轴。
- 测试集只释放Reddit评论ID及API rehydrate代码，用户仍拥有各自作品版权，作者不主张拥有或再许可这些内容；论文称提交时联系Reddit但未收到回复。不能把公开可访问等同于可随意复制、训练或商业再发布。
- 极重要的跨基准证据：作者将LitBench训练的模型迁移到其他编辑类/偏好基准时，LAMP-Test约47.77%、Art-or-Artifice约47.22%、Synthetic-Mirror约50.18%。这说明一个在LitBench内表现较好的Reward Model并不自动泛化到不同文本来源、编辑任务或创作场景。

### 专业判断
LitBench可作为英文网络短篇故事偏好的一个专门评价资源，但不能作为普适文学审美裁判，更不能代替专家对中文影视剧本、广告、品牌叙事和文化纪录片的评价。最重要的可复用结论是：评价器必须进行跨数据源、跨文体和真实新作品的外部验证；仅在训练同分布测试集上高分不构成通用审美能力。
证据：VERIFIED（EACL论文正文和许可边界已读）；作者效果SOURCE_REPORTED，未本地复现。

## 4. LAMP｜专业编辑行为与定向重写

### 原始来源与实际核验
- Tuhin Chakrabarty, Philippe Laban, Chien-Sheng Wu, “Can AI writing be salvaged? Mitigating Idiosyncrasies and Improving Human-AI Alignment in the Writing Process through Edits”，CHI 2025。
- 论文：https://arxiv.org/pdf/2409.14509
- 官方代码/数据：https://github.com/salesforce/creativity_eval/tree/main/Writing_Alignment
- 实际读取论文正文、官方Writing_Alignment README、根目录LICENSE及数据目录清单。
- 代码仓库LICENSE为BSD-3-Clause。README明确：不分发作为指令来源的New Yorker原文段落；公开LAMP生成文本、细粒度编辑等数据。第三方原文版权仍须尊重，BSD-3-Clause是代码仓库许可，不等于第三方原文许可。

### 方法与实现
- 18位有MFA创意写作背景的写作者，对1,057段LLM生成的文学小说/创意非虚构文本进行编辑，收集8,035条细粒度编辑。
- 归纳出七类常见AI写作问题：
  1. 陈词滥调（Cliché）
  2. 不必要/重复解释（Unnecessary/Redundant Exposition）
  3. 过度华丽辞藻（Purple Prose）
  4. 句子结构问题（Poor Sentence Structure）
  5. 缺乏具体性与细节（Lack of Specificity and Detail）
  6. 不自然的选词与措辞（Awkward Word Choice and Phrasing）
  7. 时态不一致（Tense Inconsistency）
- 研究者把“问题检测”和“问题重写”分成两个阶段；使用专业编辑示例构造few-shot提示，对问题片段做分类和局部重写。
- 三种段落版本进行匿名排序：原始LLM稿、专业写作者编辑稿、LLM自动编辑稿。600次偏好判断中，专业编辑稿最受偏好（约65%被排第一，平均排名1.5）；LLM编辑稿平均排名1.99；原始稿平均排名2.51。评审一致性Kendall's W约0.505，为中等一致。
- 研究中的自动编辑稿显著优于原始稿，但未达到专业写作者编辑水平。作者还发现使用专家标注问题位置或模型自动检测问题位置，两种自动编辑版本排名接近，提示该实验中重写质量可能比检测位置更成为瓶颈。

### 专业判断
可复用的不是简单“润色七项清单”，而是专业编辑的细粒度操作记录、问题类型—文本跨度—编辑意图—修改结果之间的关联，以及“检测”和“重写”分离评估的方法。
重大限制：研究主要针对文学小说和创意非虚构的段落级文本，不能直接迁移为整部剧本的结构审稿；作者明确指出段落编辑可能漏掉长篇整体结构/主题问题，也未在该研究中覆盖严格事实核验。不能将七类问题当作完整审美体系。
证据：VERIFIED（论文、仓库README、BSD-3 LICENSE、数据目录已读取）；论文实验结果SOURCE_REPORTED，未本地复现。

## 5. Help Me Write a Story｜反馈是否抓住最重要的问题

### 原始来源与实际核验
- Hannah Rashkin, Elizabeth Clark, Fantine Huot, Mirella Lapata, “Help Me Write a Story: Evaluating LLMs’ Ability to Generate Writing Feedback”，ACL 2025。
- 论文：https://aclanthology.org/2025.acl-long.1254.pdf
- 正式出版页：https://aclanthology.org/2025.acl-long.1254/
- 论文全文的任务定义、自动评测、人类评测和结果已阅读。

### 方法与实现
- 构造1,300篇故事，并人为植入写作缺陷，比较模型能否发现问题、反馈是否准确和具体、是否相关、建议能否修复问题。
- 测试八个模型，比较不同反馈提示形式、zero-shot和two-shot。
- 人类评测1,920条反馈，每条由3位评审评价。
- 评价维度包括反馈是否有效、正/负反馈类型、是否认为原文已足够好、正确性、错误检测、具体性、相关性等。
- 研究发现：模型能提供具体且看似合理的意见，但经常漏掉最重要的缺陷；错误检测和相关性明显弱于表面具体性；模型还难以判断何时应该提出批评、何时应该肯定作品本身已经足够好。

### 专业判断
这项研究直接反驳“审稿意见写得具体就等于审稿能力强”。专业总编辑必须识别主缺陷、区分症状和根因、判断批评优先级、判断作品是否已经足够好，并在修改后检查是否真正解决问题。评价审稿能力应比较“模型指出的首要问题”与专家判断的首要问题，而不是统计它提出了多少建议。
限制：研究集中在故事缺陷反馈及人工植入的错误，不等于完整的专业剧本审稿、品牌策略审稿或纪录片史实审稿。
证据：VERIFIED（ACL论文全文已读）；论文实验结果SOURCE_REPORTED，未本地复现。

## 6. DOC / PerSE｜长篇叙事结构控制与个体偏好评价

### DOC
- 论文：Kevin Yang, Dan Klein, Nanyun Peng, Yuandong Tian, “DOC: Improving Long Story Coherence with Detailed Outline Control”，ACL 2023。
- 项目主页：https://storyrl.github.io/
- 代码：https://github.com/facebookresearch/doc-storygen-v2
- 官方README、LICENSE、目录结构、论文项目页已实际读取；仓库LICENSE为Apache-2.0。
- 采用Premise → Plan → Story三阶段；详细提纲通过层级扩展生成，生成正文时逐段注入计划、当前故事状态和后续事件，控制故事与提纲对齐。
- 计划与前提以JSON形式输出，可由人编辑后再进入下一阶段；有利于将长篇创作中的结构决策从逐字生成中分离。
- 项目主页报告与Re3基线相比，人工评价中的情节连贯性、提纲相关性、趣味性分别提升22.5、28.2、20.7个百分点；仓库README报告7,000组情节偏好比较、403位评审者。
- README明确记录的已知问题包括：计划阶段过度生成角色、Chat模型的前提/计划多样性不足、建议采用vaguest-first而非breadth-first扩展；某些模型/参数组合未充分测试。默认依赖VLLM和logprobs reranking，并要求修改VLLM某一处兼容代码；原始测试模型以LLaMA2-7B-Chat和ChatGPT为主，不能视为当前环境开箱即用。
- 专业判断：DOC是长篇叙事规划和执行控制的成熟研究候选，不是通用写作系统。可复用层级提纲、计划状态控制、人类编辑计划、逐段一致性控制；不能把其事件树当作所有创作文体的固定公式。

### PerSE
- 同一项目主页列出“Learning Personalized Alignment in Evaluating Open-ended Text Generation”，论文：https://arxiv.org/pdf/2310.03304.pdf
- PerSE利用评审者历史评论、评分和偏好画像，对故事生成结果做个性化评价，并给出细粒度理由。论文报告其在特定个体偏好评价任务上相较GPT-4有提升。
- 专业判断：个性化偏好与独立专业审美必须分开。PerSE类方法可以研究“是否符合用户个人风格/口味”，不能让个人偏好覆盖事实、逻辑、专业标准和作品质量底线。

## 7. 专业写作原始方法补充

### Flower & Hayes（1981）认知写作过程理论
- 原文：Linda Flower & John R. Hayes, “A Cognitive Process Theory of Writing”, College Composition and Communication, 32(4), 1981, pp.365–387。
- 当前可读取文本入口：https://paperzz.com/doc/6836809/a-cognitive-process-theory-of-writing （原文内容镜像；正式引用应优先JSTOR/NCTE记录：https://www.jstor.org/stable/356600）
- 本轮实际读取原文文本。核心观点：写作不是线性“先构思—再写—最后修改”的流水线，而是多个思维过程嵌套、递归组织；写作是目标导向过程，作者会在写作过程中生成、修改甚至替换高层目标。
- 专业判断：不应将写作总监设计成机械执行固定九步的流程机器人。复杂创作需要根据新发现反复返回立意、受众、结构和语言决策；流程应可递归、可中断、可重设目标。

### Sommers（1980）修订策略研究
- Nancy Sommers, “Revision Strategies of Student Writers and Experienced Adult Writers”, College Composition and Communication, 31(4), 1980, pp.378–388。
- NCTE正式记录：https://publicationsncte.org/content/journals/10.58680/ccc198015930
- 当前可读取官方书目信息和摘要性介绍；全文付费，未读取全文。因此仅作为SOURCE_REPORTED研究入口，不将具体细节写成已完整核验。
- 候选研究价值：专家与学生作者的修订策略差异、修订不是单纯表面校对。

### Amabile（1982）Consensual Assessment Technique
- Teresa M. Amabile, “Social psychology of creativity: A consensual assessment technique”, Journal of Personality and Social Psychology, 43(5), 1982, pp.997–1013，DOI: 10.1037/0022-3514.43.5.997。
- 当前核验到原论文书目信息/摘要及后续方法综述对CAT的说明；未取得并完整读取原论文全文，故全文方法细节标记SOURCE_REPORTED。
- 方法启发：开放式创意作品由具备相关领域经验的外部专家独立评价，并检查评审之间的一致性；不是用一份通用客观量表假装能够定义所有创意。
- 专业判断：可作为专家审美评价的基础研究方向，需继续核验原论文及后续有效性研究，不能现在就把CAT当作已经校准的本Task评分标准。

## 8. 跨研究综合判断（INFERRED，待本Task实测）

### 8.1 评价不能是单一Judge或单一分数
不同来源各自测量不同对象：
- WritingBench：任务约束、格式、风格、长度、任务完成质量；
- WritingPreferenceBench：剥离客观错误后的主观创作偏好；
- LitBench：Reddit社区故事偏好代理；
- LAMP：专业编辑的局部问题识别和修改行为；
- Help Me Write a Story：能否找到主要问题并给出有效反馈；
- DOC：长篇计划与正文的连贯控制；
- PerSE：特定评审者的个体偏好对齐。
它们不可互相替代，也不能合并成一个不区分目标的“总分”。

### 8.2 评价层次应区分
待验证的评价机制至少要区分：
1. 硬约束与否决：事实、逻辑、版权、任务要求、信息来源、格式等。
2. 任务质量：作品是否完成该任务的商业/传播/叙事目标。
3. 文体专业标准：按影视剧本、广告、纪录片、文学等具体领域判断。
4. 主观审美与原创性：由经过校准的领域评审做匿名比较和给出理由。
5. 个人偏好：是否符合用户已确认的个人风格，不能覆盖前四层。
6. 修改增益：原稿、专家修订稿、模型修订稿盲态比较，验证修改是否改善根本问题。

以上是研究综合推断，不是已冻结架构或已实现机制。

### 8.3 修正应分层并可证明
LAMP表明局部问题检测、分类和片段重写可以成为可复现研究对象；Help Me Write a Story表明“意见具体”不等于“找到了最大问题”；DOC表明长篇结构必须有跨段落计划控制。由此推断，修正实验应区分局部语言/句法编辑、段落/场景级重构、全篇结构/立意级重写，并单独检查每层修改是否引入事实、因果、人物和风格新错误。不能只让模型说“已优化”。

### 8.4 专业方法必须有适用边界
LAMP的段落级编辑不能证明能修复整部作品的结构；DOC的故事大纲不能直接覆盖广告文案或非虚构；LitBench的Reddit偏好不能代替专家审美；PerSE的个人偏好不能取代专业判断；WritingBench的任务约束评分不能代表原创艺术质量。复用必须针对问题和场景，而非照搬完整系统。

## 9. 本轮研究的证据状态与明确缺口

VERIFIED：
- Project Sources 01—04及上游范围/验收原始记录本轮已重读。
- WritingBench论文、仓库README、Apache-2.0 LICENSE已读。
- WritingPreferenceBench论文、官方README、中英文数据样例已读；README声明ODC-BY，未发现独立LICENSE文件。
- LitBench EACL论文全文及Reddit数据权利说明已读。
- LAMP论文全文、官方README、BSD-3-Clause代码LICENSE、数据目录说明已读。
- Help Me Write a Story ACL论文全文已读。
- DOC项目页、代码README、Apache-2.0 LICENSE及已知问题已读。
- Flower & Hayes 1981原文文本已读；Sommers 1980官方书目和摘要信息已读；Amabile 1982仅核验到书目/摘要及后续方法说明。

SOURCE_REPORTED：
- 所有论文作者报告的指标、模型优势和人类研究结果；本Task尚未独立复现。
- Amabile CAT具体方法细节和Sommers全文方法细节。

UNVERIFIED：
- 各数据集是否允许本项目直接下载、长期保存、商业训练或再分发的完整法律结论；公开数据和仓库代码许可不等于所有底层文本授权。
- WritingBench Critic、LitBench Reward Models、DOC在当前Mac/模型环境能否运行。
- 各方法在中文长篇剧本、品牌叙事、纪录片、商业文案上的迁移增益。
- 现有项目Skill是否包含可达到上述方法深度的机制。

NOT DONE：
- 尚未运行任何第三方benchmark或模型权重。
- 尚未建立专家评审组、量表校准和保留测试集。
- 尚未完成十二学科系统研究、全部大师原著方法研究、八专项分别对标。
- 尚未进行本Task的强模型多任务基线和Skill消融对照。
- 尚未派发Antigravity；Codex尚未完成有效跨模型写作输出。

## 10. 返回研发主线的具体判断

本轮研究足以推翻三种低质量做法：
- 不能用单一LLM Judge作为专业审美总编辑；
- 不能把通用文本润色当作根本性修改；
- 不能把长篇大纲控制当作全领域写作能力。

本轮值得继续深挖的研究资产：
1. WritingBench：动态任务标准、约束拆分、材料型任务；
2. WritingPreferenceBench：中英文主观偏好、专家校准和偏好对构造；
3. LAMP：专业编辑意图、七类局部缺陷、修改前后对照；
4. Help Me Write a Story：首要问题检测、批评/肯定校准；
5. DOC：长篇结构控制、计划可编辑性；
6. Flower-Hayes / Bereiter-Scardamalia / Sommers：递归写作、知识转化和专家修订过程（后两者仍需原始全文进一步核验）。

下一阶段不是立即开发Skill，而是继续全球成熟方案和原始专业方法对标，尤其补足：
- 独立创意评审与Amabile CAT原始研究；
- 中文专业写作者、编辑和导演的修订行为；
- 影视剧本/广告/纪录片/品牌叙事各自专业评价方法；
- 大师原著和具体作品的可操作方法提炼；
- 高难度任务集如何避免模型训练污染、提示泄漏和评审偏见。

本记录不改变项目范围、不冻结架构、不新增管理系统、不恢复旧暂停路线。所有下一步必须返回JITAJI-WRITING-001主线。
