# 口播剪辑专业知识库

版本：V0.2.0（Codex自动触发与调色执行规范）
日期：2026-12-08
所属Project：AI自动剪辑项目
Task ID：AI-AUTO-EDIT-V2-001（PROVISIONAL）

## 这不是一份泛化教程
本知识库把用户五条参考样片中的可观察方法，与本机已安装ChatCut专业Skill的实际执行规则结合，形成可被Codex调用的口播剪辑专项能力。

架构：
- 执行入口：.agents/skills/ai-talking-head-editor/SKILL.md
- 专业知识：.agents/skills/ai-talking-head-editor/references/
- 原有主Skill：.agents/skills/ai-video-editor/SKILL.md
- 主Skill四份核心Reference：.agents/skills/ai-video-editor/references/
- 原有主Skill的口播路由已增加到本分支，保持主Skill与口播专项并行。

## 文件导航
| 文件 | 解决的问题 |
|---|---|
| 01_工作流与任务路由 | 任务如何分类、依赖顺序如何安排 |
| 02_语义剪辑与停顿判定 | 什么该删、什么该留、重复拍摄如何选 |
| 03_字幕排版与内容设计 | 字幕层级、版式、强调、位置和工具 |
| 04_动态字幕与Motion-Graphics实现 | 字幕模板与独立MG如何区分和实现 |
| 05_B-roll与画中画 | 何时插入、如何选模式、如何保护画面 |
| 06_口播声音音乐与混音 | 轨道角色、音乐、ducking、SFX和听审 |
| 07_人物画面与电影感边界 | 拍摄语言和后期能力边界 |
| 08_五条样片拉片与方法映射 | 五条样片分别学到什么、怎样复用 |
| 09_内容到视觉的决策矩阵 | 观点、列表、对比、流程和案例该用什么画面 |
| 10_执行配方与验收清单 | 常见任务如何落地、如何判断通过 |
| 11_常见失败与定向修复 | 执行失败如何定位并修复 |
| SOURCE_INDEX.md | 来源、版本、哈希与证据等级 |

## 执行原则
1. 先确定语音内容，再确定字幕和视觉层。
2. A-roll最终时间线是所有下游层的时间基准。
3. 常规内容保持稳定；只有需要强调或解释时才用动态视觉。
4. 每个MG必须有明确的观众任务，不允许为“丰富”而随机加特效。
5. 字幕必须绑定真实语音和Card，不用写死台词的独立视频冒充字幕。
6. 区分知识规则、工具接口存在、本机实际运行和真实成片通过。
7. 先完成一个代表性视觉组件并在真实镜头中验证，再扩展相同类型。
8. 真实工程必须可保存、可重开、可回读；母版必须实际播放和听审。

V0.1.0代表知识结构和执行规则首轮建立，不代表真实项目Runtime验收。后续更新必须记录来源、版本、适用范围和验证状态。


## Codex自动发现与调用
- 主Skill：.agents/skills/ai-video-editor
- 口播专项：.agents/skills/ai-talking-head-editor
- 两个Skill均配置allow_implicit_invocation=true。用户只需自然描述剪辑任务；Codex根据Skill描述自动选择和加载，不要求输入Skill名称。
- ChatCut执行接口：Codex配置中的chatcut_desktop MCP为enabled；实际任务执行仍须回读工程和画面证据。
- GPT负责导演方案，Codex负责把方案落实到ChatCut真实工程。

## 新增调色模块 V0.2.0
- references/12_口播调色与镜头匹配.md：色彩管理、曝光、白平衡、肤色、镜头匹配、创意Look与调色验收。
- V0.2.0代表Skill入口和调色规范已落盘，不代表Codex完整剪辑Runtime验收。
