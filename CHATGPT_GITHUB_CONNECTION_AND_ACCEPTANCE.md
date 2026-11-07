# ChatGPT ↔ GitHub 连接与验收操作说明

**版本：** 1.1.0  
**日期：** 2026-11-07

## 1. 目标

让支持GitHub连接器的ChatGPT体验按需读取授权仓库，并让项目Sources通过其实际支持的来源类型保存必要文件。连接器读取、项目文件来源、写入权限和后台自动化必须分别验证。

## 2. GitHub连接器的真实能力

根据OpenAI帮助中心《Connecting GitHub to ChatGPT》（2026-11-07核对）：

- GitHub连接后，ChatGPT可按需检索已授权仓库内容，包括代码、README和其他文档。
- 这是实时按需读取，不会创建同步GitHub索引。
- GitHub连接器在ChatGPT中的标准能力是只读搜索与读取；不能通过该连接器直接push或更新仓库。
- GitHub可用性取决于套餐、工作区和具体产品界面；可能在标准聊天不可用，但在Deep Research或Agent体验可用。
- 私有或新仓库必须在GitHub App授权范围内明确选中；新仓库可能需要约5分钟才显示。

官方说明：https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt

## 3. 连接GitHub

1. 打开ChatGPT设置中的Apps / Connectors（不同版本界面名称可能不同）。
2. 找到GitHub并执行连接。
3. 跳转GitHub后授权ChatGPT App。
4. 在仓库访问选择页，确认以下私有仓库被授权：
   - `CHATGPT-GLOBAL-STANDARDS`
   - `AIFILM-SKILL-001`
   - `jiangxintalk-grok-knowledge`（仅在需要时授权，保持知识隔离）
5. 回到ChatGPT，确认GitHub在目标使用体验中可用。

不要把“GitHub账号已连接”当成“所有仓库均已授权”。

## 4. ChatGPT Project Sources 与 GitHub 的区别

根据OpenAI帮助中心《Projects in ChatGPT》（2026-11-07核对）：

- Project Sources可上传文件或添加当前界面支持的应用来源。
- 官方文档列出的可直接添加应用链接来源包括Google Drive和Slack；不能假设GitHub仓库URL可以作为同步的Project Source。
- GitHub连接器可在项目聊天中通过工具菜单调用（如果该项目/套餐/界面支持），但这是按需读取，不等于将仓库同步进项目Sources。
- 若项目需要稳定、固定的知识文件上下文，应把必要文件实际上传到Project Sources，并在来源列表核对。

官方说明：https://help.openai.com/en/articles/10169521-projects-in-chatgpt

## 5. 新对话读取验收

在一个全新普通聊天中执行（需当前产品体验支持GitHub）：

- 请求读取 `CHATGPT-GLOBAL-STANDARDS/README.md`。
- 请求概述 `GLOBAL_STANDARDS.md` 的主要章节。
- 请求读取 `PROJECT_REGISTRY.md` 并指出AIVP的Task ID。
- 要求明确指出实际读取到的文件正文依据，不得仅凭此前聊天记忆回答。

通过条件：工具实际返回已授权私有仓库的文件内容，且与GitHub当前版本一致。

如果标准聊天中没有GitHub工具，记录为“该聊天体验不可用”，再按套餐支持情况在Deep Research或Agent体验测试。不得标记为全账号通用通过。

## 6. 项目Sources验收

对于AIVP项目：

1. 上传关键原始专业文件到AIVP Project Sources，或使用当前界面明确支持的来源连接。
2. 核对来源列表确实出现这些文件。
3. 抽查主系统指令、电影语言核心规范、Prompt编译核心规范和来源索引。
4. 只在实际可读取后，才标记为Project Sources已部署。

GitHub连接器按需读取不等于Project Sources已部署。

## 7. 写入与回写验收

ChatGPT官方GitHub App是只读连接器。仓库写入需使用Codex、已授权GitHub管理工具或其他明确写入权限的集成。

每次写入：
- 明确用户授权和目标仓库/路径。
- 写入前读取当前文件和SHA，避免覆盖并发更新。
- 保留原始资料和历史版本。
- 写入后回读验证内容和commit。
- 记录Task ID、证据、版本和变更说明。

## 8. 失败处理

- 登录失效：提示用户通过产品授权流程重新连接，不索取密码。
- 仓库不可见：核对GitHub App是否安装在正确账号、私有仓库是否已选中、组织是否需审批。
- 新聊天读不到：标记为未通过或该体验不可用，不宣称全局已打通。
- Project Sources不支持GitHub链接：上传必要文件作为稳定来源；GitHub连接器仍可按需读取。
- 写入工具不可用：保留读取能力，将回写标记为阻塞，不假称自动保存。

## 9. 重要限制

GitHub仓库是持久化、版本化外部知识。它不会训练模型权重，不会自动同步到所有ChatGPT聊天，也不会自动成为Project Sources。没有配置并运行自动化服务时，不存在后台自动研究、自动总结或自动回写。
