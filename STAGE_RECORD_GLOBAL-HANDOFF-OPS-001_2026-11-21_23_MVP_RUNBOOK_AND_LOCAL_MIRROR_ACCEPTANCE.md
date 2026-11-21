# GLOBAL-HANDOFF-OPS-001｜阶段记录23：MVP操作卡与本地镜像验收

- 日期：2026-11-21
- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属Project：全领域专家
- 原对话标题：GPT在Github备份

## 1. 本阶段交付
新增并回读验证两份操作文件：
- `GLOBAL-HANDOFF-OPS-001_RUNBOOK_EXPLICIT_ARCHIVE.md` — 显式阶段归档操作卡；GitHub Blob SHA：1d4eb8bc3dd1b13b36d517752397f0a21831543c；Commit：5b6a7a31423ff5fda47352cc72e67d731c6c3802。
- `GLOBAL-HANDOFF-OPS-001_NEW_CHAT_QUICKSTART.md` — 新聊天接管快速操作卡；GitHub Blob SHA：e563e03c43faa286d114c38dd76dcbd90d4599f1；Commit：d42193ade2ac6ecd038aae2baafa339b0987d513。
- 两文件写入后重新读取，正文与写入内容完全一致（VERIFIED）。

## 2. 直连架构
ChatGPT GitHub工具 + Mac Remote构成当前MVP显式归档路径；Codex负责工程实现，GitHub MCP为可选增强通道；n8n暂停作为上线依赖。个人n8n和历史资产全部保留，不改动。

## 3. 本地环境
- Mac全局交接运行说明已现场读取。
- 根索引及Task本地索引已现场读取。
- Codex CLI 0.167.0，GitHub MCP配置存在；Codex Desktop用户回报的只读通过属于SOURCE_REPORTED，本聊天复验未完成，写入仍UNVERIFIED。
- 本地Codex项目目录 `/Users/jitaji/Documents/ChatGPT/GPT在github备份测试` 目前仅有Git初始化结构，master无提交；没有项目文件或远程。未修改目录、未添加remote、未创建提交。

## 4. MVP使用状态
- 可使用：在当前支持GitHub工具和Mac Remote的聊天中，由用户显式要求归档后，按照操作卡执行GitHub写入回读，再执行Mac镜像写入回读和索引更新。
- 不可声称：后台监听所有ChatGPT聊天、自动捕获消息、自动同步Project Sources。
- Codex MCP独立写入和全新聊天动态接管尚未通过独立验收。

## 5. 保护
- 不覆盖R01—R21及阶段记录01—22。
- 不删除或合并既有GitHub测试分支。
- 不修改个人n8n、其他Task或生产工作流。
- 不读取、输出或保存任何Token秘密值。
- 不执行git clean/reset/force push。

## 6. 后续验收
1. 将两份操作卡同步至Mac Task目录并回读。
2. 更新GitHub PROJECT_REGISTRY、README、CHANGELOG和本地索引，全部回读。
3. 新聊天动态接管验收仍需在真实新聊天执行；本轮未冒充已通过。
4. Codex MCP读取/写入可独立继续验证，但不阻塞当前显式归档MVP使用。
