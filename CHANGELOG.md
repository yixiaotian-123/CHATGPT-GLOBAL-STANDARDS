## 1.0.3 — 2026-11-11

### Added
- 新增独立任务 `GLOBAL-HANDOFF-OPS-001`，所属ChatGPT Project为“全领域专家”，用于全局交接中枢运行能力审计与闭环完善。
- 新增 `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-11.md`，记录本Task的目标、边界、核验结果、阻塞与接管指令。
- `PROJECT_REGISTRY.md` 更新至1.0.2，登记新Task并保留原 `CHATGPT-GLOBAL-001` 的所属Project和任务身份。

### Verification
- 新Task快照已通过GitHub新增文件操作创建，并已回读确认Task ID及接管指令。
- 当前GitHub连接的Push权限已由仓库元数据确认；本轮快照创建成功。
- Mac Remote设备 `MacBook-Pro.local` 当前离线；本地目录和Git工作区核验仍为BLOCKED / UNVERIFIED。
- 跨新聊天接管测试尚未执行。

# 变更记录

## 1.0.2 — 2026-11-07

### Updated
- `README.md`：明确GitHub连接器按需读取，不同步到Project Sources。
- `CHATGPT_GITHUB_CONNECTION_AND_ACCEPTANCE.md`：根据OpenAI帮助中心更新连接器只读能力、Project Sources支持类型及验收步骤。
- `PROJECT_INSTRUCTIONS_ADDENDUM.md`：新增可复用项目指令补充模板。

## 1.0.1 — 2026-11-07

### Updated
- `README.md`：增加连接验收、项目模板、知识更新模板及当前项目仓库状态说明。
- `PROJECT_REGISTRY.md`：登记当前总控任务 CHATGPT-GLOBAL-001，并明确当前项目专属仓库尚未确认。

## 1.0.0 — 2026-11-07

### Added
- `README.md`：全局治理仓库入口。
- `GLOBAL_STANDARDS.md`：账号级项目治理、来源管理、证据规范、跨对话交接、文件保护和持续学习标准。
- `PROJECT_REGISTRY.md`：登记已确认的独立项目和仓库。
- `HANDOFF_TEMPLATE.md`：统一任务交接模板。

### Scope
- 新建私有仓库 CHATGPT-GLOBAL-STANDARDS。
- 未修改其他项目仓库。
- 尚未把本仓库自动部署到所有 ChatGPT 自定义 GPT 或 Project Sources；需要分别配置并验证。
- 本仓库提供可追溯知识管理规范，不训练模型权重，也不自动运行后台任务。
