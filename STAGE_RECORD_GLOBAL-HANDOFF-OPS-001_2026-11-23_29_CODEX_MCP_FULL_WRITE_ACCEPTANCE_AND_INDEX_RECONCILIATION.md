# GLOBAL-HANDOFF-OPS-001｜阶段记录29：Codex GitHub MCP完整写入验收与索引纠偏

- 日期：2026-11-23
- Task ID：GLOBAL-HANDOFF-OPS-001
- Project：全领域专家
- 原对话标题：GPT在Github备份
- 前序快照：R27 / Stage28
- 本阶段目标：重新审计Codex本机原始会话证据，纠正P2/P3状态，清理README重复索引，并更新运行说明及双端归档。

## 1. 关键纠错

Stage28把Codex MCP实际只读和写入错误标记为UNVERIFIED/BLOCKED，是因为只检查了16:15失败会话，漏查16:18后续成功的独立Codex Desktop会话。

本阶段直接读取Mac本机Codex session JSONL，确认16:18会话中存在以下真实工具调用与结果：
- `mcp__github__list_branches`：成功读取分支；
- `mcp__github__create_branch`：成功创建隔离测试分支；
- `mcp__github__create_or_update_file`：成功创建测试文件；
- `mcp__github__get_file_contents`：成功从该分支回读测试文件；
- Codex会话中比较回读文本与原写入内容，返回 `exactContentEquality: true`，字符数296；
- 随后读取分支列表和Commit详情。

这是Codex Desktop/CLI通过独立GitHub MCP实际完成写入并回读的本地会话证据，不是ChatGPT GitHub连接器结果，也不是仅凭GitHub工件存在推断来源。

## 2. Codex MCP P2/P3验收结论

<badge>以下为文档语义，非UI标签</badge>

- P2独立GitHub MCP只读：**VERIFIED**。16:18会话包含真实只读工具调用及返回。
- P3独立GitHub MCP写入：**VERIFIED**。同一会话成功创建分支、写文件、回读，正文逐字符一致。
- 早先16:15会话的approval policy错误：真实发生，但不能代表后续16:18会话；两者均保留为历史事件。
- 16:18写入链路成功，不证明所有Codex运行配置或所有会话的approval policy均相同，也不需要为通过测试修改全局安全策略。

## 3. Codex MCP测试证据

- 仓库：`yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`
- 测试分支：`test/global-handoff-ops-001-codex-mcp-write-acceptance-2026-11-23`
- 分支创建时基于main HEAD：`e016de57d658d5fa6b186e96f7f69924c34ffe7b`
- 写入工具：`mcp__github__create_or_update_file`
- 回读工具：`mcp__github__get_file_contents`
- 文件：`mcp-tests/codex-mcp-write-acceptance-2026-11-23.md`
- Commit：`eca19a3dcc3ad40453a556b0ad4be8e334bb4b72`
- Blob SHA：`e112bdd85b9c5af4d6e55f7e58a1e136968947bb`
- 回读SHA：`e112bdd85b9c5af4d6e55f7e58a1e136968947bb`
- 回读字符数：296
- 精确正文比较：`true`
- 分支清单确认测试分支仍存在；main未被测试写入；历史ChatGPT connector测试分支仍保留。

本阶段再次通过独立GitHub读取工具核对：
- 测试文件正文与Codex会话中的写入正文一致；
- 文件Blob SHA一致；
- Commit文件diff为新增单一测试文件；
- 分支仍存在。

因此P3可判定VERIFIED。不要再把该测试分支来源标记为UNVERIFIED。

## 4. README索引清理

直接读取main README后发现：
- R21/Stage22/R22/Stage23/操作卡/Quickstart索引块重复出现两次；
- R26权威指针仍被标为当前，尽管R27/Stage28已成为更新版本；
- R27/Stage28权威指针已存在。

本阶段执行最小清理：
1. 仅删除第二次完全重复的R21/R22索引块，不删除首次历史记录；
2. 将R26指针标题明确改为历史/已被R27取代；
3. 保留R27/Stage28历史入口；
4. 新增R28/Stage29唯一当前权威指针。

CHANGELOG采用新增版本记录，不重写或删除旧的重复1.15.0历史段落。

## 5. Project Sources与新聊天验收边界

- ChatGPT Space工具当前列出的Drive-backed Spaces为空；list_pages分页也未返回可见Page。
- 当前Project Sources无法通过该工具直接检查；浏览器宿主拒绝读取chatgpt.com页面，不能改用绕过方式。
- Files项目来源检索未返回结果，但零结果不能证明Project Sources为空。
- 因此Project Sources部署仍为UNVERIFIED；不能宣称已部署，也不能断言一定未部署。
- 真正隔离新聊天验收仍需在「全领域专家」Project中新开聊天，当前聊天不能冒充该验收。

