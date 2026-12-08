# AI-AUTO-EDIT-V2-001｜AI自动剪辑专业Skill与真实影片实战验证

- 所属ChatGPT Project：AI自动剪辑项目
- Task ID：AI-AUTO-EDIT-V2-001（PROVISIONAL）
- 当前工作分支：feat/talking-head-editing-knowledge-base-2026-12-08
- 基线：main @ 01e3e6c2300c1fae5363e396ec7927581d446a5d
- 当前阶段：口播剪辑知识库V0.1.0与Skill接入包首轮建设
- 状态：BRANCH_CREATED / CONTENT_WRITE_IN_PROGRESS / RUNTIME_NOT_VALIDATED

## 任务目标
复用成熟专业剪辑方法和现有工具，整合Codex可调用的专业剪辑Skill；最终以真实完整影片完成端到端制作、可编辑工程交付、GPT审片和集中修订。真实成片与工程是最终衡量标准，文档数量不是。

## 当前结构
- 原有主Skill：.agents/skills/ai-video-editor/
- 新增口播专项Skill：.agents/skills/ai-talking-head-editor/
- 口播专业知识库入口：knowledge-base/口播剪辑知识库/README.md
- Task增量记录：tasks/AI-AUTO-EDIT-V2-001/notes/

## 重要决策
- 不重建ChatCut已有A-roll、字幕、Motion Graphics和声音工作流；优先适配其现有Skill与工具。
- 口播处理顺序：A-roll定稿 → 字幕 → Motion Graphics / B-roll → 音乐 / SFX → QC。
- 普通字幕、定制动态字幕和独立Motion Graphics是三种不同技术对象。
- 不把五条样片的单次观察当作原作者工程参数或通用规律。
- 不开始真实剪辑，直到用户明确选择实际素材任务并确认进入制作；本分支建设阶段不触碰原始媒体。

## 文件保护与证据边界
- 原始素材只读；本分支不上传五条MP4、MP3、联系表或完整SRT。
- 本机项目工作区仍需现场核验；Remote当前未授权直接访问该工作区。
- 本分支位于公共Task Hub仓库；只写通用专业知识、Skill镜像和非敏感任务说明，不写商业原始素材。
- GitHub分支写入不等于本地Mac工程同步，不等于ChatGPT Project Sources部署。
- 本地回写前先读取当前文件并diff，保护未提交成果；不得覆盖本地更新。

## 下一步
1. 完成本分支全部知识文件和旧主Skill核心文件写入。
2. 写后回读并核验Blob SHA、Commit SHA和分支HEAD。
3. 由Codex将分支内容与本地工作区对照，确认无冲突后受控落盘。
4. 在真实口播任务中验证A-roll、字幕、Motion Graphics、B-roll、声音、工程保存重开和母版输出。
5. GPT查看真实成片并形成集中修改单。
