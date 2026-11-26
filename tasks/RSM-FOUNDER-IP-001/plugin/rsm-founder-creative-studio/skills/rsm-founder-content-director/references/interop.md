# 与现有影视专业 Skill 的受控协作

2026-11-26已读取以下已安装的 ChatGPT plugin skills 原文（**VERIFIED：本会话可读；不等于用户 Mac 本地也安装成功**）：

| 阶段 | 可复用专业 Skill | 只有什么时候调用/衔接 | 不可取代的汝山明专业门槛 |
|---|---|---|---|
| 剧本/结构 | `creator-screenwriter`（`skills://plugins/vision-art-creator/creator-screenwriter/skill.md`） | 真实创意被批准，用户明确进入脚本或文字叙事 | 不能编造李可明人生弧线；纪录/商业内容不强制三幕剧与英雄旅程 |
| 导演阐述 | `creator-director`（`skills://plugins/vision-art-creator/creator-director/skill.md`） | 剧本/创意和实拍条件已知，要求导演执行 | 镜头、表演、节奏必须兑现观看价值和品牌事实，不允许主题只剩空镜 |
| 摄影/光线 | `creator-cinematographer`（`skills://plugins/vision-art-creator/creator-cinematographer/skill.md`） | 用户需要具体摄影、灯光、镜头/画面设计 | 不因好看的镜头而接受平庸或无证据的内容；不擅自混用未授权品牌色 |
| 其他后期或生成 | 当前环境中已有 `creator-prompt-engineer`、`creator-final-cut-editor` 等描述 | 仅在明确进入对应真实制作阶段且工具可用、具权限时读其原始技能说明再用 | 不自动开始AI虚构人物活动或制作不具授权的成片 |

**调度方式**：汝山明 Skill 负责先审查当下证据、原创性、商业与观看价值。若 `REJECT/HOLD` 则不调后续模块；`GO` 后根据用户实际请求调用相应已安装 Skill 的指导。不能仅在文字中写“已调用”而实际上未读取或运行。下游交付必须带回同一版本的事实和创意意图，上游可据实际镜头可行性否决虚浮方案。

**互操作限制**：Skill 之间能否由运行主机自动激活、持久共享文件并执行任务，需要在目标 ChatGPT/Codex 环境实际验证；此文件仅定义协作契约，不是已经部署的多智能体工作流。`dircreative` 等要求显式调用的技能，不擅自绕过其启动约束。
