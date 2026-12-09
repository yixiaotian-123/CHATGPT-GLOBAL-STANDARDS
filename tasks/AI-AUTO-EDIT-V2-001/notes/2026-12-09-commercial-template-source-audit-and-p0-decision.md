# AI-AUTO-EDIT-V2-001｜商业口播模板源码审计与 P0 执行决策

- 日期：2026-12-09
- Task ID：AI-AUTO-EDIT-V2-001（PROVISIONAL）
- 所属 Project：AI自动剪辑项目
- 来源：用户提供的 Antigravity 商业口播视觉组件源码审计报告 V1
- 证据等级：源码审计结论为 SOURCE_REPORTED（报告称实际逐一读取九份 HTML、SKILL、SOURCE_INDEX、Reference 08；ChatGPT 本轮未独立读取本地源码）；历史 C0004 V6/V7 渲染验证为 SOURCE_REPORTED，不代表本轮重新测试。
- 本轮性质：独立专业评估与下一阶段执行范围决策；本轮未修改本地文件或 ChatCut 工程。

## 一、报告称实际审计范围

Antigravity 报告称实际列出并读取 `.agents/skills/ai-talking-head-editor/templates/` 下九个 HTML：
1. `ref-caption-editorial.html`
2. `ref-mg-behind-hero.html`
3. `ref-mg-staggered-tags.html`
4. `ref-mg-cinematic-formula.html`
5. `biz-kpi-cards.html`
6. `biz-policy-badge.html`
7. `biz-quote-typewriter.html`
8. `biz-timeline-rewind.html`
9. `biz-vertical-parallel.html`

报告称九个模板使用 ChatCut HTML `mount({ root, props, timeline })` 契约，无外部 URL/CDN/图片资源依赖，使用 PingFang SC / Songti SC 并回退 Noto Sans SC / Noto Serif SC；未在 push_asset 侧强制声明字体资源。以上均为 SOURCE_REPORTED。

## 二、五种目标技法映射

1. 财富占比扇形/圆环 + 水滴标签：尚未实现。
2. 人物前景 + 企业标签墙 + GDP 占比图：人物抠像报告称可复用 ChatCut 原生 V3 portrait mask；标签墙和 GDP 图未实现。
3. 六节点因果闭环：尚未实现；现有三枚阶梯标签不是等价能力。
4. 复古金融折线图 + 人物 PiP：折线图/复古图表未实现；人物 PiP 报告称可复用 ChatCut 原生视频轨。
5. KPI 竖卡：部分实现，存在缺陷。

## 三、现有组件审计发现

### KPI 组件缺陷
- `biz-kpi-cards.html` 使用 `if (!val) continue`，会错误跳过合法数值 0。
- 每帧调用 `replaceChildren()` / `innerHTML` 重建 DOM，存在不必要的重复创建与性能风险。
- 缺少单卡独立退场时间、容器位置/对齐和字号参数；16:9 适配不充分。
- 当前仅做过 JS 语法校验，未实机渲染。

### 残留样片默认值
- `ref-mg-behind-hero.html` 默认 `heroText="100万"`。
- `ref-mg-cinematic-formula.html` 保留 C0004 相关默认值（`¥1000`、`课程单价`、`1000人`、`100万`）。
- `biz-kpi-cards.html` 有 `25%` 兜底默认值。
这些应改为中性空值/明确占位符，避免样片数据成为模板事实默认值。该模板清理不等于重开 C0004 项目。

### 画幅与布局
- `ref-mg-staggered-tags.html`、`biz-vertical-parallel.html` 有 9:16 固定绝对坐标，16:9 可能溢出或裁切。
- `biz-timeline-rewind.html` 使用固定 top/height，假设竖屏全画布。
- 其他组件亦有固定 px 字号或位置；报告建议后续统一采用百分比/`cqw` 与安全区参数。
- 不应未经真实渲染测试就宣称所有组件支持 9:16/16:9。

