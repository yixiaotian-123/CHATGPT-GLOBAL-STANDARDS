# STAGE RECORD｜商业产品故事短剧创作 Skill V0.2.0 Candidate R1

- Task ID：COMMERCIAL-FILM-CONTENT-001（PROPOSED；未修改权威注册表）
- 所属Project：商业产品短剧创作方法研究与实战
- 日期：2026-11-26—2026-11-27
- 阶段：20｜SKILL_V0.2.0_CANDIDATE_R1
- 仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- 分支：feat/commercial-film-method-handoff-2026-11-25
- 设计说明：notes/商业产品故事短剧创作Skill_V0.2.0升级设计与差距审查_R1_2026-11-26.md
- Case 0报告：notes/CASE0_十分钟后再走只读诊断报告_V0.2.0-CANDIDATE-R1_2026-11-26.md
- 本阶段状态：LOCAL_CANDIDATE_CREATED / STATIC_CHECK_PASSED / CASE0_MANUAL_APPLICATION_OBSERVED_ONCE / NOT_RUNTIME_VALIDATED / CASE1_BLOCKED_PENDING_NEW_SKU_SOURCE

## 1. 用户明确决策
- 用户决定不再修改《十分钟后再走》成片。
- 用户/同事反馈“剧情生硬”，用户本人反馈“整体拖沓”。
- 要求升级R0.2.1方法基线转化的商业短片内容Skill。
- 下一款青梅酒可以作为新实战，但必须重新发现内容，不沿用《十分钟后再走》的朋友聚餐、十分钟倒计时、老朋友等待和温情留下等具体情节。

## 2. R0.2.1与V0.1差距审查
R0.2.1已具备创意概念、故事因果、对白行动目的、每段新增价值、真人试读及分阶段时间验证等原则。本轮不修改R0.2.1。
V0.1 Skill的问题在于：创意发现与抗模板检查不足；关键动作动机/后果检查不够操作化；没有节拍表和逐段删除/重复/对白必要性检查；试读反馈没有形成可记录的诊断闭环。
Mac上既有V0.2.0候选目录仅新增未完成的09故事自然度参考文件，主SKILL.md、模板和验收仍是V0.1，且没有节奏模块。原目录已保留未修改。

## 3. 本地候选文件
- 当前V0.1目录：/Users/jitaji/.agents/skills/commercial-product-story-short-film/（本轮未修改）
- 原V0.2.0候选：/Users/jitaji/.agents/skill-candidates/commercial-product-story-short-film-v0.2.0-candidate/（保留未修改）
- 本轮R1候选：/Users/jitaji/.agents/skill-candidates/commercial-product-story-short-film-v0.2.0-candidate-r1/

R1候选包含：
- SKILL.md：258行，更新为创意发现、自然因果、节奏与信息密度、质量审查四项能力。
- agents/openai.yaml：更新描述和default prompt。
- references/05_working-templates.md：创意发现卡、故事因果卡、节拍表、试读反馈和最终审查。
- references/06_user-specific-creative-defaults.md：记录不修《十分钟后再走》及新青梅酒不得复用其具体情节。
- references/07_source-provenance.md：本轮来源和本地候选状态。
- references/08_skill-acceptance-tests.md：只读诊断、另一款青梅酒全新创意、自然度、节奏、跨品类和局部修改用例。
- references/09_story_naturalness_and_causality.md：完整故事自然度和因果检查。
- references/10_pacing_and_information_density.md：节拍、信息密度、删改测试、试读反馈及超时修复顺序。
- 原有references/01—04保留不变。

## 4. 静态验证
- SKILL.md YAML frontmatter存在；
- SKILL.md 258行，低于500行建议上限；
- references/01—10均存在且非空；
- 候选目录文件清单完整；
- SKILL.md及本轮变更文件已计算SHA-256；
- 本轮通过Remote回读SKILL.md、09、10和08，内容与写入结果一致。
- 一次12文件批量回读请求失败（Result could not be stored）；随后关键文件单独回读成功。其余本轮修改文件有写入成功回执及静态文件检查，仍应在后续完整核验中补读。

## 5. Case 0｜《十分钟后再走》只读诊断
### 输入与实际核验
- 用户上传原始剧本《十分钟后再走.docx》，完整读取4页；SHA-256：a989757905ac88adb2baf4a3accbd8ba5ecdb82c10f54dcce2b103f40949ca45。
- 用户上传实际视频《十分钟后再走(小版本).mp4》，容器时长96.208333秒；画面480×854、24fps；SHA-256：f0fb02b4a9ac182987c50430352d820c08be84ef0e9b8600d3f85e24e13d3c0a。
- 已检查全片低帧率联系表、镜头变化附近帧和片尾64—96秒；本轮未完成音轨逐字转录及真人试读。
- 同事“剧情生硬”、用户“整体拖沓”目前是SOURCE_REPORTED，不是量化观众研究。

