# AI-AUTO-EDIT-V2-001｜商业口播模板 P0 完成记录与 P1 四组件开发决策

- 日期：2026-12-09
- Task ID：AI-AUTO-EDIT-V2-001（PROVISIONAL）
- 所属 Project：AI自动剪辑项目
- 来源：用户粘贴的 Antigravity P0 执行报告与工具调用记录
- 本轮判断：P0 报告验收通过，允许进入 P1；所有执行细节目前为 SOURCE_REPORTED，尚未独立读取 Mac 本地文件。
- Mac Remote 状态：本轮尝试读取本地工程时，Desktop Commander 返回本月用量已耗尽；未重试、未重连。独立本地回读为 BLOCKED。
- GitHub 状态：本记录及任务导航更新完成后须写后回读。

## 一、P0 报告内容（SOURCE_REPORTED）

Antigravity 报告称已完成五套商业口播模板修复、两套 ref 模板的旧样片默认值清理，以及隔离 ChatCut 测试工程的真实渲染验证。

### 修改文件
1. `.agents/skills/ai-talking-head-editor/templates/biz-kpi-cards.html`
2. `biz-policy-badge.html`
3. `biz-quote-typewriter.html`
4. `biz-timeline-rewind.html`
5. `biz-vertical-parallel.html`
6. `ref-mg-behind-hero.html`
7. `ref-mg-cinematic-formula.html`

报告称修改前七份文件已另存备份。

### 关键修复
- KPI 的 `!val` 判断改为显式空值判断，合法数值 0 可以显示。
- 移除每帧 DOM 全量重建，改用 mount 阶段创建的持久节点池。
- 增加 KPI 单卡独立退场、布局/字号/对齐参数、超长数值缩放及异常输入保护。
- 清除 KPI、人物后置大字和电影算式模板中的样片/C0004 默认数字与文案。
- 五套 biz 模板调整相对尺寸及画幅布局。
- 通过 ChatCut 字体目录查询，报告称使用 Noto Sans SC / Noto Serif SC 并通过 push_asset 字体预加载。
- 实机导出中发现 Flux runtime 的 timeline.durationSeconds 缺失导致 timeline rewind 提前退场；报告称已在五套 biz 模板中补充时长解析回退逻辑并复测。

### 报告称的验证结果
- 七套修改模板 JS 语法：7/7 通过。
- 五套 biz 模板在 9:16、16:9 共十个 MG 资产：10/10 导入成功，0 字体警告。
- 五套 biz 模板双画幅真实 MP4 导出和抽帧目视检查：全部通过。
- KPI 0 值、1 卡/4 卡、长数字专项测试：通过。
- 隔离测试工程 `P0_商业口播模板实机验证_20261209`：`validate_project` 返回 valid、issues=[]；窗口重开后 read_project 与 preview_timeline 正常。
- 报告提供了 7 个模板和 2 个导出 MP4 的 SHA-256，但本轮未在 Mac 本地独立复算。
- 两套 ref 模板本轮只清理默认值并做语法检查，没有在本次 P0 测试工程重新渲染。历史 C0004 V6/V7 渲染只保留为历史证据，不重新打开或修改 C0004。

### 相关路径（SOURCE_REPORTED）
- 测试根目录：`/Users/jitaji/Documents/ChatGPT/AI自动剪辑项目/实验区/模板P0修复与实机验证_20261209`
- ChatCut 工程 ID：`ec48d13f-ab55-4964-8fb0-160658c00531`
- 9:16 导出：`P0_biz_templates_9x16_1080x1920_final.mp4`
- 16:9 导出：`P0_biz_templates_16x9_1920x1080_final.mp4`

## 二、独立判断

P0 报告覆盖了源码修复、语法、ChatCut 导入、双画幅实际导出、抽帧、工程校验及重开预览，已达到进入下一阶段的证据深度。初始出现三次 TLS handshake timeout，但后续报告称工具调用、导出和复测成功；该瞬时错误不单独否定最终报告。

由于 Mac Remote 本月用量耗尽，ChatGPT 本轮无法独立回读本地文件和 MP4。因此：
- P0 完成状态：SOURCE_REPORTED（报告层面通过）。
- ChatGPT 本地独立回读：BLOCKED。
- 不得把报告内容表述为 ChatGPT 本轮 VERIFIED。

## 三、P1 决策：开发四套缺失的商业视觉组件

P0 已达到继续条件。下一步直接开发以下四个组件，不重复源码审计，不重做五套 biz 模板，也不再进行低价值基础测试。

