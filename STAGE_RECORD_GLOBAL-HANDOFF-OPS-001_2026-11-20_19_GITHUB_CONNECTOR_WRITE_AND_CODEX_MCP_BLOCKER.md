# GLOBAL-HANDOFF-OPS-001｜阶段记录19：GitHub连接器写入验收与Codex MCP阻塞

- 日期：2026-11-20
- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属ChatGPT Project：全领域专家
- 原对话标题：GPT在Github备份
- 阶段性质：GitHub连接器独立分支写入/回读验证；Mac Codex MCP配置现场检查；不将不同连接通道的证据混同。

## 1. GitHub权威仓库现场

- 仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- 默认分支：main
- 可见性：Private
- 当前GitHub连接器读取到仓库权限：push=true（仅代表本聊天GitHub连接器身份）
- 当前PROJECT_REGISTRY版本：1.2.1，Blob SHA：10373a4ef8a6dd60341ef88f0aeafcb7ce10a560
- 当前R19快照Blob SHA：5f71056d538478b80325be2748fb4330245df45a
- 当前阶段记录18 Blob SHA：41279a029affb8df00efd15294af7c4a5c273d62

## 2. ChatGPT GitHub连接器写入验收

状态：VERIFIED。

- 创建独立分支：test/global-handoff-ops-001-github-connector-write-acceptance-2026-11-20
- 分支基于main创建；main未被本测试写入。
- 新建文件：tests/GLOBAL-HANDOFF-OPS-001_GITHUB_CONNECTOR_WRITE_ACCEPTANCE_2026-11-20.md
- 创建Commit：ee65cd85a9580198e593ecd188a56d0505fd4b96
- 回读Blob SHA：28477c36db8ab15e81fb5a693d868eff5e823ca6
- 回读正文与写入正文逐字一致：exactMatch=true。
- 测试文件明确标记为ChatGPT GitHub connector test，不是Codex Desktop MCP test；不得合并main，除非另行审查。

## 3. Mac / Codex现场核查

状态：部分VERIFIED，Codex Desktop MCP真实调用仍UNVERIFIED。

- Mac设备：MacBook-Pro.local。
- Codex CLI版本：0.167.0。
- ~/.codex/config.toml存在。
- github MCP server已配置并enabled。
- MCP URL：https://api.githubcopilot.com/mcp/。
- MCP配置引用环境变量名GITHUB_PAT_TOKEN。
- Remote Shell当前环境中GITHUB_PAT_TOKEN不存在。
- macOS LaunchAgent环境中GITHUB_PAT_TOKEN存在（只核验存在性，未读取或输出值）。
- 未能证明Codex Desktop图形应用进程实际继承该环境变量。
- Codex CLI通过GitHub MCP完成身份读取或写入的测试未得到有效结果；不得标记通过。

## 4. 浏览器自动化限制

- 用户已完成GitHub邮箱验证并允许继续操作。
- TinyFish自动化服务本轮因钱包余额不足而未能启动后续操作。
- 因此没有完成Fine-grained PAT页面的权限编辑与保存回读。
- 不因用户确认页面操作或邮箱验证而推断Token授权设置已更新。

## 5. 安全说明

- GitHub页面读取工具返回内容曾包含疑似令牌敏感字段。阶段记录不保存、不复述任何令牌值。
- 出于凭据暴露风险，建议撤销曾在页面上下文中暴露的旧Token并重新签发最小权限Token；本阶段未代用户撤销或创建凭据。
- 不在仓库、交接文件或聊天记录中保存PAT、Token、密码或API Key。

## 6. 本阶段结论

- ChatGPT GitHub连接器：独立分支创建、文件写入、回读、正文一致性、Commit SHA及Blob SHA均已验证。
- Codex Desktop GitHub MCP：配置存在；运行时凭据继承、仓库访问及写入能力未验证。
- 两条连接通道严格区分，不用ChatGPT连接器成功替代Codex Desktop验收。
- main未被本轮测试文件写入；测试分支和测试文件保留，不合并、不清理。

## 7. 后续工作

1. 在安全环境撤销暴露风险旧Token，重新创建仅授权CHATGPT-GLOBAL-STANDARDS且Contents Read and write、Metadata Read-only的Fine-grained Token。
2. 通过macOS Keychain安全注入到Codex Desktop实际启动环境，验证应用进程继承；不得将Token打印到终端、聊天或仓库。
3. 通过Codex Desktop真实MCP调用读取仓库身份和文件；随后在另一个独立测试分支进行创建/回读测试。
4. 完成后再建立正式自动归档方案：Task级白名单、审批、幂等、审计、异常恢复、Mac镜像与新聊天接管。
5. n8n独立实例仍需真正不同的注册邮箱；本阶段未操作现有n8n生产资源。

## 8. 保护要求

- 保留R01—R19和阶段记录01—18，不覆盖、不删除。
- 保留本阶段测试分支和测试文件，未经单独审查不合并main。
- 不修改其他Task资料、n8n工作流、生产数据或Mac现有未提交成果。
- 所有新增记录必须写后回读并核对Task ID与正文。

## 9. 接管指令

继续Task ID GLOBAL-HANDOFF-OPS-001，所属Project为全领域专家。先读取GLOBAL_STANDARDS.md、PROJECT_REGISTRY.md、README.md、CHANGELOG.md、最新快照和最新阶段记录，再核对main HEAD、测试分支及Mac现场。Codex Desktop MCP写入仍为UNVERIFIED；ChatGPT GitHub连接器写入验收已VERIFIED。不要混淆两者。