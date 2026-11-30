# JCH-CULTURE-CONTENT-SYSTEM-001｜2026-11-30 Gemini / Google AI Studio GitHub接入能力研究

- Task ID：JCH-CULTURE-CONTENT-SYSTEM-001
- 日期：2026-11-30
- 证据状态：已查阅Google官方文档；本项目Google账号授权及实际读取尚未验证。

## 官方能力区分

1. Gemini网页聊天的GitHub Import code：可在电脑端将一个仓库导入聊天；私有仓库要求GitHub账号与Google账号关联；单次导入最多5,000文件、100MB；导入后为快照，不随GitHub更新自动同步；Gemini网页聊天的GitHub App不能写回仓库。
2. Google AI Studio Build mode：官方文档说明支持从GitHub导入代码，并在Settings > GitHub中进行双向push/pull同步。这是Build应用代码工作流，不等于Gemini网页聊天的只读导入。

官方来源：
- https://support.google.com/gemini/answer/16176929
- https://ai.google.dev/gemini-api/docs/aistudio-build-mode

## 本项目判断

当前私有仓库主要是Markdown文档，尚无应用源码。近期如需Gemini审阅资料，可用Gemini网页聊天Import code导入私有仓库快照；每次仓库更新后需重新导入/刷新，不能称为实时同步。进入软件开发后，再在AI Studio Build mode中验证双向GitHub同步。

当前状态：
- ChatGPT GitHub Connector：READ / WRITE / READ-BACK VERIFIED。
- Gemini网页仓库读取：UNVERIFIED（等待用户完成Google账号关联与导入）。
- Gemini网页写回：官方帮助说明不支持。
- AI Studio Build mode双向同步：官方文档说明支持；本项目尚未实际连接验证。
