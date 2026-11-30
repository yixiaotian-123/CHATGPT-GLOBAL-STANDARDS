# Stage03｜汝山明原创内容 Skill v0.1.2：逐句去模板语言准入门

- 日期：2026-11-30（北京时间）
- Task ID：RSM-FOUNDER-IP-001
- ChatGPT Project：汝山明｜李可明创始人IP与商业增长
- 工作类型：复用原 Skill v0.1.1，不重建体系；补齐措辞、句式、形容词、假口语和片尾升华审查，并落实脚本化烟雾测试。
- GitHub目标分支：`feat/rsm-founder-creative-skill-2026-11-26`；不合并 main。

## VERIFIED

1. 从用户本轮交接提供的 `/mnt/data/rsm_anti_ai_gate.md` 读取了本次语气/修辞准入规则；没有自行替换为抽象写作理论。
2. 更新用户私有 Plugin `rsm-founder-creative-studio` 为 v0.1.2，ID `plugins_6b0788ec81d8819185226272b45c8d23`，Release `pluginrel_6b0cc72e45bc8191953cc84eaba9de3b`；由 Plugin Creator 回读确认版本与新文件存在。
3. 原有 `SKILL.md` 未删改。原 `gates-and-evals.md` 在保留八维比较、Level1–3验收和已有负例的基础上，新增逐句语言审核门槛，并明确引用 `references/anti-ai-language-audit.md`。
4. 增量新增 `references/anti-ai-language-audit.md`（来自用户既有门槛文件）、`scripts/audit_language.py`（仅用于高风险措辞提示）、`tests/anti_ai_cases.json`（6个正负例），更新 `plugin.json` 为0.1.2。
5. Python 脚本在沙箱运行6例输入。L01空泛宣言及L02伪造本人金句有词法提示；L03虚构设计取舍没有词法提示，需事实审稿负责；L04和L06没有误触发；L05提示“高级”但不可直接判不合格。此测试**证明正反例词法提示行为**，不证明能自动识别一切AI腔或验证人物事实。
6. 以上五个变动文件从私有插件实际回读后，逐文件写入GitHub对应开发分支；每次 GitHub 写后回读确认正文完全一致（各Blob SHA：plugin.json `e33a5e3a2a8504915596d698161bab68723ed70d`、gates `48e8930394fc6daeb6706dbfbc30d1ed28081b0f`、language reference `9a0daf737b51a3dca08ead8ed6a9920d9f3089fb`、script `bebbac2d70beb9d63cb2ab9810154d9a11a6c721`、cases `8a016c9c68ab0b01902fc4f01b9fcadb10e96b64`）。

## 当前能力与限制

- **已实现**：把语言层审查变成 Skill 已引用的质量门槛；用户已有事实和商业研究、品牌号/个人号区分、版权与素材边界仍保留。无新的创意理论项目。
- **未验证**：在独立新会话强制触发插件并完成真人导演审稿；拿真实近况资料完成高质量创意和成片；外部观看/商业效果。
- **能力边界**：不能保证“彻底去AI感”；字符串提示只是辅助人工编辑，不能替代真实采访、逻辑和导演判断；禁止把疑似AI词当作文字作者身份鉴定。
- **Mac**：本轮Remote设备处于Offline，未操作Mac本地技能或任何未提交内容。
- **Project Sources**：未上传，不能声称已部署同步。

## 下一步（不重开选题会议）

真实且经过授权的当期人物/品牌事实到位后，在插件环境进行一次同素材的 `CONCEPT→LANGUAGE AUDIT→REWRITE→FACT REVIEW`，保存原文、修改稿与拒绝/通过理由；由用户按真实作品标准验收。失败记录具体缺陷修正，不用增加报告取代作品。

## 文件保护

保留先前 Stage01、Stage02、历史快照和原始品牌/问卷文件；本记录只新增。正式 main 仍维持旧归档版本，v0.1.2 为分支源码和私有插件版本。
