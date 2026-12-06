# 新聊天完整接管包 R34｜PERSONAL-AI-FOUNDATION-001

- Task ID：PERSONAL-AI-FOUNDATION-001
- 任务名称：个人AI上下文与创作资产基础系统
- 当前聊天原属Project：全领域专家
- 目标新ChatGPT Project：个人AI上下文与创作资产基础系统
- 目标Project状态：PROPOSED / READY_FOR_USER_UI_CREATION / NOT_CREATED
- 日期：2026-12-06
- Task Hub仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- 当前分支：feat/personal-ai-foundation-001-2026-12-05
- 分支最新核验基线：Commit 06db155f4b7ce3d0e2b6adce1077ed610d021f55；随后本部署包新增文件会形成新Commit，接管时必须重新读取分支HEAD。
- 分支状态：当时196 commits ahead / 111 behind main，DIVERGED；禁止未经专门审查merge/rebase/force-push。

## 1. 最终目标（用户确认）

建设一套能够理解创作任务、识别专业问题、调用合适的知识和创作方法，并持续提升实际作品质量的个人AI创作基础设施。

六大一级模块：
1. 个人上下文与创作偏好。
2. 个人影视素材资产库。
3. 专业知识与创作方法。
4. 专业Skill注册与调用路由。
5. GPT、Codex、Antigravity等Agent接入。
6. 真实创作任务验证。

文案只是专业知识与创作方法中的一个分支，不是总项目目标。单一模块完成不代表总项目完成。

## 2. 本轮项目决策

- 用户确认应以整个总项目创建独立ChatGPT Project，而不是建立文案/创意子项目。
- 目标Project名称：个人AI上下文与创作资产基础系统。
- 沿用原Task ID PERSONAL-AI-FOUNDATION-001，不创建替代Task。
- GPT负责总架构、专业判断和验收；Antigravity作为本地执行/工程协作Agent；Codex按需承担工程实现和独立测试。
- 任何Agent的权限、文件读取、写入、测试、GitHub和Project Sources访问均需分别验证。
- 当前ChatGPT连接未提供原生Project创建/修改Instructions/添加Project Sources操作，因此不能在此聊天声称已创建或部署。需用户在ChatGPT界面创建新Project并粘贴指令、添加Sources。
- Antigravity官方文档支持工作区根目录AGENTS.md作为项目规则；本包提供该文件。实际加载需打开工作区并检查。
- 原Task README当前仍记录ChatGPT Project为“全领域专家”；只有新Project实际创建后才能更新Task README为新Project身份。

## 3. 原有成果和状态（根据Task README/R33）

### 个人上下文
- 历史Task README报告Personal Context V0.2-R3共437行，用户已批准并冻结；R2和早期草稿保留为历史版本。
- 本轮未能在当前Remote可访问的HQ、Downloads和已搜索Library中定位R3原文件。状态：SOURCE_REPORTED / CURRENT_FILE_NOT_LOCATED。不得凭记忆重建或用摘要替代。

### 个人影视素材资产库
- 历史Task README报告本地资产库物理存储根目录及分类结构已建立；正式单资产索引仍为表头，0个资产正式入库。
- 外部素材盘路径 `/Volumes/日常素材盘/吉他吉素材` 本轮Remote返回NOT_FOUND。外部资产根目录未挂载/路径待恢复。
- 已完成多批VFX/3D/角色素材技术盘点和预览，但多项来源/商用权利仍待核验。
- 视频素材库仍不完整；素材索引不等于权利核验或可调用。
- 不完整笔刷下载按用户指示保持暂停，不处理。
- VFX-011按用户指示SKIPPED_BY_USER，不恢复。

### 专业知识与创作方法
- 现有747条候选文件清单；有限扫描范围为Downloads 434、HQ 113、本地Skill树200。
- SHA-256报告：639个不同哈希值；73组精确重复组，覆盖181条记录；没有删除或合并。
- 已建立专业知识来源登记表V0.1，5条候选来源，5/5文件大小、行数、SHA-256匹配。
- 三份COMMERCIAL-FILM-CONTENT-001研究文档已全文审查，但方法仍PROPOSED且归原Task所有。
- JT人物故事方法仅部分审查，跨Task调用权限未核验。
- 电影编剧R6 Skill仅部分审查，作者/出处/许可证未核验，不得安装或整体采用。
- 尚未建立运行中的知识检索系统或Skill路由器。

