# 商业产品故事短剧创作 Skill V0.2.0 升级设计与差距审查｜R1

- Task ID：COMMERCIAL-FILM-CONTENT-001（PROPOSED；本轮未修改权威注册表）
- 所属 Project：商业产品短剧创作方法研究与实战
- 日期：2026-11-26
- 目标 Skill：commercial-product-story-short-film
- 当前正式/活动目录：`~/.agents/skills/commercial-product-story-short-film/`（V0.1；本轮未修改）
- 原候选目录：`~/.agents/skill-candidates/commercial-product-story-short-film-v0.2.0-candidate/`（已存在但不完整；本轮保留未修改）
- 本轮独立修订候选：`~/.agents/skill-candidates/commercial-product-story-short-film-v0.2.0-candidate-r1/`
- 状态：PROPOSED / CANDIDATE / NOT_RUNTIME_VALIDATED / NOT_CROSS_CATEGORY_VALIDATED
- 本轮未修改R0.2.1方法基线、交接标准、main、PROJECT_REGISTRY或其他Task。

## 1. 用户决策与本轮任务边界

用户明确：
1. 不再修改《十分钟后再走》成片；该片作为实战诊断样本保留。
2. 将R0.2.1方法基线转化的商业短片内容Skill进行升级。
3. 用户/同事反馈指出剧情生硬，用户本人感到整体拖沓；升级必须解决两类不同问题，不能简单等同于缩短台词或加快剪辑。
4. 后续可选另一款青梅酒做新实战，创作必须不同，不得照搬《十分钟后再走》的朋友聚餐、十分钟倒计时、老朋友等待、温情留下等具体情节。

## 2. 本轮直接读取来源与证据

### GitHub（当前建设分支）
- R0.2.1方法基线：`tasks/COMMERCIAL-FILM-CONTENT-001/notes/商业短片内容创作方法基线_R0.2.1_2026-11-25.md`，Blob `32b511c857b72d596d818cd5438e68c072afbb1f`。
- 内容—导演交接标准R0.2.1：`tasks/COMMERCIAL-FILM-CONTENT-001/artifacts/商业短片内容策划—导演制作交接标准_R0.2.1_2026-11-25.md`，Blob `086109526f8c84617ce86ce976975c379e8c6a1d`。
- 参考样片机制研究R0.1：Blob `9502becd39e0c94756cabbc31b1284baab8432b5`。
- 参考样片逆向研究R0.2：Blob `8ded3177bcb699f34dbbfb9c4b49b00332c72d6c`。
- 《商业短片从创意概念到完整故事的构建机制研究R0.1》：Blob `19df873cd5fb8a0c727896b0444ce7271573640d`。
- 《商业短片完整文案创作与视听信息组织机制研究R0.1》：Blob `dcc3cb5e61142256780c081721e9dd2b8e784586`。
- R0.2.1专业审阅报告：Blob `3ffe485f6e86c40e55f2baaec46a0671b65f0545`。
- Task README、R15、Stage19 Skill V0.1构建记录均已直接读取。

### Mac本地（Mac Remote）
已读取现有V0.1 Skill主文件及8份references、agents/openai.yaml；也检查了原候选V0.2.0目录中的SKILL.md、模板、验收测试、自然度参考文件和来源追溯文件。

## 3. 差距审查结论

### 3.1 R0.2.1基线并非缺少原则
原始R0.2.1已包含：
- 创意领域判断与概念筛选；
- 主体、目标/问题/未知、阻碍/选择/变化、产品角色和结果；
- 故事/信息推进、观众体验/反应、产品/品牌价值三条横向线；
- 对白目的、旁白分工、真人试读；
- 每段新增价值、超时先删冗余；
- SCRIPT_READTHROUGH、ANIMATIC_TIMING、ROUGH_CUT_TIMING三阶段时长验证。

因此，本次不修改R0.2.1，不重建理论。核心差距在于V0.1 Skill没有把部分方法转化为充分明确的创作前决策、写作中强制检查和输出后诊断。

### 3.2 V0.1 Skill当前缺口
- 有故事自然原则，但缺少系统的创意发现与抗模板检查。
- 有因果原则，但缺少逐个关键动作的动机/后果压力测试。
- 有每段新增价值原则，但没有节拍表与明确的删除/重复/对白必要性检查。
- 有试读要求，但没有把真人反馈变成可记录、可复测的诊断流程。
- 缺少独立的节奏/信息密度参考模块。
- 验收用例仍偏向静态规范，不足以测试“同一产品两代Skill对照”“换品类抗模板”“自然度与节奏分开诊断”。

