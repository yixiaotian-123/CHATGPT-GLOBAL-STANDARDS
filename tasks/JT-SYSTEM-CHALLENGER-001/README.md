# JT-SYSTEM-CHALLENGER-001｜匠心Talk AI内容生产系统·挑战者版

- **所属ChatGPT Project**：匠心Talk｜AI内容生产系统·挑战者版（B）
- **Task ID**：JT-SYSTEM-CHALLENGER-001
- **任务名称**：匠心Talk AI内容生产系统·挑战者版
- **Task Hub**：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（PUBLIC，仅登记与非敏感交接）
- **专业方法来源仓库**：yixiaotian-123/jiangxintalk-grok-knowledge（PRIVATE）
- **状态**：ACTIVE / PRODUCT_C_REQ_V0_2_R2_NARRATION_REQUIREMENT_USER_CONFIRMED / PRODUCT_C_KNOWLEDGE_AUDIT_V0.1_READBACK_VERIFIED / PRODUCT_C_KB_SCOPE_USER_CONFIRMED / ACCOUNT_TRAFFIC_VIDEO_EXCLUDED / KNOWLEDGE_REMEDIATION_PROPOSED / NOT_DEPLOYED / CODEX_SKILL_LOCAL_BUILD_V0.1 / CODEX_DISCOVERY_AND_READONLY_SMOKE_TEST_PASS / CODEX_USER_GLOBAL_INSTALL_PASS / CROSS_DIRECTORY_DISCOVERY_AND_READONLY_SMOKE_TEST_PASS / TASK_HANDOFF_AND_LOCAL_ASSET_PREFLIGHT_PASS / FULL_WORKFLOW_NOT_VALIDATED / EFFICIENCY_REVIEW_REQUIRED / NOT_COMMITTED / AB_TEST_NOT_RUN

## 1. 任务目标

在不修改现有A系统的前提下，独立建设一套与A系统业务范围对等的B挑战者系统。B系统必须能接收任意嘉宾资料，识别嘉宾任务和制作阶段，调用专业方法完成十阶段内容生产，并在相同输入、相同交付要求下与A系统独立运行和盲评比较。

最终比较作品质量、事实纪律、产品差异、导演可执行性、返工风险和生产效率；不是比较文档数量或Skill数量。

## 2. 系统边界

- **A系统**：匠心Talk原有Bot/专业生产体系，保持原样；不得修改其Project Instructions、Sources、Bot、Routine、权限、原始资料和历史冻结规范。
- **B系统**：本Task独立建设；使用一个Master总控协调M1–M6六个专业能力模块，不把单一GPT多视角包装成六个独立Bot/模型。
- 雷旭`JT-GUEST-LX-001`是正在执行的独立嘉宾内容生产任务，不自动视为正式A/B挑战样本。
- 不得把A系统对同一嘉宾的生成结果作为B系统原始输入。

## 3. 当前系统架构与运行目标

- 一个Master Skill：统一入口、Task识别、十阶段识别、M1–M6路由、来源状态和质量门禁。
- 六个专业模块：M1嘉宾洞察与事实研究；M2采访策划与现场采集；M3拍后素材解析与内容地图；M4故事总编与产品策划；M5编剧导演与视觉制作；M6剪辑交付、质量总编与持续学习。
- 嘉宾十阶段：确定嘉宾、初访、深入研究、采访策划、拍摄筹备、正式采访拍摄、拍后复盘、编剧剪辑、审片验收、复盘沉淀。
- 通用三类产品：人物故事向深度专访、商业思想向深度专访、个人高端名片片；各自独立Brief和验收。
- **当前专业知识库建设范围**：仅限Product C个人高端视频/个人高端名片片；账号流量视频明确排除，未来另行建立独立知识库。此范围限定当前知识库工作，不改变挑战者系统整体架构。
- 账号流量短视频等嘉宾定制交付另行独立立项，不强行套入A/B/C产品定义。

## 4. 已有建设基础

- 挑战者系统V0.2建设包及六模块、数据合同、产品方法、运行手册、视觉规程、采访补充和迁移矩阵。
- P1人物故事、采访、三类产品、个人高端名片和持续学习方法来源。
- Gemini完整知识包V1.0作为PROPOSED导航资料，原始来源优先。
- 当前Project Sources中的00 V0.2-R1和02 V0.2-R1作为审查候选，保留原V0.2，不自动冻结。
- 专业方法来源仓库基线分支：`feat/jt-system-challenger-001-bootstrap-2026-12-01`；基线Commit：`5b604ce347e718a2171eff0cb242270e220f45e4`。