## 6. 本地运行说明更新

Mac根目录 `README_运行说明.md` 原V1.0第8节保留为2026-11-11历史验收记录，不改写历史；新增V1.1当前状态附录：
- 当前快照R28、Stage29；
- 当前Codex P2/P3均VERIFIED；
- 当前显式归档MVP可用；
- Project Sources与真正隔离新聊天验收仍未完成；
- 全账号后台监听/自动保存仍未实现。

## 7. 安全与保护

- Codex测试分支保留，不合并、不删除；
- ChatGPT connector测试分支保留；
- main只更新文档索引、注册表和变更记录，不把测试文件写入main；
- 保留R01—R28、Stage01—Stage29、Stage19/20两种版本；
- 不读取或输出PAT、Token、Cookie、密码、API Key；
- 不修改Codex全局approval policy或sandbox配置；
- 不修改GLOBAL_STANDARDS.md冻结规范；
- 不操作其他Task、个人n8n或生产数据；
- 不执行git clean/reset/force push。

## 8. 当前真实验收矩阵

| 项目 | 状态 | 依据 |
|---|---|---|
| GitHub显式归档 | VERIFIED | GitHub创建/回读记录 |
| Mac Remote本地镜像 | VERIFIED | 本地回读及Git Blob SHA核对 |
| 历史九份文件恢复 | VERIFIED | 9/9 SHA一致 |
| Stage19/20差异保护 | VERIFIED | 本地原件与canonical副本分别保留 |
| Codex MCP只读P2 | VERIFIED | Codex 16:18 session工具事件 |
| Codex MCP写入P3 | VERIFIED | 创建分支、创建文件、回读、exactContentEquality=true |
| README索引去重 | VERIFIED | GitHub回读确认R21重复索引从2处减为1处；Mac README Blob SHA匹配 |
| Project Sources部署 | UNVERIFIED | 当前工具不能检查Project Sources列表 |
| 真正隔离新聊天 | UNVERIFIED | 需要Project内新聊天 |
| 全聊天后台自动监听 | NOT IMPLEMENTED | 当前架构没有全局聊天事件钩子 |

## 9. 下一阶段

不再重复Codex P2/P3已通过测试。优先完成：
1. 回读R28/Stage29及README/注册表/CHANGELOG双端镜像并核对SHA；
2. 在可访问Project Sources管理界面时完成来源部署核对；
3. 由用户在Project中新开聊天，执行动态接管验收；
4. 其余归档流程按现有操作卡直接使用，不因Sources或新聊天验收未完成而停止显式归档MVP。

## 10. 新聊天接管指令

在「全领域专家」Project继续Task ID GLOBAL-HANDOFF-OPS-001。读取GLOBAL_STANDARDS.md、PROJECT_REGISTRY.md、README.md、CHANGELOG.md，再读取R28、Stage29及R28新聊天包。Codex MCP P2/P3已通过本机16:18真实session工具事件验证：list_branches、create_branch、create_or_update_file、get_file_contents，正文296字符精确一致，Commit eca19a3dcc3ad40453a556b0ad4be8e334bb4b72、Blob e112bdd85b9c5af4d6e55f7e58a1e136968947bb。Stage28错误标记已纠正。Project Sources与真正隔离新聊天仍未验证；不得将其夸大为已部署。保留所有测试分支和历史文件，不修改冻结规范或Codex全局安全策略。


## 11. 最终回读与双端核验补充（2026-11-23）

README最小清理已执行并回读确认：R21索引行由2处降为1处；R26权威指针已标记历史；R28/Stage29为唯一当前权威指针。CHANGELOG 1.21.0、PROJECT_REGISTRY R28/Stage29均已更新并回读。

Mac双端镜像已写入：R28、Stage29、R28新聊天包、根/Task PROJECT_REGISTRY、根/Task README、根/Task CHANGELOG；Task操作卡新增当前状态附录；根README_运行说明新增V1.1状态附录，保留原V1.0历史第8节不改写。

GitHub权威Blob SHA：
- R28：1f332e016547e01caaf5918462539302912c2d8f
- Stage29（本补充更新前）：dc63f6f945135eda6f6fd5a62a4185fe84ef5747
- R28新聊天包：b11e4b80cd78ec9fe27714218b25794b1b721918
- PROJECT_REGISTRY：e43389978e0a704b37bda3b02453d686723dca58
- README：dce4581b00ab9b2d8a479b81464ec01b5d0a774b
- CHANGELOG：2c91df8a154be3254e2e2b108a91a0e849240a41

本次写入后仍须按更新后的Stage29 Blob重新核验；本地根README_运行说明与两个本地索引为本地文件，不对应GitHub Blob，需通过回读和内容检查验证。
