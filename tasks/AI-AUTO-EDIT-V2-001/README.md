# AI-AUTO-EDIT-V2-001｜AI自动剪辑专业Skill与真实影片实战验证

- 所属ChatGPT Project：AI自动剪辑项目
- Task ID：AI-AUTO-EDIT-V2-001（PROVISIONAL）
- 当前工作分支：feat/talking-head-editing-knowledge-base-2026-12-08
- 创建基线：main @ 01e3e6c2300c1fae5363e396ec7927581d446a5d
- 最近核验main：300834157fb46de3bd1c653a9958032c1dc7b64a
- 当前阶段：口播剪辑知识库V0.1.0与Skill接入包首轮建设
- 状态：KNOWLEDGE_BASE_V0.1.0_SYNCED / TALKING_HEAD_SKILL_SYNCED / LEGACY_SKILL_12_OF_12_MIRRORED / LOCAL_INSTALL_PENDING / RUNTIME_NOT_VALIDATED

## 任务目标
复用成熟专业剪辑方法和现有工具，整合Codex可调用的专业剪辑Skill；最终以真实完整影片完成端到端制作、可编辑工程交付、GPT审片和集中修订。真实成片与工程是最终衡量标准，文档数量不是。

## 当前结构
- 原有主Skill：.agents/skills/ai-video-editor/
- 新增口播专项Skill：.agents/skills/ai-talking-head-editor/
- 口播专业知识库入口：knowledge-base/口播剪辑知识库/README.md
- Task增量记录：tasks/AI-AUTO-EDIT-V2-001/notes/

## 已完成（GitHub分支）
- 新口播专项Skill、11份执行Reference、来源索引、知识库索引和Task记录已写入并读回。
- 原Professional Edition 1.0本机Skill目录共12个文件（4个根目录文件、8个references文件），已全部镜像至本分支。
- 原主Skill增加口播专项Skill路由；其内容与本机当前SKILL.md仅有这一处预期差异。
- 其余11个原Skill文件与本机读取内容逐字一致；主Skill在加入路由后也与分支文件逐字一致。
- GitHub写入后已回读，文件内容、长度和Blob SHA已取得。
- 本任务只写入本工作分支，没有写入main。

## 分支关系
- 本分支创建时基于main @ 01e3e6c2300c1fae5363e396ec7927581d446a5d。
- 最近核验main为300834157fb46de3bd1c653a9958032c1dc7b64a；main在本任务期间独立前进，本任务未合并或rebase其他任务提交。
- 不修改main，不擅自合并。

## 重要决策
- 不重建ChatCut已有A-roll、字幕、Motion Graphics和声音工作流；优先适配其现有Skill与工具。
- 口播处理顺序：A-roll定稿 → 字幕 → Motion Graphics / B-roll → 音乐 / SFX → QC。
- 普通字幕、定制动态字幕和独立Motion Graphics是三种不同技术对象。
- 不把五条样片的单次观察当作原作者工程参数或通用规律。
- 不开始真实剪辑，直到用户明确选择实际素材任务并确认进入制作；本分支建设阶段不触碰原始媒体。

## 文件保护与证据边界
- 原始素材只读；本分支不上传五条MP4、MP3、联系表或完整SRT。
- 本机项目工作区Git仍无首次Commit，master分支下多个目录未跟踪；本次未做Git写操作。
- 原有本机Skill文件本轮仅读取，未修改。
- GitHub分支写入不等于本地新Skill安装，不等于ChatGPT Project Sources部署。
- 本分支位于公共Task Hub仓库；只写通用专业知识、Skill镜像和非敏感任务说明，不写商业原始媒体。

## 下一步
1. 在本机项目新增口播专项Skill目录与知识库文件；先核对目标不存在，再新增，不覆盖旧Skill。
2. 对原主Skill做最小路由修改，保留现有124行主体内容。
3. 检查Codex对项目级Skill的发现/调用方式及skills-lock.json约束，验证新Skill可被实际加载。
4. ChatGPT Project Sources需要另行添加知识库文件；当前尚未部署。
5. 用真实口播任务验证A-roll、字幕、Motion Graphics、B-roll、声音、工程保存重开和母版输出。
6. GPT查看真实成片并形成集中修改单。