## 5. Codex Skill工程化阶段

本地建立单一Master Skill `jiangxintalk-master`，包含P0/P1参考资料、Project Instructions副本、来源状态索引、Manifest和静态校验脚本。Codex CLI 0.167.0已实际发现并加载该Skill，完成一次只读启动自检，正确识别M1–M6、十阶段、产品A/B/C与采访问题层A/B/C，并遵守事实和能力边界。

当前验证边界：
- CODEX_DISCOVERY_AND_READONLY_SMOKE_TEST_PASS；
- CODEX_USER_GLOBAL_INSTALL_PASS：完整Skill已安装至用户级`~/.agents/skills/jiangxintalk-master`；
- CROSS_DIRECTORY_DISCOVERY_AND_READONLY_SMOKE_TEST_PASS：Codex在另一个无项目级同名Skill的工程目录实际读取用户级Skill，exit code 0；
- FULL_WORKFLOW_NOT_VALIDATED；
- NOT_COMMITTED；
- Gemini CLI/Google AI Studio适配未完成；
- A/B正式挑战未开始。

本地工作分支：`feat/jt-system-challenger-codex-skill-v0.1-2026-12-03`。本地新文件未提交，不得清理或覆盖。

## 6. 最新记录

- 验证记录01：`notes/2026-12-03_01_codex_skill_discovery_smoke_test_v0_1.md`，记录项目级Skill发现与只读自检。
- 验证记录02：`notes/2026-12-03_02_user_global_install_and_cross_directory_smoke_test_v0_1.md`，记录用户级安装、28/28 Manifest SHA-256校验和跨目录实际发现。
- 最新验证记录03：`notes/2026-12-03_03_guest_task_handoff_readonly_integration_smoke_test_v0_1.md`，记录雷旭Task的只读接管、GitHub Task Hub读取、本地素材预检和效率问题。
- 最新Product C通用创作需求V0.2：`notes/2026-12-04_04_product_c_personal_profile_requirements_v0_2.md`；记录3–4分钟弹性时长、嘉宾本人第一人称后期旁白、真实故事戏剧化改编、AI历史场景重构、观看体验与传播效果要求；属于B系统，不修改A系统方法。
- 最新Product C通用创作需求V0.2-R1审查修订：`notes/2026-12-04_05_product_c_personal_profile_requirements_v0_2_r1_audit.md`；修正3–4分钟非硬性时长、嘉宾本人后期旁白必要条件、R/E/G/D分类一致性，并补充SOURCE_REPORTED个人回忆的AI重构证据边界；B系统Project Instructions与Master Skill仍保留旧2–3分钟规则，待用户确认R1后受控同步；Project Sources未部署。
- 当前Product C通用创作需求最新修订V0.2-R2：[`specs/JT-PRODUCT-C-REQ-001_V0.2-R2_旁白语言要求补充稿.md`](specs/JT-PRODUCT-C-REQ-001_V0.2-R2_旁白语言要求补充稿.md)；用户已确认新增6.2旁白语言要求，原件完整归档，文档自身状态DRAFT / REVIEW_REQUIRED / NOT_FROZEN；后续旁白创作按用户确认的新要求执行，不宣称整版正式冻结或已部署。Commit `908fe77bbb7858476ce8f045be3e605300cd2b7c`；Blob `612a5ddabc1aa14646d1dcd49ce8116ecae1f4c8`。
- Product C专业知识与创作能力审计V0.1：`notes/2026-12-04_08_product_c_knowledge_capability_audit_v0_1.md`；已完成核心来源读取、六项能力差距矩阵、版本冲突识别及K1–K6专项知识层建议。结论：已有知识资产但未形成稳定创作能力链；优先补K1内容核心点提取，其次K2人物定位与K3故事结构。状态AUDIT_COMPLETE / SOURCE_READ_VERIFIED / KNOWLEDGE_REMEDIATION_PROPOSED / NOT_DEPLOYED / NOT_REAL_GUEST_VALIDATED。Commit `6fc9492a80b8ea8df7843275dadfd4940f1b048c`；Blob `45404bf98dab73081572a3dfef30bee055852e09`。本轮未修改Project Instructions、Master Skill、Project Sources、A系统或嘉宾专属资料。
- Product C知识库范围确认V0.1：`notes/2026-12-04_09_product_c_knowledge_base_scope_decision_v0_1.md`；用户已确认当前只建设个人高端视频/个人高端名片片专业知识库，账号流量视频不纳入，未来另行独立建设。K1收窄为《个人高端视频人物资料与采访内容核心点提取方法》。状态SCOPE_USER_CONFIRMED / PRODUCT_C_ONLY / ACCOUNT_TRAFFIC_VIDEO_EXCLUDED / SEPARATE_FUTURE_KB / NOT_DEPLOYED。Commit `126c7c9ad4934805eb52cf353cb019772f11ae2a`；Blob `a64351e6e698e4a904979fd52946e8ecd2739085`。
- K1个人高端视频人物资料与采访内容核心点提取方法V0.1：完整方法文件已写入PRIVATE专业知识仓库的独立B Task目录：`02_专业方法/JT-SYSTEM-CHALLENGER-001/JT-PRODUCT-C-K1-001_V0.1_个人高端视频人物资料与采访内容核心点提取方法.md`。状态DRAFT / PROPOSED / REVIEW_REQUIRED / NOT_FROZEN / NOT_DEPLOYED / NOT_REAL_GUEST_VALIDATED。Commit `5d705b5c867b18e2989177be3bc436390e5c05ea`；Blob `f26c9b0298ee17a8f41f51b2dff3227908e5588f`。已回读完全一致。方法仅服务Product C个人高端视频，不含账号流量视频；不修改A系统原始文件。PUBLIC Task Hub创建记录：`notes/2026-12-04_10_k1_personal_high_end_video_content_extraction_method_v0_1_created.md`。
- 历史Product C通用需求基线V0.2-R1（曾获用户确认）：`specs/JT-PRODUCT-C-REQ-001_V0.2-R1_USER_CONFIRMED.md`；保留历史依据，退出当前版本入口，不覆盖、不删除；已确认规则继续有效，旁白语言采用R2新增要求。
- Product C V0.2-R1用户确认记录：`notes/2026-12-04_06_product_c_personal_profile_requirements_v0_2_r1_user_confirmed.md`。B系统Project Instructions与Master Skill仍保留旧2–3分钟规则，本轮未修改；当前雷旭任务按已确认基线及R2新增语言要求执行。Project Sources未部署。
- 跨目录运行模型按运行头记录为`gpt-6.1-terra`，Sandbox为read-only，exit code 0；Runtime约139.19秒、22,842 Tokens。
- 雷旭Task只读接管测试：GitHub指定文件读取成功、本地README与M3状态记录读取成功、Task ID/阶段/限制识别正确，exit code 0；Runtime约177.03秒、57,861 Tokens。该测试未执行内容生产。
- 两次运行均出现SessionStart Hook失败、模型连接重试及WebSockets回退HTTPS；功能通过，但启动稳定性、时延和Token开销需要优先优化。
- 本Task Hub仅保存非敏感治理与状态信息；专业来源文件和Skill完整包留在PRIVATE来源仓库/本地工作区。

## 7. 下一步

1. 对Master Skill增加最小读取策略，避免通配读取所有历史M3文件；只读当前Task README、最新HANDOFF、一个最新相关阶段记录和必要素材清单。
2. 用同一只读接管任务复测Token与时延，确认效率优化效果。
3. 完成已采访嘉宾M3→M4→M5→M6端到端生产测试。
4. 使用一份未被A/B输出污染的新嘉宾原始资料验证M1→M6完整生产。
5. 适配Gemini CLI与Google AI Studio，核心知识和质量标准保持一致。
6. 冻结同输入A/B挑战测试包，分别运行并盲评；只将经真实任务验证的改进升级为正式专业方法。
7. 用户审阅K1《个人高端视频人物资料与采访内容核心点提取方法V0.1》；获确认后，将其添加到B挑战者Project Sources并回读核验，再以真实Product C嘉宾任务验证内容提取质量。账号流量视频知识库未来另行立项；嘉宾专属资料继续留在原Task，不复制进通用知识库。
