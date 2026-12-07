# BENCH-01｜跨模型基线尝试状态

- Task ID：JITAJI-WRITING-001
- 日期：2026-12-07
- 对应基准：BENCH-01《四个名字》
- 性质：跨模型对照执行记录

## GPT-6.2基线
VERIFIED：当前ChatGPT会话模型标识为GPT-6.2；已生成单次中文短片改编稿并归档于：
tasks/JITAJI-WRITING-001/notes/2026-12-07-BENCH-01-baseline-draft.md
状态：OBSERVED_ONCE。未使用本项目Skill，未经过自我修订、盲评或专家评审。
UNVERIFIED：temperature、seed、精确token预算、生成费用及可重复性参数未暴露。

## Codex第二模型尝试
VERIFIED：
- Mac Remote设备：f77cc52e-76bf-4cff-8ffa-b9a7bb31d975。
- Codex CLI：0.167.0。
- 指定模型：gpt-6.1-terra。
- reasoning effort：high。
- sandbox：read-only；approval：never。
- 已向Codex提交与BENCH-01相同任务要求及原作事实输入。
- Codex成功启动并报告session id：01a24ebd-19a5-71a2-a372-4912583c1b15。
- 运行中出现SessionStart hook失败，随后连续出现网络重连错误ERROR: Reconnecting... 2/5至5/5。
- 105.31秒后以SIGTERM终止；没有收到任何作品输出。
- 该尝试未生成可评价文本，不构成有效模型比较。
- sandbox为read-only；未对本地项目文件做任何修改。

状态：BLOCKED / NO OUTPUT。不得将Codex尝试表述为完成第二模型基线。

## Antigravity
BLOCKED：本聊天没有可直接派发Antigravity Agent消息的接口；尚未取得其独立创作输出。应用运行状态不等于任务已派发。

## 当前对照结论
目前只有GPT-6.2一份单次基线作品。尚不能判断GPT-6.2优于或劣于gpt-6.1-terra，也不能据此判断Skill增益。
后续需要在相同固定输入、可比预算及可记录调用条件下，取得至少一份有效第二模型输出，并由不知道来源的专业评审进行匿名比较。当前评审阈值未冻结，禁止事后调阈值以迎合结果。

## 返回主线
1. 保留GPT-6.2单次基线及其输入，不作覆盖。
2. 恢复Codex模型调用可用性后，以同一固定输入重新执行；先排除SessionStart hook和网络问题，再开展写作输出，不修改其他Task设置。
3. Antigravity独立挑战仍需在其专属会话中派发。
4. 获得可比输出后再做盲评、缺陷归因及定向重写实验。
