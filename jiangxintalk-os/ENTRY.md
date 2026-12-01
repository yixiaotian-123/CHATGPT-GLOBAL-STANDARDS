# 《匠心Talk》跨 AI 通用制片仓库（jiangxintalk-os）

本仓库是《匠心Talk》栏目的跨平台单一事实源（Single Source of Truth），供 ChatGPT、Gemini、Claude、Codex 及栏目制片团队共同读取与接力执行。

> **存储边界铁律**：本仓库**仅同步轻文本（Markdown / JSON / SRT / EDL 时间码）**，原始音视频大文件一律留存本地/网盘，严禁上传至 GitHub。

## 一、强制读取与执行宪法
1. **先读索引再动笔**：任何 AI 接手工作前，必须先读取 `registry.json`、`constitution/IRON_RULES.md` 与目标嘉宾的 `guests/<TASK_ID>/AI_HANDOFF_SNAPSHOT.md`。
2. **严格区分治理状态**：`FROZEN`（冻结规范）、`PILOT_READY`（试行 SOP）、`READY_FOR_HANDOFF`（交接待审）、`PROPOSED`（待审稿）、`CASE_EXCLUSIVE`（案例专属）、`BLOCKED`（阻断）不得混用或私自升级。
3. **绝对嘉宾隔离**：严禁把某位嘉宾（或《野马》风格参考案例中的【专属】经历）的事实、数字、金句、问题结构套用到另一位嘉宾身上。
4. **双轨分离（V2.3 + 个人高端片 V1.0）**：
   - **轨道 A（账号流量内容，≥5 条按素材弹性定长，视频号/抖音）**：必须具备 0–5 秒倒叙强钩子与原始逐字稿精准时间码，严禁编造原话与廉价营销号套话。
   - **轨道 B（2:00–3:00 弹性个人高端名片片 · JT-PRODUCT-PERSONAL-001）**：遵循五要素开场钩子 + 8–15 秒还债落地、M1–M5 自适应商业模块（M5 无需求可 OMIT）、M4 六维价值证明链与 `R/E/G/D` 画面真实性分级（严禁 `G` 镜头充当证据或身份建立）。
5. **去 AI 感铁律**：严格执行 `constitution/ANTI_AI_RULES.json` 中的拦截规则；事实纪律评分低于 3 分直接一票否决，不得标记为 `READY_FOR_EDIT`。

## 二、当前嘉宾档案索引
| Task ID | 嘉宾 | 当前状态 | 版本 | 单文件一键接管入口 |
| :--- | :--- | :--- | :--- | :--- |
| JT-GUEST-ZCY-001 | 张超元（张校） | OUTLINE_PROPOSED | 正式采访大纲 V1.0-R2（2026-11-08 冻结）/ 筹备包 V0.1 | `guests/JT-GUEST-ZCY-001/AI_HANDOFF_SNAPSHOT.md` |
| JT-GUEST-WXM-001 | 王心明 | OUTLINE_PROPOSED | 程前方法应用手册 V1.0 / 大纲 R0.2.3（PROPOSED） | `guests/JT-GUEST-WXM-001/AI_HANDOFF_SNAPSHOT.md` |
| JT-GUEST-LX-001 | 雷旭 | TRANSCRIPT_ANCHORED | 正式采访大纲 V1.2（PROPOSED）/ 实拍定魂 V2.0 | `guests/JT-GUEST-LX-001/AI_HANDOFF_SNAPSHOT.md` |
| JT-GUEST-CXZ-001 | 陈溪竹 | OUTLINE_PROPOSED | 导演台本 V2.1（PROPOSED / REVIEW_REQUIRED · 尚未同步主干） | `guests/JT-GUEST-CXZ-001/AI_HANDOFF_SNAPSHOT.md` |
