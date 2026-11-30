# NARRATIVEFLOW-STUDIO-001｜2026-11-30 初始源码只读审计

- Task ID: NARRATIVEFLOW-STUDIO-001
- 日期：2026-11-30
- 审计类型：只读源码盘点与静态架构审查
- 依据：用户上传的 `吉他吉叙事工坊-narrativeflow-studio.zip`
- ZIP SHA-256：`6527b7867b7a3a8505482aab25406456f1c250a21f84ed1b8378db03c79c37a4`
- 状态：SOURCE_INVENTORY_VERIFIED / STATIC_REVIEW_VERIFIED / LIVE_VERSION_UNVERIFIED / NO_CODE_CHANGE

## 1. 来源与完整性

- ZIP 可读取，大小 20,903,225 bytes；77个条目（60个文件、17个目录条目）。
- 主要文件：`src/App.tsx`、14个TSX组件、`server.ts`、`server/geminiService.ts`、`server/githubService.ts`、`src/types/studio.ts`、`src/services/api.ts`、`src/utils/storage.ts`、`src/data/paradigms.ts`、三组测试文件。
- ZIP 内有 `.aistudio/artifacts/brain/.../implementation_plan.md`，元数据 updatedAt 为 2026-11-29T12:27:26.428413702Z。
- 无 `.git`、`node_modules`、`.env.local`；当前无法由ZIP确定Git commit或部署版本。
- 对常见 Google/GitHub token 格式及私钥头进行静态扫描，未发现匹配；仅表示该ZIP扫描未发现，不构成运行环境密钥审计。

## 2. 当前实现概览

- 前端：React 19、TypeScript、Vite。
- 后端：Node.js、Express。
- 模型：服务端 Google GenAI SDK；代码配置 PRIMARY_MODEL=`gemini-4-hydrogen`、FALLBACK_MODEL=`gemini-3.1-flash-lite`（本次未验证运行时可用性）。
- 主要流程：双入口（主题/传图）→ 选题 → 剧情框架 → 分镜脚本 → 发布与合规包。
- 辅助能力：自动去AI味、独立去AI味、三视角压力测试、单场三演法、导演精修、范式拆解/库、项目历史、Markdown导出、GitHub OAuth/读写。
- 六个专家席位由角色ID和页面状态驱动；各阶段由不同任务提示词路由到Gemini。三方审片在一个模型调用内模拟三种评审视角，并非三个独立模型/Agent互审。
- 本应用目前是内容策划与脚本工作台；未发现实际视频生成、配音、剪辑渲染或平台发布执行链路。

## 3. 高优先级问题（静态代码证据）

### P1｜上游修改后下游成果没有失效

`src/App.tsx` 中重新生成/切换选题、重新生成/精修框架、重新生成/精修脚本时，没有一致清除依赖旧上游版本的下游成果。可能出现新选题配旧框架/脚本/发布包。建议建立依赖版本或阶段输入哈希，变更上游时显式标记下游STALE并要求重算/确认。

### P1｜本地保存存在静默数据降级

`src/utils/storage.ts` 使用localStorage保存项目。配额失败时，重试逻辑会剥离项目列表中索引大于2的项目图片数据；`App.tsx` 保存effect未处理saveProjects返回值。刷新后旧项目图片可能消失，且用户不会收到明确告警。没有完整项目JSON导入/导出；Markdown不是完整备份。建议先建立明确保存状态、可恢复的JSON备份与导入，再评估IndexedDB/服务端存储。

### P1｜AI接口缺少应用层保护

`server.ts` 的 `/api/studio/*` 路由没有应用层身份验证、限流或用户配额；全局JSON body上限为25MB。若部署可被外部访问，可能被滥用消耗Gemini额度。公开部署实际暴露程度及AI Studio平台层防护本次未验证。建议增加会话/身份保护、IP与用户限流、输入长度/图片限制、并发上限和用量预算。

### P1｜事实来源与图像观察没有证据分级

`ProjectBrief.rawMaterials` 被标注为真实素材，`formatProductionAndTruthContext` 要求至少提取2个细节；但数据模型没有来源、本人自述/已核验/待核验状态。预置素材示例也使用“真实差评/老匠人原话”等口径而无来源字段。视觉模型输出没有区分肉眼可见事实与推断。存在把未核实素材或图像推断写成事实的风险。建议引入Claim/Source Ledger及“可观察/推断/未知”分层。

