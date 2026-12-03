# JT-SYSTEM-CHALLENGER-001｜真实嘉宾Task接管与本地资料预检只读集成测试 V0.1

- Task ID：JT-SYSTEM-CHALLENGER-001
- 测试嘉宾Task：JT-GUEST-LX-001（雷旭）
- 日期：2026-12-03
- 测试性质：用户级全局Skill安装后的真实任务只读集成冒烟测试；不是内容生产，不是A/B挑战
- 状态：`GLOBAL_SKILL_DISCOVERY_PASS / TASK_HUB_READ_PASS / LOCAL_ASSET_PREFLIGHT_PASS / TASK_ID_AND_STAGE_RECOGNITION_PASS / READONLY_EXIT_0 / FULL_WORKFLOW_NOT_VALIDATED / EFFICIENCY_REVIEW_REQUIRED`

## 1. 测试范围

在雷旭本地校听工作区启动Codex，显式调用用户级全局Skill `$jiangxintalk-master`，只读检查：
1. GitHub main上的Task README；
2. 用户指定的最新聊天交接记录；
3. 最新M3职业经历与P1 ASR复核记录；
4. 本地当前Task工作区README、M3状态记录和文件清单。

明确禁止：生成新内容、重做已完成研究、读取其他嘉宾/A系统输出、修改文件或写回Task资料。

## 2. 运行环境与结果

- Codex CLI：`0.167.0`
- 模型：`gpt-6.1-terra`（按运行头记录）
- Sandbox：`read-only`
- Approval：`never`
- Session ID：`01a23bc2-125a-73c0-8304-4691f7b3dec8`
- 结果：`exit code 0`
- Runtime：约177.03秒
- Tokens used：57,861

Codex实际发现并读取用户级全局Skill；GitHub MCP对指定的Task README、当前聊天交接和M3复核记录发起并完成读取；本地目录文件清单、README V0.6及M3更正记录成功读取。

## 3. 识别正确的内容

Codex正确识别：
- 嘉宾Task沿用`JT-GUEST-LX-001`，原登记Project与当前B执行Project不同，不得新建Task或切换A系统；
- 正式采访已经完成，当前为拍后内容开发阶段；
- 交付目标是3–4条独立账号流量短视频与1条独立个人高端名片片；
- 已完成的DOCX全文文本读取、文本级内容地图、原始MP3完整性与SHA-256核验、ASR及部分人工核听不得重复；
- 当前M3仍为PARTIAL，ASR不等于完整人工听音，精确时间码未全部核准；
- 正式项目名称为“功夫古雕”，历史“功夫骨雕”记录不能作为当前名称；
- 旧故事卡V0.3已被否定，个人高端片V0.1只是初稿；
- 医疗和第三方客户案例继续HOLD，指定私人话题继续EXCLUDE；
- 不得安排补充采访或要求嘉宾补答；
- 本轮只读，不生成新方案、不修改任何文件。

## 4. 发现的输入缺口

本地校听工作区实际存在：
- 原始MP3；
- ASR初稿与JSON；
- 多段人工核听复核音频；
- P1争议词微片段及回填记录；
- README V0.6和M3相关状态记录。

本地该工作区目录清单未见《雷旭采访音频_时间码文稿.docx》。历史交接记录称该DOCX此前已全文读取，但本轮Codex没有在当前本地目录重新访问该原始DOCX。故本轮不能声称重新完成DOCX全文读取或音频核听。

外置盘在本轮实际挂载可读；历史记录中曾出现的未挂载状态不代表本轮现场状态。

## 5. 效率问题与原因线索

功能层面测试通过，但本次只读接管消耗约57,861 Tokens、177.03秒，明显不适合作为日常嘉宾启动开销。

本轮可观察到的原因线索：
- Skill完整入口被读取；
- 本地文件清单检查后，模型使用了 `cat README_校听工作区说明_V0.6.md M3*.md`，通配读取多个M3文件，而非只读最新且必要的状态文件；
- 多份历史M3记录存在旧名称、旧状态和后续更正关系，需要额外处理冲突；
- Codex启动Hook失败、模型连接重试及WebSockets回退HTTPS再次出现。

以上是本次运行观察，不代表已证明全部Token都由Skill文件本身造成。下一步应通过定向优化和对照测试确认原因。

## 6. 验收结论

- 用户级Skill发现：PASS
- Task Hub读取：PASS
- 本地文件清单与状态读取：PASS
- Task ID、Project边界和阶段识别：PASS
- 已完成工作防重复：PASS
- 事实/隐私/授权限制识别：PASS
- 本轮只读保护：PASS
- 完整M3→M4→M5→M6生产：NOT TESTED
- 新嘉宾M1→M6完整生产：NOT TESTED
- 运行效率：FAIL / NEEDS_OPTIMIZATION

## 7. 下一步

1. 对Master Skill增加明确的最小读取策略：禁止无差别通配读取历史M3文件；优先读取当前Task README、最新HANDOFF、一个最新相关阶段记录和当前素材清单。
2. 以同一只读接管任务复测Token与时延，确认优化效果。
3. 在用户提供或指定一份未被A/B结果污染的新嘉宾原始资料包后，开展M1→M6完整生产测试。
4. 完整流程通过后再适配Gemini CLI、Google AI Studio，并进入正式A/B挑战。

## 8. 保护

本轮未修改雷旭Task文件、A系统资料、原始音视频、Codex Skill、Git工作区或生产数据。该测试只作为B系统的独立集成验证记录，不将雷旭任务自动认定为A/B挑战样本。