### 3.3 现有V0.2.0候选的现场状态
原候选目录已存在，不应覆盖。它新增了 `09_story_naturalness_and_causality.md`，但主SKILL.md仍是V0.1内容，模板和验收仍为V0.1，09文件末尾的“输出要求”未完成，且没有节奏模块。因此原候选不是完整可用的V0.2.0。

## 4. V0.2.0 Candidate R1设计

升级为四项互相衔接的能力：
1. **创意发现引擎**：从产品真实价值、受众行为、具体情境、品类表达和观看承诺发现内容；在内部比较真正不同的内容引擎/观察角度；防止复制最近案例。
2. **自然故事与因果引擎**：分清洞察、创意概念和故事执行；关键动作写明人物当下目标、动机、对象、预期反应和局面变化；建立触发—需求—行动—阻碍/新信息—选择—后果—回报；允许风格化，但要求作品内部自洽。
3. **文案与节奏引擎**：先节拍表、后对白；对白每句有行动目的；无对白版检验；新增价值、删除、重复、对白必要性、画面优先测试；超时先删重复信息，不先加速或快剪；给有意义的沉默、观察和体验留空间。
4. **创作质量审查引擎**：分开诊断剧情生硬、信息拖沓、产品植入生硬、事实/合规问题和试读问题；明确回退到创意、故事、节拍或对白层，而不是只给“更自然”“加快节奏”等泛化意见。

## 5. 新增/修改候选文件

目标候选目录：`~/.agents/skill-candidates/commercial-product-story-short-film-v0.2.0-candidate-r1/`

计划文件：
- 更新 `SKILL.md`，把创意发现、自然因果、节奏与验收真正接入工作流。
- 更新 `agents/openai.yaml`，使Skill描述体现创意发现、自然叙事和节奏控制。
- 更新 `references/05_working-templates.md`，加入创意发现卡、因果卡、节拍表、试读反馈记录。
- 更新 `references/06_user-specific-creative-defaults.md`，记录不再修改《十分钟后再走》及下一款青梅酒不得复用具体情节。
- 更新 `references/07_source-provenance.md`，记录本轮实际来源和候选目录状态。
- 更新 `references/08_skill-acceptance-tests.md`，增加只读诊断、另一款青梅酒全新创意、自然度压力、节奏密度、跨品类抗模板测试。
- 完成 `references/09_story_naturalness_and_causality.md`。
- 新增 `references/10_pacing_and_information_density.md`。

以上仅是本地候选内容设计/写入，不代表已安装或已启用。

## 6. 验收设计

静态验收：
- 必需YAML frontmatter；
- SKILL.md行数低于500行建议上限；
- references路径完整、链接无错；
- 09/10模块完整；
- 不存在将R0.2.1 A-H误写为A-I的来源错误；
- 原V0.1、原V0.2.0候选与R0.2.1均未被覆盖。

能力验收（尚待执行）：
- Case 0：《十分钟后再走》只读诊断，区分生硬与拖沓，尊重用户不修片决定。
- Case 1：另一款青梅酒全新创意，不迁移《十分钟后再走》人物关系/倒计时/聚餐情节。
- Case 2：自然度压力测试。
- Case 3：节奏与信息密度压力测试。
- Case 4：不适合人物故事的产品能否选择过程/体验/证据路径。
- Case 5：茶器、家电等跨品类抗模板。
- Case 6：局部修改与版本保护。

必须区分静态文件检查、当前助手按规则生成的演示、目标客户端Skill触发、真人试读、导演交接和真实成片；前者不能替代后者。

## 7. 新青梅酒实战原则

- 《十分钟后再走》只作为诊断案例，不修片。
- 下一款青梅酒的品牌/SKU需由用户提供，或另行从可核验官方资料确定；本记录不虚构新产品事实。
- 创意发现从新产品本身和受众情境开始，不预设人物故事、餐桌、朋友、倒计时或温情结尾。
- 先形成一个有专业理由的推荐创意，再写完整故事与AV Script。
- 用户批准创意方向后进行真人试读；未试读不标记SCRIPT_READTHROUGH完成。

## 8. 当前限制与下一步
- R0.2.1仍CANDIDATE / NOT_FROZEN / NOT_CROSS_CATEGORY_VALIDATED。
- V0.2.0 Candidate R1仅为候选，不代表Skill已加载到ChatGPT/Codex运行环境。
- 本轮不改正式Skill目录，不安装、不启用、不改Skill lock。
- 下一步：完成本地静态检查与回读；将设计说明、阶段记录和必要Skill源文件镜像到本Task的GitHub建设分支；之后由用户审阅，再决定是否安装/启用及执行真实模型测试。
