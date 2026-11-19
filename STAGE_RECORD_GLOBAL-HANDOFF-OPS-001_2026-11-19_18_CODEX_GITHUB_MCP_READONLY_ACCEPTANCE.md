# GLOBAL-HANDOFF-OPS-001｜阶段记录18：Codex Desktop GitHub MCP只读连接验收

- 日期：2026-11-19
- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属ChatGPT Project：全领域专家
- 原对话标题：GPT在Github备份
- 阶段性质：Codex Desktop GitHub MCP只读连接验收；本阶段不执行写入测试，不修改仓库文件或其他生产资源。

## 1. 验收目标

确认Codex Desktop当前配置的GitHub MCP能否以已授权身份访问私有仓库：

`yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`

本阶段只验证仓库元数据与指定文件读取，不验证写入权限，不验证原始HTTP状态码。

## 2. Codex Desktop执行结果

证据状态：**SOURCE_REPORTED**（由用户从Codex Desktop回传执行报告；本聊天未直接观察Codex Desktop内部调用过程）。

用户回传结果：

- 当前账号：`yixiaotian-123`
- 账号ID：`130947662`
- 目标仓库：`yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`
- 仓库可访问；返回 `visibility: private`、`pull: true`
- 默认分支：`main`
- 三个文件均指定从 `main` 分支读取，并返回完整正文：

| 文件 | 读取结果 | 内容核验 | Blob SHA（前12位） |
|---|---|---|---|
| `README.md` | 成功 | 仓库说明、文档索引及连接能力边界 | `25891eed805b` |
| `GLOBAL_STANDARDS.md` | 成功 | 全局项目治理标准，版本1.0.0 | `1038bdc805f8` |
| `PROJECT_REGISTRY.md` | 成功 | 项目与任务注册表，版本1.2.0，更新日期2026-11-18 | `59a08eebb0f9` |

- 五次调用均返回 `isError: false` 和实际数据。
- MCP未暴露原始HTTP状态码，因此不能记录为“HTTP 200已验证”。
- 本次未收到明确HTTP 403或404返回。
- 全程未修改、创建、删除或提交任何内容。
- 未输出PAT、Token或其他敏感凭据。

## 3. 验收结论

**通过：Codex Desktop当前GitHub MCP只读访问链路可访问目标私有仓库，并能读取三个指定文件的完整正文。**

准确证据标签：
- MCP工具调用成功并返回实际数据：SOURCE_REPORTED。
- 仓库元数据及文件内容读取：SOURCE_REPORTED。
- 原始HTTP状态码：UNVERIFIED（MCP未暴露）。
- Codex Desktop经该MCP执行写入：未测试。
- PAT是否具备Contents写入权限：未测试，不得由 `pull: true` 推断。
- 本阶段无仓库写操作。

## 4. 本聊天独立核对（不同连接通道）

本聊天随后通过已连接的GitHub工具，对同一私有仓库进行了独立只读核对：

VERIFIED：
- 仓库元数据可读取，仓库为Private，默认分支为main。
- 成功读取README.md、GLOBAL_STANDARDS.md、PROJECT_REGISTRY.md、CHANGELOG.md、R18交接快照及阶段记录17。
- 当前读取到的PROJECT_REGISTRY仍指向R18及阶段记录17；本阶段开始时main最新提交为 `822d3c17088a33d12ba3d1d4f23a9b7b6c978927`（提交信息：Index R18 and stage 17）。

注意：本聊天GitHub连接器的读取成功，不等同于Codex Desktop MCP的执行证据；两条连接通道分别记录。

## 5. 未完成事项与限制

- Codex Desktop GitHub MCP写入能力尚未测试。
- PAT的Contents写入权限尚未验证。
- 原始HTTP状态码未由MCP返回。
- Mac本地交接中枢及其镜像索引本阶段未重新读取或同步。
- n8n独立Cloud账户/实例路线仍沿用阶段记录15—17的结论：此前准备的第二邮箱实际绑定当前个人实例，缺少真正不同的注册邮箱；本阶段没有重新检查邮箱或试用剩余时间。
- 当前个人n8n实例、Codex n8n探针及其他工作流均未在本阶段操作。

## 6. 安全边界

- 未进行GitHub写入测试。
- 未创建或调整Fine-grained PAT。
- 未输出或保存任何Token、密码、API Key。
- 未修改、激活、发布或迁移n8n工作流。
- 未付费、升级或创建新的n8n Cloud实例。
- 未修改Mac本地文件。

## 7. 下一步建议

1. 将本阶段记录及R19交接快照新增到GitHub，并更新README、PROJECT_REGISTRY和CHANGELOG；新增文件必须写后回读。
2. 若后续确需Codex Desktop向仓库备份内容，先设计独立分支上的受控写入验收；不得将本次只读通过解释为写入权限通过。
3. 写入测试需单独明确授权，限定目标分支、测试文件、内容和回滚/保留方式；不得触碰历史交接、规范原件或其他Task资料。
4. n8n独立实例路线仍需真正不同的注册邮箱；在此条件满足前不进行DCR、OAuth登录或Token交换。

## 8. 交接要求

继续使用Task ID `GLOBAL-HANDOFF-OPS-001`，不要与 `CHATGPT-GLOBAL-001` 或其他项目任务合并。以GitHub main上的最新交接快照、阶段记录和注册表为权威；Mac本地镜像状态须在实际读取后再更新。