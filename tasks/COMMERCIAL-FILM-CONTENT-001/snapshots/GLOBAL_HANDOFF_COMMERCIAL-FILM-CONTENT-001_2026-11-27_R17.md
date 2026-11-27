# GLOBAL_HANDOFF — COMMERCIAL-FILM-CONTENT-001 — R17

- 日期：2026-11-27（Asia/Singapore）
- Task ID：COMMERCIAL-FILM-CONTENT-001（PROPOSED；未修改权威注册表）
- Project：商业短片创作方法研究与实战（历史称谓：商业产品短剧创作方法研究与实战）
- 原始旧聊天标题：商业短片内容框架、故事策划与文案创作
- 当前续聊标题：未核验
- 仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- 建设分支：feat/commercial-film-method-handoff-2026-11-25（未合并main）
- 继承：R16（Blob 784b595d159f6348a3010840d1abbdc386fd3f7a；Commit 93a405565fcddfb7f4c6e8676bedc6c2dfe775d0）
- 最新阶段：snapshots/STAGE_RECORD_COMMERCIAL-FILM-CONTENT-001_2026-11-27_22_SKILL_V0.2.0_CANDIDATE_R2_BUILD.md（Blob 89e2c855a54240af920d55d42348a26472af9497；Commit 11b24df613a55548b8dfbae8b6975edbdb3d0ef9）
- R2 Skill源文件目录：artifacts/skill-v0.2.0-candidate-r2/
- README写前Blob：68816f76a052261d12165aa260f9344b4051ba3d（本快照创建后将更新README导航）

## 1. 最终目标与任务边界

建立可研究、可迁移、可执行、可复盘的商业短片内容与故事创作能力：从商业目标、受众情境、产品真实价值和证据出发，研究优秀参考片，提炼可迁移的内容/视听机制，创作原创故事、文案、AV Script和导演交接包。

本Task负责内容策略、创意发现、故事人物对白、产品商业整合、内容层视听叙事意图、节奏诊断和导演交接。具体摄影/灯光参数、AI图像/视频Prompt、模型适配、动作/镜面/连续性合同和成片技术验收由独立COMMERCIAL-FILM-METHOD-001与AIFILM专业能力接口承接；不得合并Task或覆盖其文件。

## 2. 当前状态

<badge>R2 CANDIDATE</badge>
- R0.2.1：CANDIDATE / NOT_FROZEN / NOT_CROSS_CATEGORY_VALIDATED。
- 正式Skill V0.1：保留未修改。
- 原V0.2.0候选：保留未修改。
- V0.2.0 Candidate R1：保留未修改；本轮只读检查。
- V0.2.0 Candidate R2：本地独立目录已建立，18文件，静态检查通过；未安装、未启用、未Runtime验证、未跨品类验证。
- GitHub R2源文件镜像：18文件已同步到Task建设分支，逐文件回读与本地内容匹配，Blob SHA见Stage22。
- 用户已明确暂停所有新产品实战测试；不选择新品、不启动Case1，不自动恢复紫梅山或其他产品创意。

## 3. 已完成事项与证据

### 3.1 接管与来源核验
VERIFIED：
- 读取当前Task README、R16、R1设计、Stage20、R2设计、Stage21、参考片拉片报告、Case0报告、R0.2.1方法基线和内容—导演交接标准。
- 读取main的AGENTS.md、CHATGPT_HANDOFF_POLICY.md、PROJECTS.md、registry.json、GLOBAL_STANDARDS.md、PROJECT_REGISTRY.md。
- 读取Mac本地V0.1、原V0.2候选、R1候选目录，并检查TaskHubMirror Git工作区状态。
- Task ID仍未登记在权威PROJECT_REGISTRY；继续PROPOSED，不修改注册表。

### 3.2 R1本地资产保护
- 正式V0.1目录：/Users/jitaji/.agents/skills/commercial-product-story-short-film/。
- 原V0.2.0候选：/Users/jitaji/.agents/skill-candidates/commercial-product-story-short-film-v0.2.0-candidate/。
- R1候选：/Users/jitaji/.agents/skill-candidates/commercial-product-story-short-film-v0.2.0-candidate-r1/。
- R2候选：/Users/jitaji/.agents/skill-candidates/commercial-product-story-short-film-v0.2.0-candidate-r2/。
- R1有12个文件；R2从R1复制到新目录后独立修订。R1与V0.1、原候选均未被本轮写入。
- TaskHubMirror本地Git工作区：/Users/jitaji/Library/Application Support/TaskHubMirror/CHATGPT-GLOBAL-STANDARDS；分支work/reconcile-task-hub-pr1，HEAD 0f821d7e8436d87af3253959809c456f03c863fd，tracking origin/feat/ai-task-hub-bootstrap-2026-11-25。存在未跟踪原始媒体tasks/COMMERCIAL-FILM-CONTENT-001/sources/original_media/stodownload.mp4。本轮未修改、清理或提交该工作区。

