# GLOBAL_HANDOFF — COMMERCIAL-FILM-CONTENT-001 — R18

- 日期：2026-11-27（Asia/Singapore）
- Task ID：COMMERCIAL-FILM-CONTENT-001（PROPOSED；未修改权威注册表）
- Project：商业短片创作方法研究与实战
- 任务名称：商业短片内容框架、商业目标、故事策划与文案创作
- 原始旧聊天标题：商业短片内容框架、故事策划与文案创作
- 仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- 建设分支：feat/commercial-film-method-handoff-2026-11-25（未合并main）
- 继承快照：R17（Blob f3f01b685afea3c5be4d0c9f999249434b44bf2c；Commit 7d09aedb93e849d519d7c4eaeeba50a473193d6b）
- 最新阶段：snapshots/STAGE_RECORD_COMMERCIAL-FILM-CONTENT-001_2026-11-27_23_SKILL_V0.2.0_CANDIDATE_R2_METADATA_CONFORMANCE.md（Blob 5d70d904da7db23e02ce1d293c792c151279fa9f；Commit 5b846fbb7592c7cf387d731d88180616a4d5ed2d）
- 当前R2源文件目录：artifacts/skill-v0.2.0-candidate-r2/
- README写前Blob：bb75343af8a2e92d2d4649c57b344eea62854058（本快照创建后将更新README导航）

## 1. 当前目标与边界

继续COMMERCIAL-FILM-CONTENT-001既有主线：把R1候选升级为R2候选，形成完整参考片拉片、创意发现、故事人物对白、视听叙事、产品商业整合和节奏学习的协同Skill。

本Task不负责新片具体摄影/灯光参数、AI图像/视频Prompt、模型适配、镜面/动作/连续性技术合同和真实成片技术验收；由独立COMMERCIAL-FILM-METHOD-001及AIFILM专业能力接口承接。三项Task/项目保持独立。

## 2. 当前版本状态

- R0.2.1内容方法基线：CANDIDATE / NOT_FROZEN / NOT_CROSS_CATEGORY_VALIDATED。
- 正式Skill V0.1：保留，未修改。
- 原V0.2.0候选：保留，未修改。
- V0.2.0 Candidate R1：保留，未修改。
- V0.2.0 Candidate R2：18文件独立候选；静态检查和官方元数据规范检查通过；未安装、未启用、未Runtime验证、未跨品类验证。
- GitHub源文件镜像：18文件在原Task建设分支；每个文件回读与Mac本地内容匹配。
- 用户已明确暂停新产品实战测试；不选SKU、不启动Case1、不自动恢复紫梅山或其他产品创意。

## 3. 本地资产路径与保护

- 正式Skill V0.1：/Users/jitaji/.agents/skills/commercial-product-story-short-film/
- 原V0.2.0候选：/Users/jitaji/.agents/skill-candidates/commercial-product-story-short-film-v0.2.0-candidate/
- Candidate R1：/Users/jitaji/.agents/skill-candidates/commercial-product-story-short-film-v0.2.0-candidate-r1/
- Candidate R2：/Users/jitaji/.agents/skill-candidates/commercial-product-story-short-film-v0.2.0-candidate-r2/

R2从R1复制到独立目录后修订。V0.1、原V0.2候选、R1和R0.2.1均未修改。

TaskHubMirror本地Git工作区：
/Users/jitaji/Library/Application Support/TaskHubMirror/CHATGPT-GLOBAL-STANDARDS
- 分支：work/reconcile-task-hub-pr1
- HEAD：0f821d7e8436d87af3253959809c456f03c863fd
- tracking：origin/feat/ai-task-hub-bootstrap-2026-11-25
- 工作区存在未跟踪原始媒体：tasks/COMMERCIAL-FILM-CONTENT-001/sources/original_media/stodownload.mp4
本轮未修改、清理、移动或提交该本地工作区及原始媒体。

## 4. R2架构与文件内容

六引擎：
1. Reference Film Pull-Analysis；
2. Creative Discovery；
3. Story, Character & Dialogue；
4. Audiovisual Narrative Design；
5. Product & Commercial Integration；
6. Pacing, Review & Learning Loop。

工作模式MODE A—G；拉片完整性P0—P7；Sequence/Scene/Shot三级结构；OBSERVED_FACT、SOURCE_REPORTED、INFERRED、RECONSTRUCTION_PROPOSAL和UNKNOWN/UNVERIFIED证据分层；用户Layer A快速投喂与GPT Layer B专业拉片底稿；内容Skill与导演制作技术执行边界；测试输入/运行时参考/评审答案隔离。

