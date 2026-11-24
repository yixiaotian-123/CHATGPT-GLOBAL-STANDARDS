# GLOBAL-HANDOFF-OPS-001｜新聊天完整接管包 R30

## 1. 身份与权威入口
- Task ID：GLOBAL-HANDOFF-OPS-001
- 当前 ChatGPT Project：全局任务交接中枢｜GLOBAL-HANDOFF-OPS
- 历史 Project：全领域专家（R28 / Stage29 原始归属保留）
- 任务名称：全局任务交接中枢运行能力审计与闭环完善
- 原对话标题：GPT在Github备份
- 权威仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- 权威分支：main
- 当前快照：GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-24_R30.md
- 当前阶段：STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-24_31_FINAL_NEW_PROJECT_HANDOFF_ACCEPTANCE.md
- 当前新聊天包：GLOBAL-HANDOFF-OPS-001_NEW_CHAT_PACKAGE_2026-11-24_R30.md

## 2. 接管第一步：动态读取
必须先读取 GitHub main：
1. GLOBAL_STANDARDS.md
2. PROJECT_REGISTRY.md
3. README.md
4. CHANGELOG.md

然后从当前 PROJECT_REGISTRY.md 中 GLOBAL-HANDOFF-OPS-001 对应记录动态提取：
- 最新交接快照路径
- 最新阶段记录路径
- 最新新聊天包路径

按注册表路径读取完整正文。不得硬编码旧版本，也不得只依赖本包内容或历史聊天摘要。

## 3. 当前任务状态
- R29 / Stage30 / R29 新聊天包是本阶段之前的最新交接资料。
- 用户回传的独立新聊天验收报告判定：新 Project 独立聊天动态接管核心链路 PASS。该证据在本包中标记 SOURCE_REPORTED；如需重新验收，必须另行真实执行，不能把报告文字当作当前聊天的直接工具证据。
- 用户回传报告称 Project Sources 共15份，14/15 SHA匹配，唯一不匹配是 PROJECT_REGISTRY 1.2.8。
- 本包创建前重新读取 GitHub main：Registry 已为1.3.0，Blob SHA a5053454231112cd8f5211ed0772e514b0c2dd76；当前 main HEAD 为820b1f931784110e8591d9b6c882afbd997eb257。该提交仅修改 PROJECT_REGISTRY.md，更新 JT-GUEST-LX-001 第二轮研究进度；不得覆盖或丢失该更新。
- Mac 根目录与 Task 目录 Registry 均为1.2.8，Blob SHA 5681df88ea83d422013deda9370124c8bc03b66f；README 和 CHANGELOG 在本阶段写入前与 GitHub main 对应文件匹配。
- 根目录任务索引与 Task 本地索引仍有 R29/Stage30 旧指针和 Sources 历史审计状态，需要更新。
- Mac Task 目录不是 Git worktree，不得推断或报告本地 Git branch/commit/worktree 状态。

## 4. 证据状态
### 当前聊天直接核验（VERIFIED）
- GitHub main HEAD 820b1f931784110e8591d9b6c882afbd997eb257。
- Registry 1.3.0，Blob SHA a5053454231112cd8f5211ed0772e514b0c2dd76。
- HEAD 最新提交只修改 PROJECT_REGISTRY.md，提交标题为 JT-GUEST-LX-001 第二轮访谈准备更新。
- R29 Blob SHA e1e83e5453f908ca76f11c2b970980636bd97aed。
- Stage30 Blob SHA e5e1590e6d2ae255181c68d5e17daa2eb270eafa。
- R29 新聊天包 Blob SHA 9a7a20332914db3cca499cd10a13928de21d34a0。
- Mac 根目录与 Task 目录 Registry/README/CHANGELOG 的写入前 SHA 已读取；Registry 落后，README/CHANGELOG 与当时 main 匹配。
### 来源报告（SOURCE_REPORTED）
- 新 Project 独立聊天动态接管 PASS。
- Project Sources 15份，14/15 SHA匹配，唯一不匹配 Registry 1.2.8。
- 新聊天已完整读取 R29、Stage30、R29 新聊天包，并完成来源与Mac交叉核验。

## 5. 最终未完成事项
1. 在当前 Project Sources 管理界面替换最新 PROJECT_REGISTRY.md、README.md、CHANGELOG.md。
2. 将 R30 快照、Stage31 阶段记录、R30 新聊天包添加到 Project Sources。
3. 完成 Project Sources 全量回读与 Blob SHA 核验。
4. 完成 Mac 根目录和 Task 目录镜像及两个本地索引同步。
5. 所有端点一致后，形成最终 FULL PASS 验收结论；在此之前保持 CONDITIONAL。

## 6. 保护规则
- 保留所有历史快照、阶段记录、新聊天包和 GitHub 测试分支。
- 不删除、合并或覆盖任何测试分支。
- 不修改 GLOBAL_STANDARDS.md 冻结规范。
- 不修改其他 Task；特别保留 JT-GUEST-LX-001 最新 Registry 进度。
- n8n 暂停作为上线依赖，既有个人资产和工作流保持不变。
- 不操作生产数据，不读取或输出 Token、PAT、Cookie、密码、API Key。
- 不执行 git clean/reset/force push；不修改 Codex 全局审批策略或 sandbox。
- Codex MCP P2/P3 已由 Stage29 历史记录验证，本阶段不重复测试。
- 全账号后台聊天监听和自动保存 NOT IMPLEMENTED；当前流程依赖用户显式触发。

## 7. 接管后执行顺序
先读权威资料和动态索引，再核对 Project Sources 当前版本；保留其他 Task 的最新更新。随后完成 Sources 管理界面刷新和Mac镜像同步，逐项回读。不得把 GitHub Connector 读取等同于 Project Sources 同步，也不得把 ChatGPT GitHub Connector 的成功等同于 Codex MCP 通道成功。