### 字体依赖
- 报告称所有模板依赖本机字体族和回退字体，未通过 ChatCut `push_asset` 声明字体。
- 是否需要显式托管字体必须先读取当前 ChatCut Skill 与实时 Schema，并以实际导出验证；不得凭猜测添加字体 API 字段。

## 四、缺失组件的合理合并方式

报告建议四个新增组件：
1. `biz-share-chart.html`：同时覆盖财富占比图和技法 2 中 GDP 占比图，复用同一 SVG 扇形/圆环内核。
2. `biz-tag-wall.html`：企业/机构标签墙；人物抠像由 ChatCut 原生 V3 portrait 轨道处理，不重复实现。
3. `biz-causal-loop.html`：中心主题 + N 节点（默认 6，支持 3–8）+ 顺时针连线/揭示。
4. `biz-finance-chart.html`：复古金融走势图；人物 PiP 由 ChatCut 原生视频轨实现，模板只负责预留安全区。

该合并方式合理，可减少重复图表代码；四个新组件暂不在本轮直接开发，先验证已有业务组件和渲染契约。

## 五、独立决策：先执行 P0，不一次性推进 P0–P4

推荐下一步只执行一个聚焦批次：

### P0 范围
1. 修复 `biz-kpi-cards.html` 的 0 值判断。
2. 改善 KPI DOM 更新方式，避免每帧无意义重建节点。
3. 增加单卡独立退场、必要的布局/字号参数和画幅自适应；只实现能由当前 ChatCut 渲染器验证的能力。
4. 清除 `ref-mg-behind-hero.html`、`ref-mg-cinematic-formula.html` 与 `biz-kpi-cards.html` 中 C0004/样片专属数字和文案默认值。
5. 读取当前 ChatCut HTML Skill、push_asset 规范和实时工具 Schema，核实字体依赖与导出机制；不得臆造 API。
6. 在全新隔离的临时 ChatCut 测试项目中，对五套 `biz-*.html` 批量实机渲染。使用明确标注为测试的合成数据，不使用 C0004、不打开或修改任何既有生产工程。
7. 对 9:16 和 16:9 分别验证。若某组件不支持其中一种画幅，明确限制并修正或标注，不得只凭 CSS 推断。
8. 检查透明背景、文字溢出、字体回退、动画时序、数值 0、1–4 卡片数量、长数字、导出播放及工程保存/重开。
9. 输出简短结果：修复文件、真实渲染截图/导出路径、实际测试矩阵、问题及未验证项。

### 明确保护边界
- C0004 永久退出本轮及后续剪辑实战；禁止重新剪辑、返工、升级或修改其工程/媒体。
- 仅允许修改上述指定模板；其他 Skill、Reference、模板、源码、工程和媒体只读。
- 新建临时测试目录/工程，先检查路径是否存在；不得覆盖。
- 不执行 Git 初始化、提交、Remote 配置、清理、reset 或删除。
- 不调用付费服务，不外传素材，不公开发布。

### P0 验收后
只有五套现有 `biz-*.html` 在实际 ChatCut 环境达到可用状态后，再按 `biz-share-chart` → `biz-finance-chart` → `biz-tag-wall` → `biz-causal-loop` 的顺序补齐四种缺失视觉能力。四个组件可以作为一个后续开发批次，但每个都必须有源码检查和真实渲染验证。

## 六、当前状态
- 九个模板源码审计：SOURCE_REPORTED（Antigravity 报告）。
- 四种新商业视觉技法缺失：SOURCE_REPORTED。
- KPI 0 值与 DOM 更新问题：SOURCE_REPORTED。
- C0004 模板默认值残留：SOURCE_REPORTED。
- 历史四套 ref-* 的 C0004 V6/V7 实机渲染：SOURCE_REPORTED；只作为历史证据，不授权继续修改 C0004。
- 五套 biz-* 实机渲染：UNVERIFIED。
- ChatCut 当前字体资产与导出 Schema：UNVERIFIED，须由 Antigravity 在本地只读读取后决定。
- 本轮 ChatGPT 未修改本地文件或工程，未执行本地 Git 操作。