R2文件共18份：SKILL.md 1、agents/openai.yaml 1、references 01—16共16。

## 5. 官方Skill格式核验与最近修正

本轮对照OpenAI公开Build skills文档及openai/skills仓库的openai_yaml.md，修正了agents/openai.yaml：
- short_description现为27字符，符合25—64字符要求；
- default_prompt显式包含$commercial-product-story-short-film；
- default_prompt为一句话；
- YAML解析和语义检查通过。

Stage23记录本次修正。Stage22中agents/openai.yaml与references/07的Blob为历史版本，不再作为这两个文件的当前Blob；以本快照及最新GitHub读取结果为准。

当前文件SHA：
- agents/openai.yaml：本地SHA-256 1f1c9301834dff9c6f4036052058aaf4667f43ed0aa7e547f8e8428fa612bbd0；GitHub Blob 2f8a0094e04a57dacdbeb2111c0249eb8db862a9；Commit 6b08be7d31d582f82c3699ac3f576f56adf3f072。
- references/07_source-provenance.md：本地SHA-256 1a9547fa22464570f83ca57fbac24d656c301f48b72ff73733953100ebc2b8f2；GitHub Blob 1b5d9782edd584889b2feb79327265a05cc8ff96；Commit 3e060621feb1e2037a4ec10e658e7520a2ed439f。

R2源文件最后一次更新Commit：3e060621feb1e2037a4ec10e658e7520a2ed439f。
全部18文件均已回读验证；本次两个更新文件也与本地逐字匹配。

## 6. 静态检查与能力边界

VERIFIED：
- 18个文件存在且非空；
- 主Skill引用的16个reference全部存在；
- SKILL.md frontmatter YAML通过；
- agents/openai.yaml YAML与语义检查通过；
- short_description长度27，default_prompt含$skill-name；
- SKILL.md 205行；
- R2 references/08和09不含Case0具体诊断答案；
- R2源文件与GitHub分支回读匹配。

NOT_VERIFIED：
- 目标Skill Runtime实际加载/触发；
- 未污染Runtime测试；
- 真人试读；
- 导演反向理解确认；
- 实际拍摄/AI生成；
- 独立成片评审；
- 真实传播和商业结果。

静态检查通过不能替代实际能力验收。

## 7. 参考片研究仍未完成

“烧烤店与金色软管产品短片”当前状态仍为：
VISUAL_REVIEW_OBSERVED_ONCE / SUBTITLE_REVIEW_OBSERVED_ONCE / AUDIO_REVIEW_NOT_COMPLETED / NOT_FULL_PULL_VERIFIED。

P1完整观看状态尚未独立证明；P3精确切点未核；P5原声逐字听审、说话人/语气/停顿/重叠、音乐/环境声/拟音/音效/混音未完成；P6机制综合需结合声音/切点复核。

COMMERCIAL-FILM-METHOD-001本地Stage09-2A ASR初核为ASR_EXECUTED / HUMAN_LISTENING_NOT_DONE；本Task只读引用，不修改该Task。

## 8. GitHub与项目部署状态

- 仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS。
- 分支：feat/commercial-film-method-handoff-2026-11-25。
- R2源文件路径：tasks/COMMERCIAL-FILM-CONTENT-001/artifacts/skill-v0.2.0-candidate-r2/。
- Stage22与Stage23、R17与R18均位于snapshots/。
- 未修改main、PROJECT_REGISTRY.md、registry.json或其他Task。
- ChatGPT Project Sources部署/读取：NOT_VERIFIED；GitHub源文件镜像不等于Project Sources部署。

## 9. 下一阶段优先级

1. 继续既有参考片P1/P3/P5研究，核验完整观看、精确切点和原声/完整声音设计。
2. 更新拉片报告并明确P0—P6证据；只有P0—P6完成才可标FULL_PULL_VERIFIED。
3. 准备未污染Runtime验收；不使用已进入上下文的Case0作为独立盲测。
4. Runtime、试读、导演交接、拍摄/生成和成片评审分别验收；未经用户授权不安装/启用。
5. 新产品实战继续PAUSED，等待用户明确重新授权。

## 10. 新聊天接管指令

使用Task ID COMMERCIAL-FILM-CONTENT-001或Task README入口即可。先读取README、R18、Stage23、R2候选源文件及既有参考片拉片资料。不要重复R0.2.1、R1、Stage20—22已完成的工作。优先继续参考片完整拉片与R2 Runtime验收准备；不要启动新产品测试。
