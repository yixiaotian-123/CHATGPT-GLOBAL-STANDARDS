# AI-AUTO-EDIT-V2-001｜Stage 13：项目设置与来源重新整理

- 日期：2026-11-25
- Task ID：AI-AUTO-EDIT-V2-001（PROVISIONAL）
- ChatGPT Project：AI自动剪辑项目
- 本地目录：/Users/jitaji/Documents/ChatGPT/AI自动剪辑项目/项目设置与来源_V1.0/
- 状态：本地配置包 VERIFIED；ChatGPT Project Instructions / Project Sources 实际部署 BLOCKED / NOT DEPLOYED（当前工具无对应写入接口）。

## 1. 本轮已读取和核验的来源

- 当前Project文件列表：pasted.txt为source_kind=project；截图为source_kind=upload。
- 个人Library：AI自动剪辑2.pdf，16页，已完整读取；不等同于Project Source。
- GitHub：AGENTS.md、CHATGPT_HANDOFF_POLICY.md、PROJECTS.md、PROJECT_REGISTRY.md、R01、R02、Stage02、Stage03及Stage12。
- 本地：ai-video-editor主Skill及8份references、工作流升级草案、核心数据结构、剪辑决策引擎规则、Skill整合记录、ChatCut只读MCP记录、OpenFilm实测和Studio GUI阻塞记录、艺特实业试剪成果。
- 现场：本地项目master分支，无首次commit，无remote；原始工作区与既有成果未改动。

## 2. 本地新建配置包

目录：项目设置与来源_V1.0/

1. 项目指令/AI自动剪辑项目_Project_Instructions_V2.0.md
   - 115行
   - SHA-256：09457cc751d8be3c9ad990b77b275859f969f39cb0b817c6501e40260d7596fe

2. 项目来源/00_项目来源索引与部署清单_V1.0.md
   - 111行
   - SHA-256：e1cc0fb6d4c1652a03778c07a0d5c9abaa1a29c581a448bd7447d87e265b0b57

3. 项目来源/01_工具能力与执行边界_2026-11-25.md
   - 93行
   - SHA-256：b11c9eb060a96afe076adda32f1201d6d1e61c275d6abb0c355da34aeff43e8c

4. 项目来源/02_现有工程与数据结构状态_2026-11-25.md
   - 99行
   - SHA-256：28c908a8b25255d35cca2e0d9f2dabae34d2c378afa35c304047437511a0bf74

5. 项目来源/03_艺特实业7.6试点资料索引_2026-11-25.md
   - 87行
   - SHA-256：0b2bc86f0e5e5cedbfb2c4b08ad72c315156d79bf1acc8757996307d67000fd1

所有5份文件已写入并回读开头内容；哈希已现场计算。原有Skill、references、代码、测试、试剪和历史文档未覆盖或移动。

## 3. 项目设置的关键更新

- 主目标固定为：GPT完整导演任务包 → Codex调用核心Skill自主完成整条商业影片 → 内部QC → GPT审片 → Codex集中修改 → 最终验收。
- GPT不逐镜头遥控低层剪辑操作；Codex承担执行。
- 艺特实业7.6完整素材为端到端验收基准。
- 当前自动剪辑主线排除DaVinci Resolve。
- ChatCut为优先主剪辑执行路径；用户已表示Agent调用没有问题，不重复长时间测试连接入口。实际编辑、保存、工程重开、导出和结果读回仍需真实制作验证。
- OpenFilm仅定位为程序化视觉/标题/动态图形/透明叠加模块，不作为实拍主NLE。
- FFmpeg/FFprobe负责媒体处理和技术QC，不替代专业导演剪辑。
- 不新增工具候选、不重复已验证能力、不以少量素材测试替代完整影片。
- 保留所有本地代码、Skill、测试、历史试剪和Git未提交成果。

## 4. 推荐Project Sources核心清单（9份）

A. 专业剪辑知识与主Skill（5份）：
- .agents/skills/ai-video-editor/SKILL.md
- references/专业剪辑与叙事.md
- references/音乐声音后期.md
- references/素材管理调色与交付.md
- references/全片验收标准.md

B. 当前工具能力与工程/业务索引（3份）：
- 项目设置与来源_V1.0/项目来源/01_工具能力与执行边界_2026-11-25.md
- 项目设置与来源_V1.0/项目来源/02_现有工程与数据结构状态_2026-11-25.md
- 项目设置与来源_V1.0/项目来源/03_艺特实业7.6试点资料索引_2026-11-25.md

C. 来源索引（1份）：
- 项目设置与来源_V1.0/项目来源/00_项目来源索引与部署清单_V1.0.md

## 5. 未完成部署项

- Project Instructions：尚未粘贴并保存V2.0。
- Project Sources：尚未上传9份核心文件。
- 上传后需由用户在Project界面核对Sources列表，并抽查三份文件读取。
- 本轮不能声称Project部署完成。
- 原Project Source pasted.txt（R03）和Library PDF保留；未删除旧来源。
- 不上传原始艺特素材、MP4/MP3、联系表、数据库、日志和密钥。

## 6. 下一步

由用户在ChatGPT Project设置中粘贴Project Instructions V2.0，并将来源索引列出的9份核心文件加入Project Sources。用户完成后，在新一轮通过files.list和files.read核验实际部署，再标记Project配置验收通过。
