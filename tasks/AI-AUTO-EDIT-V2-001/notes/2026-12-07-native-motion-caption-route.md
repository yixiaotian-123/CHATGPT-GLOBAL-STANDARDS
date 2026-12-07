# AI-AUTO-EDIT-V2-001｜口播原生动态包装路线核查

日期：2026-12-07；Task ID PROVISIONAL。

用户要求：现在确定优先制作方式，而非明日重新比较；解释动态包装实际在哪里制作。
- SOURCE_REPORTED（本轮查阅官方资料）：ChatCut Desktop 支持逐词动态字幕与自定义花字模板，动态预设要求 0.8.7+；Agent 可生成直接放入时间线的可编辑 Motion Graphics 组件，暴露文字、字体、颜色等参数。来源：https://chatcut.io/docs/caption-styles 、https://chatcut.io/docs/add-captions 、https://chatcut.io/docs/examples-motion-graphics 。官方 XML 交接不保留字幕、文字及未渲染动效：https://chatcut.io/docs/product-facts 。
- SOURCE_REPORTED：OpenFilm 可用 HTML/CSS/JS 构建动画并输出 alpha 视频，来源：https://openfilm.dev/docs/cli/ 。本项目已有历史合成 alpha 渲染证据，但跨软件真实字幕工作流未验收。
- PROPOSED：以 ChatCut 原生动态字幕模板和独立 Motion Graphics 为唯一优先路线；常规字幕用统一共享模板，复杂重点文字用原生动效组件。仅遇实际不可实现的效果再调用 OpenFilm 透明叠加并交源工程。无需 PS 或手工收集现成动效。交付 ChatCut 原生项目，不能把跨软件 XML 当作完整动态可编辑交付。
- UNVERIFIED：当前 Mac 离线，已装版本、实际调用、创意质量和工程保存未现场复核。未进行剪辑、安装、付费调用或媒体外传。
