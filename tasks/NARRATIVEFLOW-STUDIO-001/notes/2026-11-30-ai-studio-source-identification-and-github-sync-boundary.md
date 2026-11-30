# NARRATIVEFLOW-STUDIO-001｜2026-11-30 AI Studio 源工程定位与 GitHub 同步边界

- Task ID: NARRATIVEFLOW-STUDIO-001
- 日期：2026-11-30
- 主题：根据用户反馈继续反向追踪真实应用源码来源
- 状态：AI_STUDIO_PROJECT_IDENTITY_VERIFIED / ZIP_EXPORT_ID_MATCHED / AI_STUDIO_FILE_TREE_OBSERVED / GITHUB_CUSTOM_FEATURE_SCOPE_VERIFIED / GITHUB_SOURCE_REPO_NOT_FOUND_IN_ACCOUNT_DEFAULT_BRANCHES / LIVE_FILE_PARITY_UNVERIFIED / NO_CODE_CHANGE

## 1. 已找到的真实工程来源

**权威可编辑工程位置：Google AI Studio Build 项目**
- App ID：`67ceff33-492d-4107-85a0-e8e3ea489e69`
- URL：`https://aistudio.google.com/apps/67ceff33-492d-4107-85a0-e8e3ea489e69`
- 本轮Browser只读观察到当前已打开页面标题：`吉他吉叙事工坊 NarrativeFlow Studio | Google AI Studio`，页面URL中的App ID与ZIP中的项目ID完全一致。
- 当前AI Studio页面文件树观察到 `server.ts`、`server/geminiService.ts`、`server/githubService.ts`、`src/App.tsx`、多个TSX组件、types、services、utils、package.json、metadata.json等工程文件。
- 页面调试日志观察到AI Studio预览环境启动Node/Express/Vite服务并输出 `NarrativeFlow Studio 服务器正在监听 http://localhost:3000`；同时曾出现Vite websocket closed错误，后续出现多次CONNECTED日志。该观察不能替代正式部署健康检查。

## 2. ZIP 与 AI Studio 项目身份对应

本地解压工程：
- 路径：`/mnt/data/narrativeflow_audit_source`
- 原始ZIP：`/mnt/data/吉他吉叙事工坊-narrativeflow-studio.zip`
- ZIP SHA-256：`6527b7867b7a3a8505482aab25406456f1c250a21f84ed1b8378db03c79c37a4`
- ZIP中的 `README.md` 明确指向上述AI Studio App URL。
- ZIP中的 `.aistudio/artifacts/brain/67ceff33-492d-4107-85a0-e8e3ea489e69/` 使用相同App ID，并含 `implementation_plan.md`。
- ZIP中的 `metadata.json` 名称为“吉他吉叙事工坊 NarrativeFlow Studio”。
- AI Studio当前打开项目标题、URL App ID、文件树与ZIP项目ID相互对应。
- 判定：ZIP是该AI Studio项目的源码导出快照，项目身份对应已验证；ZIP与AI Studio当前所有文件逐文件内容完全一致尚未验证。

## 3. 重要纠正：应用内“GitHub仓库”功能不是应用源码同步

本轮读取ZIP源码：
- `src/components/GitHubRepoView.tsx` 的界面说明明确是把工作台生成的“分镜脚本与双平台发布包”推送至目标仓库，供手机审阅；并允许浏览公开仓库和导入Markdown技能文档。
- `handlePushProject` 调用 `buildProjectMarkdown` 后，将Markdown内容提交到用户选定仓库的指定路径。
- `server/githubService.ts` 提供仓库列表、目录浏览、文件读取和文件写入。
- 因此，截图中选择 `jiangxintalk-grok-knowledge`、`cinebreak-director-studio` 等仓库，是应用内容导出/技能库拉取的目标选择，不代表NarrativeFlow应用源码已经同步到这些仓库。

## 4. GitHub账户仓库核验

