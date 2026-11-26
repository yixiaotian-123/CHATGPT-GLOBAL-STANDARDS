# NEW CHAT TAKEOVER PACKAGE — COMMERCIAL-FILM-METHOD-001 — R03

请接管当前旧对话的同一任务，不要新建Task。

## 身份
- Task ID：`COMMERCIAL-FILM-METHOD-001`
- 所属Project：商业产品短剧创作方法研究与实战（以当前Project实际显示名称为准）
- 任务名称：商业短片参考视频逆向拆解、跨品类方法提炼与导演制作实战验证
- 原工作流聊天名称：用户称其为“短剧带货视频skill”聊天；该旧聊天已满。本交接承接的是它延续至当前对话的同一导演/制作任务主线。
- 最新交接：`GLOBAL_HANDOFF_COMMERCIAL-FILM-METHOD-001_2026-11-26_R09.md`
- 最新阶段：`STAGE_RECORD_COMMERCIAL-FILM-METHOD-001_2026-11-25_14_SEEDANCE_2.5_MODEL_SELECTION.md`
- GitHub repo：`yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`
- 分支：`feat/commercial-film-method-handoff-2026-11-25`（不等于main；未合并）

## 一、最终目标
以真实优秀商业短片为样本，拆解内容与导演视听实现，提炼跨品类可迁移方法，并通过真实拍摄/AI生成验证，建立可执行、可复用、可复盘的商业短片创作能力。不能以文档、Prompt数量或结构校验代替真实画面与成片质量。

## 二、必须分开的两个对话/任务
**本对话接管：COMMERCIAL-FILM-METHOD-001**
- 参考片逐镜逆向；
- 导演执行、表演、动作、Blocking、场景道具和连续性；
- 摄影、构图、灯光、材质、镜面空间；
- 平台无关Prompt与Seedance 2.5适配；
- 真实生成、审片、定向修复、复测。

**另一个独立内容策划对话：COMMERCIAL-FILM-CONTENT-001**
- 商业目标、受众洞察、产品价值与证据；
- 创意概念、故事/论证/体验结构；
- 文案、对白、旁白、字幕、AV Script；
- 向导演Task交付CONTENT_PACKAGE。
不得把两Task合并、共用交接文件或互相覆盖。内容Task最新R15指向紫梅山甜型纯发酵青梅酒实战；内容方法R0.2.1仍是候选版、未冻结、未完成跨品类实拍/生成验证。

AIFILM专业Skill体系是第三个独立专业能力项目，只作为专业接口，不合并代码、Skill、Schema或注册表。

## 三、已经完成，不要重做
S04 R0.6 36镜头平台无关Prompt母稿已完成：
- 36条图片/关键帧Prompt；
- 36条视频生成Prompt；
- 36组逐镜验收标准；
- 每镜包含叙事功能、源帧事实、景别/构图/焦点、动作/表演、Blocking、灯光材质、起止状态、连续性和禁止项。
- 21镜采用R0.5独立Blocking，其余15镜采用R0.4合同派生的保守Blocking。
- S08灯光覆盖全部36镜。
- S26/S27持镜连续性、S28镜面未知、S14与手持镜资产区分、S29画外握持、S30屏幕左右、S36静物锁机均已处理。

本地母稿路径：
`/Users/jitaji/Documents/ChatGPT/商业短片创作方法研究与实战/01_参考片逆向研究/BENCH-REFERENCE-AD-001/S04_R0.2_整合设计/S04_R0.6_36镜头平台无关图片与视频Prompt母稿_R0.1.md`

SHA-256：
`5a800384ede880234ce4eb7226eeaab630593c8cc64a2939d34dc0f8800e0aae`

Mac现场重跑校验器11/11 PASS。该结果只证明文本结构与关键门槛通过，不证明真实图片/视频质量。

## 四、用户已确认的模型选择
用户已经明确选择 **Seedance 2.5**。不要再问一次选什么模型。
但Seedance 2.5当前账号可用性、官方参数、输入参考素材方式和具体Prompt规范仍UNVERIFIED，需要先核验官方当前资料与实际界面，不得套用其他Seedance版本参数。

## 五、当前真正下一步
1. 核验Seedance 2.5官方当前文档和实际界面：模型入口、图/视频参考输入、生成模式、时长/比例/分辨率、音频、镜头/运动控制。
2. 保留R0.6不变，制作最小Seedance 2.5适配。
3. 小批真实测试高风险镜头：S14、S26–S30、S17/S19、S35；先静帧/关键帧，再短视频（以平台实际支持为准）。
4. S36真实产品画面等待产品身份、高清素材及第三方上传授权确认；正式AssetVersion仍为0。
5. 对实际输出审片、记录缺陷、定向修复、复测。未生成前不声称视觉质量通过。
6. 音轨人工听审、说话人/口型/音乐/音效核验并行补齐，但不强制生成台词或口型。

## 六、关键保护
- S14是浅木色圆角矩形镜；S26–S30是另一只方形手持镜。
- S26丈夫画外已持镜，S27丈夫入画持镜，不存在持镜人交接。
- S28保留镜中检查语义，精确反射几何未知。
- S29丈夫握持手在画外。
- S30丈夫screen-left、女主screen-right；人物解剖学左右手未知。
- S36静物锁定机位，不推近、不旋转。
- 正式批准AssetVersion=0。不得将金色软管擅自命名为品牌/产品，不虚构成分、功效、认证、销量、评价和包装文字。
- 未确认产品身份及外部上传权利，不向外部模型上传真实产品图。
- 不覆盖/删除R0.1–R0.6历史版本、原片、V1.2-R1工作簿、帧证据、镜面专项报告和本地未提交成果。

## 七、GitHub和注册状态
治理仓库main分支已读取AGENTS.md、CHATGPT_HANDOFF_POLICY.md、GLOBAL_STANDARDS.md、PROJECTS.md、PROJECT_REGISTRY.md、registry.json。PROJECT_REGISTRY.md是当前权威人工索引，PROJECTS.md与registry.json是shadow/proposed。main读取结果中没有发现这两个COMMERCIAL Task的正式登记；方法Task README称ACTIVE，内容Task README明确PROPOSED。不要擅自修改main或把feature分支同步说成正式登记/合并。

## 八、新聊天第一条指令
请先读取治理文件和GitHub中的R09交接快照、Task README、R08、Stage10-4、R0.6审查报告；再通过Mac Remote读取本地R0.6母稿和校验器。核对Project Sources实际可读性，不要把GitHub或Mac存在等同于Sources已部署。

完成接管后直接开始Seedance 2.5当前能力核验和最小模型适配，不重做36镜头Prompt文档，不重复询问已确认的模型，不要求用户重复提供历史信息。需要用户界面信息时只问最关键的一项或请求一张相关截图。

请明确区分VERIFIED、SOURCE_REPORTED、UNVERIFIED和PROPOSED。