### P1｜生成结果缺少语义验证

各Gemini调用使用responseSchema并通过 `parseJsonSafe` 解析JSON，但之后主要是TypeScript类型断言，没有运行时语义校验。诸如4组选题、4–5幕、8–11场、时间码连续、目标时长匹配、beat ID唯一、反转伏笔回收等均主要依赖Prompt，不由代码验证。建议加入运行时Schema与时间轴/结构校验及有限修复重试。

### P2｜关键上下文在阶段间丢失

- `extraNotes` 主要进入选题提示词，后续框架/脚本/发布/精修未完整传递。
- `refineStage` 未接收完整ProjectBrief。
- 压力测试只注入生产约束/原始素材，没有完整目标受众与品牌目标。
- 发布包缺少类别、受众、原始素材和视觉事实的完整上下文。
建议统一ProjectContext，并在每次阶段调用传递必要且有来源状态的上下文。

### P2｜去AI味指标容易被误读

`aiSlopDetector.ts` 是固定词组与句长节奏规则，不是经验证的AI文本检测器；会有误报/漏报。UI的“0处硬性AI味套话”不代表脚本具备真人感或创意质量。脚本生成后自动调用deAiScriptPass，原始初稿未作为完整快照保存；现有ScriptSnapshot也只保存部分字段，手动台词编辑和采纳变体不保证先留快照。

### P2｜GitHub写入与OAuth韧性

- `pushFileToRepo` 会读取现有文件SHA后直接PUT覆盖；UI标注可覆盖，但没有独立diff/确认闸门。
- GitHub OAuth sessions/pendingStates使用服务进程内Map；会话token仅保存在React内存，刷新页面后前端丢失连接状态。多实例/重启场景的可靠性未验证。
- GitHub仓库列表固定per_page=50，无分页。
建议增加覆盖前diff与确认、完整提交SHA回执、持久化会话策略和分页。

## 4. 产品能力边界

- “爆款逻辑/弹幕/转发”当前主要由模型根据提示词推断；源码未发现抖音/B站/视频号趋势或表现数据接入，也未发现发布后CTR、完播、转发等反馈闭环。因此属于创意假设，不是数据验证的爆款预测。
- 发布模块生成标题、封面文字建议、置顶评论和模型合规自检；不是平台自动发布，也不是官方规则/法律审查。
- 全局MASTER_CRAFT_CONSTITUTION强制前5秒钩子、前65%避免硬广、泰/台式反转等倾向；需要判断这些是否仍是所有项目的硬规则，还是可按Brief/范式启用的条件规则。
- 实现计划与代码存在差异：计划称原图用于模型、压缩图用于本地保存；实际IntakeWorkspace先压缩到1024px再将该图发给Gemini。计划写“五位专家”，实际专家角色表为六位。计划目标1.5–4分钟，UI选项最高到4.5分钟。

## 5. 测试与未验证项

- 有3个测试文件、合计10个node:test用例，主要覆盖AI词库、GitHub路径校验和脚本快照工具。
- package.json没有test脚本；ZIP不含node_modules。本轮未执行build、lint或tests。
- 未验证AI Studio当前部署是否与ZIP完全一致；未执行真实Gemini生成、OAuth多实例测试、浏览器存储配额测试或外部滥用测试。
- GitHub私有仓库 `yixiaotian-123/cinebreak-director-studio` 的main只有README.md；本轮未将ZIP源码上传任何仓库。
- `jiangxintalk-grok-knowledge` 是知识发布仓库，不是该应用源码仓库。

## 6. 专业建议与优先级

先不重构“多Agent”，也不先增加专家席位。推荐顺序：
1. 建立可追溯源码基线并核实ZIP与线上部署版本。
2. 修复上游/下游状态失效、项目保存与备份、AI接口滥用保护。
3. 建立事实/素材来源台账、完整上下文传递、JSON与时间轴语义校验。
4. 用真实代表性创作任务建立质量基线，再决定是否引入独立审片Agent和仲裁。
5. 最后再做平台趋势/数据反馈与更大范围的产品扩展。

## 7. 保护与当前状态

- 本轮只读；没有修改ZIP源文件、没有修改AI Studio工程、没有部署、没有向应用源码仓库推送。
- 不覆盖或删除原始素材、现有知识库、历史Task记录。
- 本Task的ChatGPT Project归属及最终产品范围尚待用户确认。
