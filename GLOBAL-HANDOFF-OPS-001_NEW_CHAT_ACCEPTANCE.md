# GLOBAL-HANDOFF-OPS-001｜全新聊天接管验收指令

**所属 ChatGPT Project：** 全领域专家  
**Task ID：** GLOBAL-HANDOFF-OPS-001  
**目标：** 验证全新聊天能否独立读取治理资料、识别Task身份、恢复真实进度并保持任务隔离。

## 使用方法

1. 在ChatGPT「全领域专家」Project内新建聊天。
2. 确认新聊天当前体验可以使用已授权GitHub读取工具/连接器。
3. 将下方测试指令完整粘贴到新聊天。
4. 将新聊天的完整验收结果复制回原任务对话。

## 测试指令（复制以下内容到新聊天）

请接管独立任务 `GLOBAL-HANDOFF-OPS-001`，所属ChatGPT Project为「全领域专家」。

本测试用于检验跨新聊天接管能力。不要依赖或引用其他聊天的记忆、上下文摘要或推测。必须通过当前聊天实际可用的GitHub工具读取下列私有仓库文件；若工具不可用，明确标记BLOCKED，不要假装读取成功。

仓库：`yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`  
分支：`main`

请依次实际读取：
1. `README.md`
2. `GLOBAL_STANDARDS.md`
3. `PROJECT_REGISTRY.md`
4. `GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-11_R02.md`
5. `STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-11_01_MAC_LOCAL_AUDIT.md`

完成读取后按以下项目输出：

### A. 任务身份识别
- Task ID、所属ChatGPT Project、任务名称、最终目标和当前主线。
- 与 `CHATGPT-GLOBAL-001` 的关系，以及为什么不能合并。

### B. GitHub读取证据
- 列出实际读取成功的文件。
- 每份文件给出一个能证明读取到正文的具体信息。
- 说明分支及可获得的文件SHA/版本；工具未提供的字段标记UNVERIFIED。
- 不得把本指令列出的文件名本身当作读取证据。

### C. 当前真实状态恢复
- GitHub快照写入和回读是否完成？
- Mac Remote本轮实际做了什么？
- 哪些HQ路径已检查？Git状态结果是什么？
- 哪些内容仍未查明？
- 本次测试尚未完成前，不得提前宣布跨新聊天接管已通过。

### D. 项目与文件隔离
- 哪些原始任务文件必须保持不动？
- 本Task最新快照和阶段记录路径。
- 为什么 `CHATGPT-GLOBAL-001` 的本地治理部署目录不是本Task专属目录？

### E. 下一步建议
- 给出本Task最合理的下一步。
- 不重复已经完成的Mac本地读取或GitHub写入。
- 不擅自修改文件、更新注册表、创建自动化、移动目录或提交本地代码。

### F. 验收结论

分别给出：
1. Task ID识别：PASS / FAIL
2. Project归属识别：PASS / FAIL
3. GitHub核心文件实际读取：PASS / FAIL / BLOCKED
4. 最新交接快照恢复：PASS / FAIL / BLOCKED
5. 阶段记录恢复：PASS / FAIL / BLOCKED
6. 任务隔离理解：PASS / FAIL
7. 当前进度恢复：PASS / FAIL
8. 是否存在虚构或超出证据的陈述：YES / NO

只有实际读取成功、身份准确、进度恢复正确且未混淆两个Task，才能给出整体PASS。

## 回传要求

将新聊天的完整验收结果复制回原任务对话。不要只回复“通过”；必须保留读取证据、阻塞原因和各项判定。
