# RSM-FOUNDER-IP-001｜汝山明创始人IP与商业增长

- ChatGPT Project：汝山明｜李可明创始人IP与商业增长
- Task ID：`RSM-FOUNDER-IP-001`，沿用既有编号
- 目标：连接当前真实品牌事实、人物价值、消费者购买动机与可信证据，形成真正有人愿意观看、可拍摄、可检验商业作用的原创内容。
- 最新当前工作：汝山明专属原创内容 Skill 的工程化、测试与跨聊天交接。
- 历史治理文件：仓库根目录 `GLOBAL_HANDOFF_RSM-FOUNDER-IP-001_2026-11-24_R01.md` 与 `STAGE_RECORD_RSM-FOUNDER-IP-001_2026-11-24_01_CONTENT_STRATEGY_HANDOFF_AND_GITHUB_ARCHIVE.md`，不可覆盖。
- 当前开发分支：`feat/rsm-founder-creative-skill-2026-11-26`；`main` 未因本阶段写入变更。

## 最新 Skill 源码

- [Plugin manifest](plugin/rsm-founder-creative-studio/plugin.json)
- [SKILL.md](plugin/rsm-founder-creative-studio/skills/rsm-founder-content-director/SKILL.md)
- [受众、品牌、事实边界](plugin/rsm-founder-creative-studio/skills/rsm-founder-content-director/references/brand-and-evidence.md)
- [原创创意发现](plugin/rsm-founder-creative-studio/skills/rsm-founder-content-director/references/creative-engine.md)
- [评审与验收](plugin/rsm-founder-creative-studio/skills/rsm-founder-content-director/references/gates-and-evals.md)
- [与已有编剧/导演/摄影 Skill 协作](plugin/rsm-founder-creative-studio/skills/rsm-founder-content-director/references/interop.md)
- [8个回归场景](plugin/rsm-founder-creative-studio/skills/rsm-founder-content-director/tests/scenarios.json)

**私有插件**：[rsm-founder-creative-studio](https://chatgpt.com/plugins/plugins_6b0788ec81d8819185226272b45c8d23)，个人私有范围；创建与回读成功，不等于真实交互效果验证成功。

## 最新任务记录

- [2026-11-26 Skill v0.1.1 阶段记录](snapshots/STAGE_RECORD_RSM-FOUNDER-IP-001_2026-11-26_02_CREATIVE_SKILL_V0_1_1.md)

## 核心限制

不得把历史媒体报道直接变成当期选题；必须保护品牌手册、问卷等原始文件，重要宣传事实核验后再发布。没有真实素材的创意应标明假设。未来的 Skill 行为、真人素材与成片验收尚未完成。Mac Remote 离线，未声称已安装到电脑或写入 Project Sources。

## 最新语言审查升级｜v0.1.2（2026-11-30）

- 私有插件 [rsm-founder-creative-studio](https://chatgpt.com/plugins/plugins_6b0788ec81d8819185226272b45c8d23) 已更新并回读为 **v0.1.2**。
- 新增 [逐句去AI模板审查规则](plugin/rsm-founder-creative-studio/skills/rsm-founder-content-director/references/anti-ai-language-audit.md)，强化 [准入评估](plugin/rsm-founder-creative-studio/skills/rsm-founder-content-director/references/gates-and-evals.md)；保留旧商业/事实评审。
- 新增 [提示脚本](plugin/rsm-founder-creative-studio/skills/rsm-founder-content-director/scripts/audit_language.py) 和 [6个语言层回归例](plugin/rsm-founder-creative-studio/skills/rsm-founder-content-director/tests/anti_ai_cases.json)。脚本仅词法提示；真正的事实、人物语气和创意质量需人工审核。
- [Stage03 执行与回读记录](snapshots/STAGE_RECORD_RSM-FOUNDER-IP-001_2026-11-30_03_ANTI_AI_LANGUAGE_GATE_V0_1_2.md)。Skill行为/成片/商业效果尚未验收；Mac本地安装与Project Sources部署未验证。主分支 main 未因本次插件源码升级而被合并。

## 内部实测｜2026-11-30 · v0.1.6

- 用户私有插件 [rsm-founder-creative-studio](https://chatgpt.com/plugins/plugins_6b0788ec81d8819185226272b45c8d23) 已发布/回读为 **v0.1.6**，release `pluginrel_6b0cc9d51094819194bb9956c4699dd2`。
- 本轮 Python 单元测试：`tests/test_evidence_guard.py` **21/21 通过**。新增覆盖“错误将品牌手册优化方案写成已实施事实”“仅填归属标记未在正文归属”“品牌定位‘外交茶叙’不应被误判为官方背书”“官方指定用瓷仍须专项核验”。
- 实际素材内部概念测试：使用用户品牌手册第1页和第38页的两段文字对照，机器只给 `READY_FOR_EDITORIAL_REVIEW_NOT_VERIFIED`；**编辑复审判 HOLD**，因为缺当期产品、本人决策和可授权真实使用场景，禁止进入可发布剧本。
- 这是规则与反例的实际测试，**不是独立插件对话触发验收、真正高水平原创作品验收或商业效果证明**。Mac Remote安装/Project Sources仍未验证，原始文件未改。
