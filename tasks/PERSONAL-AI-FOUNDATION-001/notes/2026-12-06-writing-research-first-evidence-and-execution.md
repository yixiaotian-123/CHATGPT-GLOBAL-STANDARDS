# 写作能力研发｜首批研究证据与执行入口
Task ID: PERSONAL-AI-FOUNDATION-001
2026-12-06；继承同目录 writing-capability-goal-and-acceptance-anchor.md 与 writing-capability-full-scope-baseline.md（两份原件本轮实际回读）。八能力、十二学科、四通用能力、八专项覆盖及知识支撑完整保留；实现数量不冻结。
## 本轮首批外部研究（SOURCE_REPORTED，尚未复现）
- DOC: https://storyrl.github.io/ — 长叙事分层提纲和生成控制；候选结构方法。
- StoryWriter: https://arxiv.org/abs/2506.16445 — 事件提纲、规划、写作多Agent；长篇叙事候选，非通用写作系统。
- LitBench: https://aclanthology.org/2026.eacl-long.362/ — 人类偏好对照，论文报告最佳受测通用评审模型与人类偏好一致率73%；不可将AI自评当验收。
- WritingPreferenceBench: https://writingpreferencebench.github.io/ — 1800人工标注偏好对，其中600中文，覆盖8类；来源报告零样本LLM评审均值53.9%；候选中文审美评估资源，需核验许可及适用性。
- Help Me Write a Story: https://aclanthology.org/2025.acl-long.1254/ — 写作反馈评价与局限；候选审稿方法研究。
- https://arxiv.org/abs/2601.18353 — 专家盲评下优质书籍微调的研究，预印本；值得比较但不据此立即训练，版权、资源及跨场景泛化待核验。
## 执行入口（PROPOSED，未派发）
Antigravity独立并行研究：A 全球先进实现和公开代码/许可证/真实结果；B 十二学科与大师创作方法、案例拆解，覆盖八能力；C 审美、独立反馈、重写及中英文评估；D 现有成熟专业Skill与强模型实测对照。每个候选提交原始来源、方法、适用范围、限制、真实可复现证据和能力映射，避免汇总型长报告。GPT负责交叉审查与选型；Codex负责现有系统只读核查、隔离测试运行器、经批准的最小集成；不恢复旧暂停路线。
首批正式测试建议直接采用复杂中文文化纪录片、人物多层叙事剧本、高端商业广告创作、文学与观点写作、失败作品诊断重构，使用完整真实任务资料及保留题，禁止把简单测试计为专业能力验证。固定可比输入与预算，保留原始输出及独立匿名评审、人类意见；通过后才接入。具体题目及阈值待确定并在比较前锁定。
本轮未启动Antigravity/Codex、未跑模型对照、未部署Skill。GitHub仅追加非敏感研究记录，不改源码、既有文件、main及其他任务。后续需核验平台接入权限和实际加载约束。
