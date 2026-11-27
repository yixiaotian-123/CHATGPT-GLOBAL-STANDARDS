# 逐轮纪要归档试运行｜第 3 轮

- Task ID: GLOBAL-HANDOFF-OPS-001
- Project: 全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- 日期: 2026-11-27 (Asia/Shanghai)
- 前序: notes/2026-11-27-turn-archive-pilot-02.md（本轮回读 Blob a0e18fa06a5a820b3b0712bce3c821113698e89b）
- 类型: 增量纪要，不新增 R/Stage 或 PR。

## 用户明确要求
逐轮主动归档跑通后，为账号内每个项目、独立任务、对话、个人知识与素材库建立明确分类及编码。让任何获得授权的模型或 Agent 按需定位资料，避免每次加载全库浪费 token。分类实施以试运行通过为前提。

## 本轮实际核对
- GitHub main PROJECT_REGISTRY.md Blob 5f7d83151027b861627904a4cfee4ca749105bf3，registry.json Blob 92dca82738a73dcd400c94a306f01626885838f4，AGENTS.md Blob 57b321d0ca69c749ebd4a5004c7d69f284ace664，CHATGPT_HANDOFF_POLICY.md Blob 096bd3793abfb2867bd60406b5148842668ce45e 均已读取。
- 现有 shadow registry.json 含8条 Task ID，其中2条有 directory 字段，另6条为空；并非完整账号项目清单。正式 PROJECT_REGISTRY 与 shadow registry 需保持权威/辅助关系，不将8条记录误作全部项目。
- 现行规范规定新 Task 资料按 tasks/<TASK-ID>/notes 和 snapshots 分类，历史路径保留。本轮目标文件写前查询 404。

## 分类和节省 token 的实施建议（PROPOSED，试运行通过后部署）
1. 项目编码、Task ID、会话编号三级定位：已有 Task ID 保持不变；项目可包含多个 Task；同一 Task 跨聊天沿用 ID，仅为各会话和增量记录增加独立标识，非每次聊天新建 Task。
2. 共享层：全局治理、经确认的个人工作方式/审美/品味、专业 Skill 和知识索引分别维护；项目专属规则不得混入全局个人偏好。
3. Task 层：沿用 tasks/<TASK-ID>/README.md、notes/、snapshots/，按需增加 sources/、decisions/、deliverables/、assets/ 索引，不迁移旧文件；大型视频、照片和原始素材保存在合适的授权存储，GitHub 保存可追溯路径、标签、版本、用途、权限及必要的小型资料，未经授权不上传原始素材。
4. 精准读取：先读紧凑项目/Task 导航，再读任务当前摘要和必要增量纪要；按关键词、类别、素材编号或路径检索相关原文，避免加载整仓、全历史或无关项目。索引记录主题、范围、版本、证据与权限。必要时读取原始来源，不能用摘要代替重要证据。
5. 先以当前 Task 做逐轮归档与跨聊天按需接管验收；通过后再盘点其他项目，建立映射与轻量索引，分批推广，保持旧 ID、原始资料、历史路径和未提交成果。跨模型读取能力须分别验证。不得承诺确定 token 节省比例，后续以实际读取量和检索准确度验收。

## 当前限制
本轮只记录用户需求和拟实施分类标准，不执行全账号迁移、不修改正式索引、不上传素材、不改变 Mac 或 n8n。上一轮 Mac Remote 离线，本轮未复测。逐轮主动归档仍是活跃会话内尽力执行，不能宣称原生 ChatGPT 全账号事件捕获已实现。第3轮实际写入与回读以工具结果和最终回执为准。