### 3.3 R2建设与静态验证
R2采用六引擎：
1. Reference Film Pull-Analysis；
2. Creative Discovery；
3. Story, Character & Dialogue；
4. Audiovisual Narrative Design；
5. Product & Commercial Integration；
6. Pacing, Review & Learning Loop。

增加MODE A—G动态路由、P0—P7拉片完整性、Sequence/Scene/Shot三级结构、事实/来源报告/推断/重建建议分层、导演职责边界、Layer A用户快速投喂与Layer B专业拉片底稿、案例答案隔离和新品测试暂停规则。

本地R2文件：
- SKILL.md 1份；
- agents/openai.yaml 1份；
- references 01—16共16份；
- 总计18个文件。

静态验证：
- 18文件存在且非空；
- 16个引用路径全部存在；
- SKILL frontmatter YAML与agents/openai.yaml解析通过；
- SKILL.md 205行；
- references/08与09不含Case0具体诊断答案；
- R1→R2变更范围与Stage22记录一致。

静态验证不代表Runtime加载或实际能力通过。

### 3.4 GitHub源文件镜像
- 目标目录：tasks/COMMERCIAL-FILM-CONTENT-001/artifacts/skill-v0.2.0-candidate-r2/
- 目标分支：feat/commercial-film-method-handoff-2026-11-25。
- 18个文件已创建并回读；回读内容与Mac本地R2文件逐字匹配。
- 完整R2源文件树最后一个文件写入Commit：f03ba8c1a8fe09791d23a4951af5ae5b23997928。
- 每个文件Blob SHA和本地SHA-256见Stage22。
- 首批7个文件的逐文件Commit SHA未在本轮工具输出摘要中保留；其内容和Blob SHA已回读核验。不得编造逐文件Commit SHA。
- main、PROJECT_REGISTRY.md、registry.json和其他Task均未修改。

## 4. 参考片研究状态：仍未完整拉片

当前“烧烤店与金色软管产品短片”报告状态：
VISUAL_REVIEW_OBSERVED_ONCE / SUBTITLE_REVIEW_OBSERVED_ONCE / AUDIO_REVIEW_NOT_COMPLETED / NOT_FULL_PULL_VERIFIED。

已存在逐秒画面抽样、36个主要镜头段、7个叙事段落、15张用户表截图和字幕复核。完整观看P1尚未独立证明；P3精确切点未核；P5原声、说话人、语气、停顿、重叠、音乐、环境声、拟音、音效和混音未完成；P6机制综合仍需声音/切点复核。

独立Task COMMERCIAL-FILM-METHOD-001的本地Stage09-2A ASR初核显示ASR_EXECUTED / HUMAN_LISTENING_NOT_DONE。本Task只读引用，不修改该Task。字幕、ASR或画面抽样不得替代完整原声听审。

## 5. 关键约束与保护要求

- 暂停新产品/新SKU实战测试；未经用户重新明确要求，不执行Case1或跨品类产品创意测试。
- 《十分钟后再走》仅为历史只读诊断样本；R1 Case0为MANUAL RUBRIC APPLICATION / OBSERVED_ONCE，不是Skill Runtime验证，且有测试污染风险。
- 不安装、不启用、不替换V0.1；不改Skill lock。
- 不覆盖R1、原V0.2候选、R0.2.1、R15/R16、原始视频、工作簿、关键帧和历史研究。
- 不修改COMMERCIAL-FILM-METHOD-001、AIFILM-SKILL-001、其他Task、main或全局注册表。
- 不清理/提交TaskHubMirror本地工作区；保护未跟踪的stodownload.mp4。
- ChatGPT Project Sources部署状态未核验；GitHub源文件镜像不等于Project Sources部署。

## 6. 下一阶段优先级

1. 继续既有参考片P1/P3/P5研究：核验完整观看、逐镜头切点和原声/完整声音设计；保持与COMMERCIAL-FILM-METHOD-001的Task边界。
2. 完成后更新拉片报告，明确P0—P6各级证据和未完成项；只有P0—P6逐项完成才可标FULL_PULL_VERIFIED。
3. 为R2准备未污染Runtime验收：测试输入与评审答案隔离；不使用已在运行时资料中出现的Case0作为盲测。
4. 真实Runtime测试、真人试读、导演交接、真实拍摄/生成和成片验收分别记录；未经用户授权不安装/启用。
5. 新产品实战仍PAUSED，等待用户明确重新授权。

## 7. 新聊天接管指令

在同一ChatGPT Project继续本Task时，使用Task ID COMMERCIAL-FILM-CONTENT-001或本Task README入口即可。动态读取本README、最新R17/R16快照、Stage22、R2候选源文件及未完成研究。不要要求用户重新提供已存在资料；如原片/附件无法实际读取，再明确指出缺失来源。不要重复R0.2.1、R1或Stage20/21已完成的工作。先继续参考片完整拉片和R2能力验收准备，不启动新产品测试。