当前连接账户可访问6个仓库；已读取各仓库main默认分支的递归文件树：
1. `yixiaotian-123/desktop-tutorial`：仅README，GitHub Desktop教程模板。
2. `yixiaotian-123/jiangxintalk-grok-knowledge`：匠心Talk知识库文件。
3. `yixiaotian-123/AIFILM-SKILL-001`：AIVP专业Skill与知识文件。
4. `yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`：全局治理和Task Hub资料。
5. `yixiaotian-123/cinebreak-director-studio`：私有仓库，只有main一个分支、一个初始Commit、一个329-byte README；README是AI Studio通用模板。仓库描述是“CineBreak 导演拉片台”，与NarrativeFlow Studio并无已证实关系。
6. `yixiaotian-123/jiangcang-heritage-content-system`：匠仓非遗故事系统仓库，只有README，属于另一个独立Task。

在以上6个仓库的main默认分支文件树中，没有找到NarrativeFlow应用源码文件（如 `src/App.tsx`、`server.ts`、`server/geminiService.ts`、`src/components/GitHubRepoView.tsx`）或项目ID引用。GitHub文件搜索对App ID、NarrativeFlow Studio、geminiService.ts、GitHubRepoView.tsx也未返回匹配结果。结论仅覆盖本轮连接账户及上述默认分支核验；不宣称已逐一遍历每个非默认历史分支。

## 5. AI Studio原生GitHub同步与应用内GitHub功能是两套不同机制

Google官方Build Mode文档说明AI Studio支持：
- 从GitHub导入现有代码；
- 在 Settings > GitHub 中连接仓库，双向Push/Pull同步；
- 将工程源码导出为ZIP，在本地编辑器继续开发。

官方说明来源：`https://ai.google.dev/gemini-api/docs/aistudio-build-mode`（本轮搜索可读；页面直接打开时返回410）。

本轮没有打开AI Studio Settings > GitHub并读取该项目的原生连接状态，因此：
- AI Studio原生GitHub同步是否已经连接：UNVERIFIED。
- 是否曾经存在并已断开的源码仓库：UNVERIFIED。
- 当前可验证的完整源码载体：AI Studio Build项目 + 用户上传ZIP快照。
- 当前GitHub账户六个仓库默认分支中，没有发现与本应用匹配的源码仓库。

## 6. 专业结论与建议

1. 不应把 `cinebreak-director-studio` 当作NarrativeFlow源码仓库，也不应把 `jiangxintalk-grok-knowledge` 当作应用源码仓库。
2. 当前权威编辑源应认定为Google AI Studio App `67ceff33-492d-4107-85a0-e8e3ea489e69`；ZIP作为已核验身份的源码导出基线保留。
3. 为实现长期版本管理，推荐建立一个独立、私有、命名清晰的NarrativeFlow应用源码仓库（建议名：`narrativeflow-studio`），再通过AI Studio原生Settings > GitHub连接做双向同步；不要复用其他Task仓库。
4. 该方案涉及创建GitHub仓库及修改AI Studio连接设置。项目启动指令明确要求先确认仓库，不得擅自选择或新建，因此本轮未创建仓库、未连接/修改原生同步、未推送源码、未部署。
5. 进入下一步前只需用户批准是否按上述方案建立专属私有源码仓库；仓库名、归属和初始化方案由助手按Task隔离原则负责设计，不再要求用户自行查找仓库。

## 7. 证据状态

- AI Studio App ID与项目标题：VERIFIED（当前Browser只读观察 + ZIP README/路径交叉核对）。
- ZIP SHA-256与项目ID：VERIFIED。
- AI Studio文件树中核心前后端文件存在：OBSERVED_ONCE（当前打开页面只读观察）。
- ZIP与AI Studio全部文件逐一内容一致：UNVERIFIED。
- 应用内GitHub功能为Markdown项目内容推送/技能库拉取：VERIFIED（源码静态检查）。
- GitHub账户6个仓库main文件树盘点：VERIFIED（当前连接账户只读读取）。
- AI Studio原生Settings > GitHub连接状态：UNVERIFIED。
- 应用源码GitHub仓库：NOT FOUND IN CURRENT ACCOUNT DEFAULT-BRANCH AUDIT。
- 本轮无应用代码修改、无GitHub应用源码推送、无AI Studio设置修改、无部署。
