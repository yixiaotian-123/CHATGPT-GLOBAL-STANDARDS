# 口播剪辑Skill｜来源与证据索引

日期：2026-12-08
Task ID：AI-AUTO-EDIT-V2-001（PROVISIONAL）
版本：Talking Head Knowledge Base V0.1.0

## A. 用户提供的Project Sources
- 01_专业剪辑主Skill.md：Professional Edition 1.0主Skill基线；
- 02_专业剪辑与叙事.md：专业剪辑判断、镜头语言、节奏；
- 03_音乐声音后期.md：音乐、声音、对白和混音；
- 04_素材管理调色与交付.md：媒体管理、调色、字幕和交付；
- 05_全片验收标准.md：全片硬性要求、创作审片和缺陷等级；
- 06_工具能力与执行边界.md：工具能力与边界；
- 07_现有工程与数据结构状态.md：原工程结构和保护规则；
- 08_艺特实业7.6试点资料索引.md：业务试点边界和后续验收；
- AI_AUTO_EDIT_V2_001_MASTER_EXECUTION_MANUAL_2026-11-25_V1.0.md：主线、工具边界、交付要求。

## B. 五条用户参考样片
已读取五条原片、关键帧联系表、部分关键帧和Whisper small自动转写SRT。初轮为关键帧/结构拉片，不是逐帧完整镜头表；五条音轨未完成逐段人工听审；没有原作者工程。原始视频没有上传GitHub。

| 文件 | 时长 | 帧率 | 主要学习点 | 证据 |
|---|---:|---:|---|---|
| 下载 (5).mp4 | 34.319s | 30fps | 左右/上下/前后式字幕排版 | OBSERVED_ONCE |
| 下载 (6).mp4 | 47.500s | 30fps | 信息图、画中画、抠像、滑入、缩放、位置关键帧、翻页音效 | OBSERVED_ONCE |
| 下载 (7).mp4 | 69.467s | 30fps | 人物特写、明暗、暖色塑形光、关键词大字 | OBSERVED_ONCE |
| 下载 (8).mp4 | 82.100s | 30fps | 简洁口播、机位、表情动作、B-roll和光线 | OBSERVED_ONCE |
| 下载 (9).mp4 | 190.241s | 25fps | 案例展示框架、章节、概念图、作品和界面例证 | OBSERVED_ONCE |

## C. 本机已安装ChatCut Skills
Remote设备的全局Skill目录中，本轮直接读取并计算了以下文件SHA-256。它们是本机安装的ChatCut专业Skill来源，不是本项目原有ai-video-editor目录的镜像。

| Skill文件 | SHA-256 |
|---|---|
| chatcut-talking-head-guide/SKILL.md | 0bcc2624a6dde067000e9f2d53a43c6c0479ac9fc5efff771fdb56130921e195 |
| talking-head-guide/references/motion-graphics.md | f74316299d85f2abf4de96f404e7a4a83072625d845089dec1631622b8dcdb94 |
| talking-head-guide/references/captions.md | 5ffd15dea515d1dc9ada52c160fe01ca53f26fc60266cef80a35d58c84596dcc |
| talking-head-guide/references/b-roll.md | 35dc11168c4839514339c874bfa77c581abde787b76b036bb981523e2e22ef87 |
| talking-head-guide/references/audio-and-music.md | 932b4eb43a94924f22ff6b8504865c34f9f266f5775c81e0de7eae8e99e7b479 |
| chatcut-create-motion-graphics/SKILL.md | f2c53f155fefb96bc39b9200165c17f2bb578b336707f7bacb39a8cf6bf82ec4 |
| create-motion-graphics/references/runtime-api.md | 63caf18b58b5f6dfdb0b7c9f78c0fbd64fc86f0696d24faa90358491abeb35f7 |
| create-motion-graphics/references/jsx-layout.md | 9b4df611fc7f697a5081c9c12f12be7e7c3143a43035d8909545341d0895e746 |
| create-motion-graphics/references/overlay-composition.md | 6c76bf7fb40874588b50131be489f8126fc5142fd9571f31a2ba98c6af0a19c2 |
| create-motion-graphics/references/media-composition.md | b6f2c8c44edf920e29cc66cb93a3f4d5ea82a31e8cb1e6e07c179483fd834382 |
| create-motion-graphics/references/instance-and-template-reuse.md | 60acea1af7096e71f8c2654645c3813a784f6929426536f19f7fd0fcc9a53124 |
| create-motion-graphics/references/processing-capabilities.md | 18a828751496b8452fdaa1fe19c0aac9afebeaddbc5a5fecde572aefb4c39267 |
| chatcut-caption-template-impl/SKILL.md | 764729ef1fc79df5384705cf4d2febd18af492b82100542977a8207e9ca72c6f |
| caption-template-impl/references/mg-captions.en.md | ff6c1576217eabdf8020479e28171c4c659c36a3d9f9cc2eccf27767c4bef832 |
| chatcut-transcription/SKILL.md | 79d56be1248461516dbef51c1422a0754bcae7e98c200bdfba7c23120d17cf99 |

## D. 证据状态
- VERIFIED：Project Source文档实际读取；本机上述ChatCut Skill文件实际读取并计算SHA；GitHub主Skill文件搜索与分支检查。
- OBSERVED_ONCE：五条样片的联系表、关键帧、部分效果说明和结构观察。
- SOURCE_REPORTED：Project Source中对Professional Edition 1.0及历史工程状态的记载。
- INFERRED：将样片表现映射到ChatCut现有字幕、MG、时间线和声音接口的制作方案。
- UNVERIFIED：本知识库尚未在目标ai-video-editor项目目录安装；ChatCut完整编辑、保存、关闭重开、导出和全片质量尚未通过真实口播任务验收。

## E. 重要边界
Remote当前允许读取全局安装的ChatCut Skills，但不允许直接访问本机项目工作区。因此本轮能核验ChatCut模块，不能核验项目工作区中的原Skill实时状态。原Skill镜像使用当前Project Sources完整副本；回写本地前必须先做差异对比。
