# GLOBAL-HANDOFF-OPS-001｜新聊天完整接管包 R27

## 最新归档指针
- Stage28：STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-23_28_HISTORICAL_ARCHIVE_RECOVERY_AND_RUNTIME_GATE.md，Blob 494ef3a6def2fb4411c456ee9daf926e04ddb2c7。
- PROJECT_REGISTRY：R27 / Stage28。

## 任务身份
- Task ID：GLOBAL-HANDOFF-OPS-001
- Project：全领域专家
- 名称：全局交接中枢运行能力审计与闭环完善
- 原对话：GPT在Github备份
- 权威仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（main）
- 最新快照：R27
- 最新阶段：Stage28

## 目标与架构
建立安全、可审计、Task隔离的跨聊天交接中枢。当前可用MVP是ChatGPT显式GitHub归档 + Mac Remote本地镜像 + 回读和Blob SHA验证。不是后台监听全部聊天。
- GitHub main为权威版本库。
- Mac HQ为本地镜像。
- Codex承担工程实施；MCP读写尚未完全验收。
- n8n暂停作为上线依赖，原有资产保留。

## 已完成并验证
1. Stage27/R26及相关入口已完成GitHub与Mac双端归档，9份镜像Blob SHA一致。
2. Stage28恢复此前Mac Task目录缺失的九份历史文件：R10、R11、Stage09、Stage10、R14、Stage13、R18、Stage17、Stage06 fresh-chat acceptance；9/9与GitHub main Blob SHA一致。
3. Stage19/20本地原件保留不覆盖；分别新增GitHub main canonical副本，83行/49行，Blob SHA与GitHub完全一致。
4. Codex CLI现场：0.167.0；github MCP配置enabled，streamable_http，URL api.githubcopilot.com/mcp；LaunchAgent变量GITHUB_PAT_TOKEN存在，Remote Shell环境无此变量；未读取或输出凭据值。
5. Codex CLI只读请求在Remote Shell运行中停留在stdin等待，没有返回实际MCP工具调用结果；另一调用被客户端安全检查阻止。
6. 既有Codex会话写入报错：MCP tool call requires approval, but approval policy is never。未改全局策略、未危险绕过审批、未成功完成Codex写入。
7. ChatGPT GitHub连接器写入和Mac Remote镜像路径仍可作为已验证MVP使用。

## 尚未完成
- Codex MCP写入：BLOCKED/UNVERIFIED。
- Project Sources实际部署：UNVERIFIED。
- 真正隔离新聊天接管：需用户在Project开启新聊天完成。
- README/CHANGELOG/运行说明的历史重复和过期描述需一次性审计，不得破坏历史记录。

## 保护规则
保留所有R01—R27、Stage01—Stage28、原测试分支、Stage19/20 Mac原件、canonical副本、其他Task和n8n资产。不删除、不覆盖、不合并；不执行git clean/reset/force push；不输出任何凭据；不修改GLOBAL_STANDARDS冻结文件和Codex全局安全策略。

## 下一阶段执行
连续推进，不要把普通读取、比对、归档、回读拆成多轮确认：
1. Codex Desktop UI确认MCP可见性和审批来源；只有正常授权，不危险绕过。
2. 一次性处理README/CHANGELOG/运行说明的权威索引与历史歧义。
3. 检查Project Sources部署。
4. 最终验收GitHub、Mac、回读、索引与新聊天接管路径。
5. 仅在必须用户本人操作的Project UI步骤或权限变更时暂停。

