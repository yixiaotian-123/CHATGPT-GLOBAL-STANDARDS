# GLOBAL_HANDOFF_COMMERCIAL-FILM-METHOD-001 — R01

- Task ID: COMMERCIAL-FILM-METHOD-001
- Current ChatGPT Project: 全领域专家（当前可确认）
- Target Project: 商业短片创作方法研究与实战（用户已提出，尚未创建/验收）
- Task name: 商业短片参考视频逆向拆解、跨品类方法提炼与导演制作实战验证
- Original conversation title: NOT PROVIDED；不臆造
- Date: 2026-11-25 Asia/Singapore
- Archive repo: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Branch: feat/commercial-film-method-handoff-2026-11-25（未合并main）
- AIFILM workspace: /Users/jitaji/Documents/ChatGPT/AI影视专业 Skill 体系建设
- AIFILM branch/HEAD at last read: main / d839335eea1934dad21803d92a7f96b85ef880dd

## 1. Goal
深度逆向分析用户提供的商业短片，覆盖内容框架、文案、剧情、人物关系、场景道具、产品状态、表情情绪、身体动作、摄影构图、灯光光影、声音和剪辑。提炼可迁移机制，避免将护肤品剧情换名照搬到茶、酒、瓷器、家电等其他品类。最终必须用真实生成/拍摄结果证明质量，不能以理论或Prompt宣称达标。

## 2. Scope split
本Task负责参考片逆向、导演制作、Skill协同、真实生成与质量验收。
关联独立Task COMMERCIAL-FILM-CONTENT-001负责商业目标、受众、内容框架、故事、旁白对白和产品叙事。两者共享项目Sources但独立维护状态与交接。
AIFILM专业Skill体系继续独立，不合并。

## 3. Completed / evidence
- 项目迁移ZIP生成于 /mnt/data/商业短片创作方法研究与实战_项目迁移包_R0.1.zip。
- ZIP含17个文件，unzip -t无错误；SHA-256: d08c7cc94dfff6f5382dbe719ef0120d88f7d611657d683d2b1e5a825c8cf399。
- 包含原始参考视频stodownload.mp4、V1.0工作簿、36镜头联系表、原始V1.1内容策略RTF，以及项目指令、Sources基线、交接和新聊天启动指令。
- V1.1原始RTF已从Library检索并全文读取；旧聊天“商业短片文案框架”等的完整原文未找到。
- AIFILM基准目录已现场检查，存在S00、S08、S09和Source Brief；没有S04整合合同、Continuity合同、Prompt包或验证报告。
- 2026-11-25重跑AIFILM真实validator：S08 SkillResult=True，S09 SkillResult=True，handoff target均为S04。
- AIFILM Git状态只读检查：branch main，HEAD d839335eea1934dad21803d92a7f96b85ef880dd；工作区存在大量modified/untracked文件，未在本次保存中改动。

## 4. Current actual status
- ChatGPT目标Project未创建。
- Project Instructions未部署。
- Project Sources未上传/回读。
- 当前对话尚未移动。
- 内容策划新聊天尚未创建。
- S04未完成。
- 未执行新的外部图像/视频生成，生成质量UNVERIFIED。

## 5. Source and evidence boundaries
- 原视频stodownload.mp4已包含于迁移包；既往ffprobe数据为720x1280、24fps、104.416667秒、2506帧。
- V1.0工作簿和36镜头联系表包含于迁移包；本次未逐表重新审计。
- 当前附件中未找到V1.2-R1原始更新工作簿；SOURCE_BRIEF_V1.2-R1.md是AI整理材料，不可冒充原始工作簿。
- S25已有拆解说明为“指尖已有膏体、打开管口同框”，没有完整挤膏过程；不应擅自新增过程事实。
- 字幕未等同于已核验音轨逐字稿；说话人和台词仍需音频复核。
- 产品品牌、功效、成分、规格、授权范围尚未核验。
- 焦距、光圈、灯具型号、功率、色温、现场灯位等不能仅凭成片确认为原拍摄事实。

## 6. Paths and protection
AIFILM:
`/Users/jitaji/Documents/ChatGPT/AI影视专业 Skill 体系建设`
Benchmark:
`artifacts/bench_reference_ad_001_skill_runtime_2026-11-24/`
存在S00_ROUTING_RESULT、S08_LIGHTING_PLAN、S08_SKILL_RESULT、S09_PERFORMANCE_PLAN、S09_SKILL_RESULT、SOURCE_BRIEF和CODEX_RUNTIME_REQUEST。
保护AIFILM所有已有/未提交成果；不得clean/reset/commit或覆盖。原视频、V1.0工作簿和关键帧必须保留。此治理分支未合并main。

## 7. Next priorities
1. 用户创建目标Project、部署Project Instructions和Sources。
2. 移动当前对话并验证原视频附件仍可用。
3. 新建COMMERCIAL-FILM-CONTENT-001聊天并发送专属启动指令。
4. 核对AIFILM当前现场后完成S04。
5. 真实生成代表镜头并验收。
6. 通过非护肤品实战检验跨品类迁移能力。

## 8. Takeover instruction
读取本快照、Task README和阶段记录。先确认目标Project和Sources是否已实际部署，再检查AIFILM工作区现场。不要重复S08/S09；S04未完成，不能声称合同/Prompt已通过。内容策划Task和AIFILM专业项目保持独立。