### 诊断结论
- 剧情生硬：产品知识通过观众教学式问答呈现；产品停留在“桌上话题”，未进入人物行动因果；阿远离开后又返回的情绪决定缺少完整可见的视线—反应—选择铺垫；产品和朋友关系两条线并排，互相推动不足。
- 节奏拖沓：开场反复确认“只坐十分钟”；产品差异通过误解、解释、复述、确认重复表达；第三场多轮对白重复“酒与饭的关系”；“我今天想加时”与“今天我陪你慢慢吃”部分重复完成留下这一决定。
- 脚本标注85—90秒，实际视频96.208秒，超出目标上限约6.2秒。
- 视频片尾产品叠字为“以梅成酒，认真对待每一餐。”，后续品牌卡可见“成功人士的后备箱酒”；与剧本文件中的“以梅成酒，让每一餐，都有意义。”不同，需保留版本差异，不擅自判定品牌策略。
- 保留有效部分：十分钟限制的可视化入口、朋友间调侃、“我今天想加时”回扣、产品差异清晰表达、认真准备饭局的情感方向。

### 证据边界与验收
- Case 0报告：notes/CASE0_十分钟后再走只读诊断报告_V0.2.0-CANDIDATE-R1_2026-11-26.md；报告Commit：ccdaaa9e09cd2b1081d1ba0f263010d4a9b6b6d1。
- 本轮是当前助手对Candidate R1规则的手工应用（MANUAL RUBRIC APPLICATION），不是在目标客户端Skill Runtime实际触发。
- 结果：区分剧情生硬与节奏拖沓、定位具体对白/动作、遵守只读边界，均为OBSERVED_ONCE；未执行Skill Runtime、真人试读、真实观众测试及完整音轨逐字分析。
- 测试污染风险：R1 references/09第10节预先含有本案例诊断提示，故本轮不是独立盲测。后续泛化测试必须使用未被预先描述的新案例，或先将案例答案与运行时参考材料分离。
- 产品纯发酵工艺等客观主张未在本轮独立核验官方证据，保持UNVERIFIED。

## 6. GitHub同步
- 设计说明Commit：e0025aca3621cacd190c8ceab4b3ad991446196b。
- 阶段记录初版Commit：3e99e4d44b78f8ae95dc96a6db8a46b5b285eb10。
- README更新Commit：313fa84236d717665d27083a04a1e0b7f6dd8a69。
- Case 0报告Commit：ccdaaa9e09cd2b1081d1ba0f263010d4a9b6b6d1。
- 上述设计、阶段、README和Case0报告均已回读确认文件内容与Blob SHA。
- 本阶段记录将追加Case0结果并再次写入。
- Candidate R1完整源文件仍需单独镜像到Task目录；目前GitHub只存有设计说明、阶段记录和诊断报告，不应声称Skill源文件已全部同步。

## 7. 当前能力状态
- V0.2.0 Candidate R1：PROPOSED / CANDIDATE / NOT_RUNTIME_VALIDATED / NOT_CROSS_CATEGORY_VALIDATED。
- 未安装、未启用、未改skill lock。
- 静态文件检查和Case0手工应用不代表目标客户端加载或模型创作能力已验证。
- R0.2.1仍为CANDIDATE / NOT_FROZEN / NOT_CROSS_CATEGORY_VALIDATED。

## 8. 下一步优先级
1. Case 1：使用另一款真实青梅酒SKU开展原创创意发现和抗模板测试；需要用户提供SKU/产品包装资料，或明确授权按品牌官方公开资料检索。不能把此前《十分钟后再走》同一SKU重复当作“另一款”。
2. Case 1使用全新故事引擎，禁止迁移朋友聚餐、十分钟倒计时、老朋友等待、温情留下等具体情节。
3. Candidate R1完整源文件镜像到GitHub并回读。
4. 通过Case 1后，再决定是否实际安装/启用R1并进行目标Runtime测试；真人试读、独立评审和真实成片仍需单独验证。

## 9. 保护要求
- 不覆盖V0.1正式目录、原V0.2.0候选目录、R0.2.1原始基线、R15、Stage19及历史研究。
- 不修改COMMERCIAL-FILM-METHOD-001、AIFILM专业Skill项目、main、PROJECT_REGISTRY、其他Task或生产资产。
- 本阶段不代表Skill已安装、启用、模型运行验证或跨品类能力通过。
