# 活跃项目聊天逐回合归档执行纠正｜2026-12-03

- Task ID：IP-CONTENT-SYSTEM-001
- ChatGPT Project：个人IP与企业IP短视频内容中枢
- 记录性质：用户执行要求与本轮纠正；非敏感治理摘要。
- 状态：USER_CONFIRMED / ACTIVE-CHAT EXECUTION REQUIRED

## 用户明确要求

用户指出项目聊天内容未能持续同步到GitHub，要求助手主动同步，不应反复由用户提醒。

## 规则核对结果

本轮已实际读取Task Hub main中的：
- `AGENTS.md`
- `CHATGPT_HANDOFF_POLICY.md`
- `PROJECTS.md`
- `registry.json`
- `PROJECT_REGISTRY.md`
- 本Task README与最新交接R27

现行治理文件已经要求：
- 每个新长期Project聊天主动读取GitHub治理文件和Task最新交接；
- 每个实质性用户回合，在助手最终回复前建立对应Task的增量记录；
- 不等待里程碑或用户手动同步口令；
- 每次写入后回读核验内容、Task ID、Commit SHA和Blob SHA；
- 普通问候、无实质内容的确认不必归档；
- PUBLIC Task Hub只存非敏感状态与摘要，详细IP资料放PRIVATE专属仓库；
- GitHub归档与Mac AUTO-MIRROR分别报告。

## 本轮问题判断

规则已经存在；此前未能及时归档内容战略与栏目架构成果，是执行遗漏，不是缺少治理文件或需要用户重新配置。

## 立即纠正动作

- 将未归档的首个真实IP内容支柱与栏目架构阶段成果补入PRIVATE实战分支。
- 在本Task notes中补充非敏感摘要。
- 更新Task README、权威PROJECT_REGISTRY导航与新交接快照。
- 后续在本Task活跃聊天中，对每个实质性回合主动归档；不再要求用户发出“同步”指令。

## 能力边界

该规则是助手在活跃聊天中主动执行的归档流程，不等于后台监听所有原生ChatGPT聊天，也不等于跨聊天、跨Project自动采集。后台事件监听或Mac镜像需要独立服务部署并验证。
- GitHub写入成功不代表Mac镜像已完成。
- GitHub更新不代表Project Sources自动更新；Project Sources仍需单独部署和回读。
- 不能将计划中的归档表述为已同步；未完成回读时必须报告NOT SYNCED/BLOCKED。
