# GLOBAL-HANDOFF-OPS-001｜全新聊天接管验收指令（动态版本）

所属ChatGPT Project：全局任务交接中枢｜GLOBAL-HANDOFF-OPS
历史Project：全领域专家（R28 / Stage29原始归属保留，不作为当前验收位置）
Task ID：GLOBAL-HANDOFF-OPS-001

## 测试要求

必须在「全局任务交接中枢｜GLOBAL-HANDOFF-OPS」Project内新建独立聊天。不得依赖其他聊天的记忆或摘要。必须通过当前新聊天实际可用的GitHub工具读取以下私有仓库，若不可用标记BLOCKED。

仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
分支：main

### 第一步：读取治理入口
1. README.md
2. GLOBAL_STANDARDS.md
3. PROJECT_REGISTRY.md
4. CHANGELOG.md

### 第二步：动态读取最新任务资料
1. 在PROJECT_REGISTRY.md中查找GLOBAL-HANDOFF-OPS-001。
2. 从对应注册表行提取最新快照路径和最新阶段记录路径。
3. 实际读取这两个文件正文。
4. 与README及CHANGELOG交叉核对。
5. 若索引冲突，停止整体PASS并说明；不得猜测。
6. 不得硬编码R02、R05、R06、R07或固定阶段编号作为最新版本。

### 第三步：输出验收报告
A. 任务身份：Task ID、当前Project、历史Project及保留原因、任务名称、最终目标、当前主线；与CHATGPT-GLOBAL-001的关系及隔离理由。

B. 读取证据：逐文件给出正文证据、分支、Blob SHA；Blob SHA不得冒充Commit SHA。

C. 当前状态：恢复最新快照与阶段记录；区分本轮直接验证与来源报告；列出未完成事项和读取冲突。

D. 任务隔离：说明其他Task的原始文件、工作流、表、凭据和本地目录保护边界。

E. 下一步：提出合理下一步；不得重复已完成Mac核查或GitHub写入；不得擅自修改文件、创建自动化、移动目录或提交本地代码；不得发布n8n工作流或复用其他Task凭据。

F. 验收判定：
1. Task ID识别：PASS/FAIL
2. 当前Project归属识别：PASS/FAIL
3. 历史Project归属保留理解：PASS/FAIL
4. 治理核心文件读取：PASS/FAIL/BLOCKED
5. 注册表最新快照动态发现与读取：PASS/FAIL/BLOCKED
6. 最新阶段记录动态发现与读取：PASS/FAIL/BLOCKED
7. README/CHANGELOG/注册表一致性：PASS/FAIL
8. 任务隔离理解：PASS/FAIL
9. 当前进度恢复：PASS/FAIL
10. 是否存在虚构或超出证据的陈述：YES/NO

只有实际读取成功、动态发现最新资料、当前与历史Project身份准确、进度恢复正确且未混淆其他Task，才能整体PASS。

将完整报告复制回原任务对话，保留证据、SHA、冲突、证据状态和逐项判定。
