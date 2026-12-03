# JT-SYSTEM-CHALLENGER-001｜Codex用户级全局安装与跨目录发现验证 V0.1

- Task ID：`JT-SYSTEM-CHALLENGER-001`
- 日期：2026-12-03
- 阶段：Codex Skill工程化 / 用户级安装
- 记录性质：用户授权后的实际安装、哈希校验与跨目录运行记录
- 状态：`CODEX_USER_GLOBAL_INSTALL_PASS / CROSS_DIRECTORY_DISCOVERY_PASS / READONLY_SMOKE_TEST_PASS / FULL_WORKFLOW_NOT_VALIDATED / NOT_COMMITTED / AB_TEST_NOT_RUN`

## 1. 用户授权与权限范围

用户在本对话明确要求“执行下一步”，对应前一轮提出的操作：将Codex用户级Skill目录加入Remote允许目录，并安装`jiangxintalk-master`为Codex用户级全局Skill。

实际配置变更：
- 原有Remote `allowedDirectories`完整保留；
- 仅追加用户级Skill目录`~/.agents/skills`；
- 未扩大到整个用户Home、`~/.codex`或其他目录；
- 写后重新读取Remote配置，确认目标目录已在允许列表中。

## 2. 安装源与目标

- 安装源：挑战者系统本地工程内的`06_挑战者系统/JT-SYSTEM-CHALLENGER-001/.agents/skills/jiangxintalk-master`；
- 安装目标：Codex用户级目录`~/.agents/skills/jiangxintalk-master`；
- 安装前检查：目标目录不存在，未覆盖既有Skill；
- 安装动作：完整复制整个Skill目录，不只复制`SKILL.md`；
- 对比验证：源目录与安装目录执行递归目录比较，结果一致；
- Manifest验证：28/28文件SHA-256匹配；
- `SKILL.md`、`MANIFEST.json`、`agents/openai.yaml`、`references`、`scripts`均存在。

## 3. 跨目录实际运行测试

测试环境：
- Codex CLI：`0.167.0`
- 运行目录：另一个独立工程目录，不在挑战者系统知识仓库内；
- 该测试目录不存在项目级`jiangxintalk-master`副本；
- Sandbox：`read-only`
- Approval：`never`
- 模型：`gpt-6.1-terra`（按Codex实际运行头记录）
- Session ID：`01a23bb5-ee06-7722-aaab-3f464ba57b5a`

实际执行用户级Skill调用：
`$jiangxintalk-master`

Codex工具日志明确显示从用户级全局路径读取：
`cat ~/.agents/skills/jiangxintalk-master/SKILL.md`

Skill正确输出：
- 识别并加载`jiangxintalk-master`；
- 正确识别Task ID所属的系统身份与B系统边界；
- 正确列出M1–M6六大模块；
- 正确识别嘉宾制作十阶段；
- 正确识别完整嘉宾生产、单阶段/单模块、A/B挑战三种运行模式。

进程最终结果：
- `exit code 0`；
- Runtime约139.19秒；
- Tokens used：22,842。

因此，用户级全局Skill安装和跨目录发现/只读冒烟测试为`VERIFIED`。这不是仅凭文件存在推断，而是Codex在另一个工程目录实际读取了用户级安装文件并按其内容输出。

## 4. 运行警告与效率问题

本次跨目录测试期间：
- 出现`SessionStart Failed`及Codex memories phase2 no changes日志；
- 出现多次模型连接重试；
- WebSockets请求超时后回退HTTPS；
- 最终仍完成响应并以exit code 0退出。

因此：
- Skill发现与加载功能通过；
- Codex启动Hook、模型连接稳定性及Token/时延效率尚未优化；
- 不能把本次只读冒烟测试表述为完整嘉宾生产流程通过。

## 5. 未完成事项

以下状态保持未验证：
- 新嘉宾资料输入至完整十阶段生产的端到端运行；
- M1–M6所有模块的实际路由和数据合同交接；
- Gemini CLI适配与真实运行；
- Google AI Studio适配与真实运行；
- 正式A/B同输入独立生产及盲评；
- Skill V0.1冻结；
- 本地工程Git提交。

## 6. 保护与后续

- A系统未修改；
- 其他Task文件和权限未修改；
- 本地工作分支和未提交成果保留，不清理、不覆盖、不提交；
- 本记录只记录非敏感部署状态，不公开本机用户名、设备IP或私有嘉宾资料。

下一步优先：
1. Codex端到端嘉宾任务测试，先覆盖已采访嘉宾的M3→M4→M5→M6链路，再用新嘉宾资料验证M1→M6完整生产；
2. 定向诊断SessionStart Hook、网络重试与高Token开销；
3. Codex通过后适配Gemini CLI与Google AI Studio；
4. 跨运行环境验证通过后，冻结同输入A/B测试包并开展正式挑战。
