# YouTube 自动剪辑实战研究摘录

研究日期：2026-11-23。范围：公开 YouTube 视频搜索结果及视频说明/章节摘要。本轮没有取得可核验的逐帧完整观看记录或创作者后台数据，因此将视频说明中的流程视为作者自述/演示摘要，不把营销性效果数字当作独立验证事实。

## 1. 五个案例

### A. Jason Cooperson — How I Fully Automated My Video Editing (Claude Code)
- 发布：2026-06-29
- URL：https://www.youtube.com/watch?v=XeTAlZiIWHE
- 作者说明流程：Raw file → Rough Cut → Graphics → Second Pass → Captions + Music → Export。
- 方法：用 WhisperX 词级时间戳做口播粗剪；删除填充词/停顿并选择较佳重录版本；粗剪后叠加品牌预设动态图形；第二轮逐项检查图形；改动后只重渲染受影响小区域；纠正字幕专有名词；最后加音乐、导出；可经 Premiere MCP 交给 NLE。
- 借鉴：阶段拆分、粗剪与包装分离、局部重渲染、字幕复核、保留 NLE 交接。
- 限制：主要针对单人讲话/创作者视频；作者效率数字未经独立验证。

### B. Renzo Guevarra — How I Fully Automated My Video Editing (Claude Code)
- 发布：2026-09-12
- URL：https://www.youtube.com/watch?v=I9eJl_cC84I
- 作者说明：自动剪空白、选择较佳 take、放 B-roll、字幕、调色、音乐卡点；用户通过 Loom 语音反馈；AI 学习既有视频风格。
- 借鉴：持久化风格参考、可定位的审片反馈、任务分拆、复用风格规则。
- 限制：以个人频道/口播为主；全自动与商业结果属于作者宣传。

### C. Justin Brown / Primal Video — I Let AI Edit My Video in DaVinci Resolve... WOW!
- 发布：2026-09-10
- URL：https://www.youtube.com/watch?v=v3hzMGTb7Es
- 作者说明：约24分钟多 take 原始素材，ChatGPT 通过 DaVinci Resolve MCP 做基础剪辑、选 take、缩放、图形与4K导出；发现转录错误后改用 Deepgram 改善切点。
- 借鉴：AI 通过 MCP 驱动真实 NLE；先粗剪再校正转录与时间；保留可编辑工程；前置检查编辑器版本、授权与成本。
- 限制：主要是讲话内容剪辑；不能推导当前项目的 ChatCut/MCP 已有同等能力。

### D. Jack Cole — I Edited This Video In 55 Minutes Using AI
- 发布：2026-07-26
- URL：https://www.youtube.com/watch?v=FTet7gHXB_Q
- 产品：AutoCut，Premiere Pro / DaVinci Resolve 插件；视频为赞助内容。
- 作者说明：AutoCut Repeat 处理重复 take/粗剪；Auto Zoom 安排 punch-in/out；Auto B-Roll 根据转录找对应素材并放入时间线，作者替换不准确镜头；之后人工做调色、质感、转场音效、关键帧和音乐。
- 借鉴：任务级自动化、候选替换、人工精修、插件集成现有 NLE。
- 限制：赞助视频；55分钟是作者个人案例，不是通用工时承诺。

### E. AI LABS — This Just Killed AI Video Editing With GPT 6 Astra
- 发布：2026-09-16
- URL：https://www.youtube.com/watch?v=p565AqELA8M
- 作者说明：模型负责创意方向，Claude Code/代码 Agent 调用工具；先根据真实产品/网页与参考片生成可视化分镜/镜头计划，用户评论确认后锁定；逐镜头制作，先审第一个镜头再继续；组合镜头、修正镜头运动，最后设计与剪辑节奏匹配的音乐。
- 借鉴：导演与工具执行分离、可视化方案评审、先做样本镜头、镜头级复核、音乐与剪辑节奏协同。
- 限制：偏产品演示/录屏与生成式镜头，不证明能从大量活动实拍中自动发现故事。

## 2. 跨案例共通经验

1. 分阶段而非一次性长指令：粗剪、图形、字幕、音乐、导出分别处理并各自验收。
2. AI 决策必须落到真实编辑器/可执行时间线；工具能力要先验证。
3. 转录和切点必须复核；ASR时间戳及专有名词会出错。
4. 把重复劳动自动化，把叙事、色彩、声音、节奏和最终审美留给导演/编辑判断。
5. 局部迭代和局部渲染：修改一处，只重做受影响部分及必要的全局校验。
6. 用可视化审片反馈代替抽象文字沟通。
7. 品牌/风格参考应可持久复用。
8. 先验证单个镜头/任务，再批量展开。
9. 音乐是剪辑结构的一部分，不是最后随意铺上。
10. 真实检查工具版本、MCP可用性、授权、渲染成本和输出参数。

## 3. 适用于本项目的结论

现有项目已包含媒体探测、镜头索引、语义分析契约、候选检索、决策草案、导演路线评估、时间线编译、FFmpeg硬切渲染和技术QC，应优先复用。

YouTube 案例多为口播、产品演示或生成式镜头，不足以证明活动纪录片/品牌活动片可自动导演成功。活动片需要额外判断视觉事件、人物动作、场景变化、氛围声、跨镜头叙事关系和音乐结构，并明确实拍事实与剪辑建立的对照。

本地视觉模型的既有 M2 实验已显示稀疏帧容易误判时序与跨镜头关系；必须使用连续证据与可视化审片，不可凭单帧冻结切点。

## 4. 来源与版权边界

仅保存标题、公开 URL、作者说明的流程摘要和研究性方法总结；不复制视频画面、完整字幕或长段原文。实现第三方工具/代码前，另核对官方文档、版本、许可证、成本和数据处理条款。
