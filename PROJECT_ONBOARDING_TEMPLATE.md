# 新项目标准启动模板

## 项目身份
- 项目名称：
- Project目标：
- 唯一Task ID：
- 项目范围与排除项：
- 最终验收标准：

## 项目专属配置
- 项目指令路径/状态：
- 专业模块与职责边界：
- 工具、账号、权限和限制：
- 高风险操作授权要求：

## 来源文件库
- 原始来源目录/仓库：
- 官方文档：
- 用户原始资料：
- 专业规范：
- 研究/案例：
- 历史执行证据：

## 来源索引字段
每份资料记录：文件名、真实路径、来源类型、作者/发布方、版本/日期、用途、证据等级、适用范围、核验状态、GitHub路径/Blob SHA（如适用）。

## 全局 Task Hub 自动接入（必须整合进完整 Project Instructions）
长期Project的完整Project Instructions必须直接包含 `PROJECT_INHERITANCE_INSTRUCTION.md` 的统一协议模块。GPT创建/修改Project时自动整合，不得让用户另行复制协议或逐聊天粘贴。
- 新聊天主动调用已连接的GitHub应用，读取当前main并解析正确Task ID。
- 每轮实质性工作在最终回复前归档到对应Task notes。
- 写后回读并核验正文、Task ID、Commit SHA、Blob SHA。
- 明确报告 SYNCED / NOT SYNCED / BLOCKED。
- 普通一次性问答不强制归档；不得声称全账号后台监听已实现。

## 部署核验
- [ ] 项目指令已实际配置
- [ ] 原始来源文件已实际添加
- [ ] 项目来源列表已核对
- [ ] 关键文件已抽查读取
- [ ] 本地文件与项目Sources已区分
- [ ] 工具权限已实际测试
- [ ] 能力边界已说明
- [ ] 验收标准可执行
- [ ] Task ID及交接记录已建立

## 状态结论
- VERIFIED：
- UNVERIFIED：
- BLOCKED：
- 下一步：
