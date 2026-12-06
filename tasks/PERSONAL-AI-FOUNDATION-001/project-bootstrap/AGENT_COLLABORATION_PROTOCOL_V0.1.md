# GPT × Antigravity × Codex 协作协议 V0.1

- Task ID：PERSONAL-AI-FOUNDATION-001
- 状态：PROPOSED / WORKSPACE_RULE_PREPARED / RUNTIME_NOT_VERIFIED

## 1. 协作目标

让GPT负责专业判断、总架构和任务控制，让Antigravity承担本地工作区实施和工程执行，并按需由Codex承担代码工程与独立测试。三者围绕同一Task身份、同一工作区规则和可回读的交付证据协作。

## 2. 职责分工

### GPT：总控与专业负责人
- 识别目标、需求、任务边界、风险和验收标准。
- 研究专业方法，设计系统架构和数据契约。
- 决定调用哪些知识、素材、Skill和Agent。
- 下发边界清晰的执行任务。
- 审查差异、测试结果和实际交付质量。
- 维护Task Hub记录和跨聊天交接。

### Antigravity：本地执行与集成实施
- 在用户打开并授权的本地工作区内读取文件。
- 实施被明确分配的文件修改、代码、脚本、索引和本地集成。
- 执行本地命令、测试和调试。
- 返回修改文件清单、diff、测试命令、测试输出、失败项和未解决风险。
- 遵守工作区根目录AGENTS.md；不修改全局~/.gemini配置或其他Task目录。

### Codex：工程专项执行与复核
- 承担明确分配的代码实现、重构、测试、修复和工程检查。
- 与Antigravity共享工作区时，必须由GPT明确指定唯一写入者。
- 未被指定为写入者时只做只读审查。
- 不自行改变项目目标、架构冻结决策、生产数据或全局审批策略。

### 用户：最终决策与授权
- 确认重大架构、创作方向、权限和外部影响。
- 批准需要购买、发布、删除、共享、生产部署或不可逆变更的操作。
- 不需要为常规专业细节承担架构设计责任。

## 3. 单一写入者原则

每个执行批次明确：
- 当前Owner Agent。
- 可读目录。
- 可写目录/文件。
- 禁止修改范围。
- 输入版本/Commit。
- 具体交付物。
- 验收命令和证据。

同一文件不得由GPT、Antigravity和Codex并行写入。需要第二Agent检查时，第二Agent保持只读；修复前重新指定写入Owner。

## 4. 标准执行循环

1. GPT形成短任务单：目标、输入、范围、限制、验收。
2. 执行Agent先读目标文件和当前状态，不直接全量重写。
3. Agent提交最小diff或新增文件。
4. Agent执行指定测试并提供原始结果。
5. GPT独立审查实现、差异、测试和边界。
6. 需要修复时只处理明确问题，不顺手扩大范围。
7. 用户确认关键里程碑后进入下一阶段。
8. GPT更新Task Hub增量记录并回读核验。

## 5. 数据与同步边界

- 本地工作区、GitHub Task Hub、私有项目仓库、ChatGPT Project Sources、Antigravity上下文和Codex上下文是不同通道。
- 一个通道写入成功，不代表其他通道同步。
- Antigravity读取AGENTS.md不代表它自动读取ChatGPT Project Sources。
- ChatGPT Project Sources上传不代表Mac或Agent自动获得文件系统权限。
- GitHub写入必须回读正文、路径、Task ID、Commit SHA和Blob SHA。
- 未完成回读时状态为NOT SYNCED；缺工具/权限为BLOCKED。

## 6. 当前工作区接入方式

本地工作区目标目录：
`~/Desktop/HQ/个人AI上下文与创作资产基础系统`

将该文件夹作为Antigravity workspace打开。根目录AGENTS.md是项目级规则入口。首次打开后，必须在Antigravity中检查已加载规则；在此之前状态为PREPARED_NOT_LOADED_VERIFIED。

本协议不授权修改Antigravity全局规则、其他项目的AGENTS.md、Codex全局审批或其他Agent的私有配置。