### Skill注册与路由
- 尚未实现运行时Skill Registry、检索或路由。当前只有来源登记和候选研究。
- 不复制专业Task的Skill正文，先建立引用、权限和接口契约。

### Agent接入
- 当前Mac Remote设备MacBook-Pro.local在设备列表中显示Online。
- Antigravity/Codex对本Task工作区的实际读取、写入、规则加载、测试和回传尚未验收。
- GPT-Codex工作台是独立Task，不并入本Task。
- 本部署包提供Antigravity/Codex共用AGENTS.md及协作协议，尚未验证Antigravity加载。

### 真实任务验证
- CB-01商业品牌影片、CB-02纪录片/真实人物故事、CB-03短视频/个人IP、CB-04高级TVC曾作为候选基准。
- CB-04及CB-04-BENCH-001已由用户明确要求暂停。不得继续LUMA/01创意、脚本、分镜、提示词、素材收集、生成或评分，除非用户明确重启。
- 用户明确否定汝山明中秋广告作为基准，不得继续收集其资料。
- 当前没有完成整套基础设施端到端实战验收。

## 4. 项目部署包

本目录文件：
- PROJECT_INSTRUCTIONS_V0.1.md
- PROJECT_CHARTER_ARCHITECTURE_V0.1.md
- AGENTS.md
- AGENT_COLLABORATION_PROTOCOL_V0.1.md
- PROJECT_SOURCES_INDEX_V0.1.md
- DEPLOYMENT_CHECKLIST_V0.1.md
- README.md

本地工作区目标：
`~/Desktop/HQ/个人AI上下文与创作资产基础系统`

ChatGPT Project Sources尚未添加。个人上下文原件和正式资产库根目录尚未找到，保持明确阻塞状态。

## 5. 下一步优先级

1. 完成ChatGPT新Project创建、Instructions粘贴保存和Project Sources首批部署（需要用户界面操作）。
2. 打开本地工作区于Antigravity，确认根目录AGENTS.md加载；只验证读取，不立即授权全盘写入。
3. 找回Personal Context V0.2-R3原文件及个人素材库真实根目录，建立私有来源索引；不重建原件。
4. 依据已存在的747条候选清单，做小批量内容审查；不再全盘扫描或批量下载。
5. 设计并实现Skill Registry最小可运行原型，先用3–5个有明确Task归属的Skill验证路由。
6. 设计GPT/Antigravity/Codex按权限读取相同任务上下文的最小闭环。
7. 选择一项真实、授权、难度足够的创作任务验证完整链路；CB-04仍保持暂停，不能默认恢复。
8. 逐模块验收，不以Project创建成功替代总项目完成。

## 6. 新聊天接管指令

新聊天启动后：
1. 确认当前Project名称及Task ID PERSONAL-AI-FOUNDATION-001。
2. 调用GitHub，读取main上的GLOBAL_STANDARDS.md、PROJECT_REGISTRY.md、README.md、CHANGELOG.md、AGENTS.md、CHATGPT_HANDOFF_POLICY.md、PROJECTS.md和registry.json。
3. 读取当前Task分支README和最新R34/R33交接、部署包文件及其后的Task notes。
4. 核对分支HEAD和DIVERGED状态，不merge/rebase/force-push。
5. 检查新ChatGPT Project是否已经由用户创建，以及Instructions/Sources是否实际保存并可读取。
6. 检查Antigravity workspace是否打开、AGENTS.md是否加载；未验证前标记BLOCKED/NOT_VERIFIED。
7. 继续本Task，不重新创建Task，不把任务缩小为文案知识库，不重复已经完成的素材盘点。
8. 每次实质性工作增量写入Task notes并回读。

## 7. 保护要求

- 保留所有原始资料、历史版本、未提交成果和其他Task文件。
- 不擅自修改其他Project的Instructions、Project Sources、Skill或客户资料。
- 不上传个人上下文原文、敏感信息、私有绝对路径或许可证不明的原始素材到公开Task Hub。
- 不删除/合并/重命名素材；不修改生产数据；不改变全局Antigravity/Codex权限。
- 不宣称Project创建、Sources部署、Agent接入或端到端验证已完成，除非逐项实际核验。