### P1-1 biz-share-chart.html
统一实现财富占比与 GDP 占比的 SVG 比例图内核。
- 支持 sector / ring 两种展示模式。
- 数据、主标签、对比标签、颜色、入场/揭示/退场时间全部参数化。
- 支持 0%、1%、44.2%、100% 等边界值。
- 小比例扇区保持真实比例，不得为视觉效果擅自放大；可用引线/气泡标注增强可读性。
- 无有效数据时透明空画布，不使用样片数字作默认值。

### P1-2 biz-tag-wall.html
实现人物后方企业/机构名称标签墙。
- 输入为外部提供的名称列表，不生成虚构企业、品牌或 Logo。
- 支持标签数量、密度、行列布局、重点标签、错峰入场和主题色参数。
- 使用纯文字/基础图形，不依赖外部 URL。
- 该组件放在 ChatCut V2 背景层；人物抠像仍由原生 V3 portrait mask 轨道完成，不重复造抠像功能。

### P1-3 biz-causal-loop.html
实现中心主题 + 3–8 个外围节点 + 顺/逆时针 SVG 连线/箭头的因果闭环图。
- 节点内容、数量、顺序、方向、中心文字、颜色、揭示节奏全部参数化。
- 中文长文本自动换行并避免节点/箭头碰撞。
- 不自行编造因果节点或关系；严格按用户输入的数据和顺序绘制。
- 纯黑/暗底可配置，默认不锁死特定样片文字。

### P1-4 biz-finance-chart.html
实现可配置的复古金融/商业走势折线图。
- 数据点、X/Y 标签、单位、范围、关键点注释、纸面色调、曲线颜色、绘制时长参数化。
- 支持上涨、下跌、横盘、零值和负值，不写死任何历史指数、日期或市场数字。
- 使用内置 CSS/SVG 形成轻量纸面质感，不依赖外部图片。
- 提供 PiP 安全避让区域参数；人物 PiP 仍由 ChatCut 原生视频轨实现，不把人物视频嵌进 HTML。

## 四、P1 执行与验证要求

1. 先读取当前活动 ChatCut Skill、HTML runtime API、push_asset 和 export 的实时 Schema；沿用 P0 实测通过的契约和时长回退经验，不凭记忆猜字段。
2. 只新增上述四个 HTML 文件；不重构、不覆盖现有九套模板，不修改其他 Skill。
3. 每个组件保持一个清楚、稳定、可参数化的接口；避免过度通用化和堆叠无用参数。
4. 使用自造合成数据，不使用客户素材、C0004 或真实未核验商业数据。
5. 建立一个新的隔离 ChatCut 测试工程，9:16 与 16:9 各建立代表性测试时间线。
6. 每个组件至少覆盖：正常状态、长文本/长数字、边界数据、入场/停留/退场、透明背景；按组件特性补充节点数量、比例或正负走势测试。
7. 必须真实 push_asset、预览、导出 MP4、抽帧检查；仅 JS 语法通过不算完成。
8. 检查 runtime 动画时长，防止 P0 已发现的 timeline.durationSeconds 缺失问题重现。
9. 组件视觉质量以可读、准确、层级清晰、动画克制为准；不为了炫技添加无意义动效。
10. 完成后只更新必要的模板索引与 Reference 08 对应技法的实现状态；如果主 Skill 已能发现并调用 templates，不重复扩写主 Skill。
11. 记录源码路径、参数说明、真实渲染结果、工程保存/重开状态、导出路径和 SHA-256。

## 五、保护边界
- C0004 永久排除；禁止打开、修改、返工、重新导出或复用其工程/视频进行测试。
- 现有五套 biz 模板、四套 ref 模板和其他 Skill/Reference 保持只读，除非确有必要更新模板索引/Reference 08 的实现状态。
- 原始素材和生产工程只读；新建隔离工程和目录，不覆盖已有路径。
- 不执行 Git 初始化、提交、Remote 配置、清理、reset 或删除。
- 不调用付费服务、不外传素材、不公开发布。
- 仅在 P1 四个组件均完成真实渲染验证后，才将其状态标记为 VERIFIED；源码存在或语法通过不等于组件能力通过。

## 六、当前状态
- P0 五套 biz 模板修复和双画幅 ChatCut 实测：SOURCE_REPORTED，报告称通过。
- P0 两套 ref 模板默认值清理与语法验证：SOURCE_REPORTED；本轮未重新渲染。
- P0 本地独立复读：BLOCKED（Mac Remote 月度用量耗尽）。
- P1 四个新组件：PROPOSED / NEXT EXECUTION.
- C0004：EXCLUDED.
