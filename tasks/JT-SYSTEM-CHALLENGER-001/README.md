# JT-SYSTEM-CHALLENGER-001｜匠心Talk AI内容生产系统·挑战者版

- **所属ChatGPT Project**：匠心Talk｜AI内容生产系统·挑战者版（B）
- **Task ID**：JT-SYSTEM-CHALLENGER-001
- **任务名称**：匠心Talk AI内容生产系统·挑战者版
- **Task Hub**：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（PUBLIC，仅登记与非敏感交接）
- **专业方法来源仓库**：yixiaotian-123/jiangxintalk-grok-knowledge（PRIVATE）
- **状态**：ACTIVE / CODEX_SKILL_LOCAL_BUILD_V0.1 / CODEX_DISCOVERY_AND_READONLY_SMOKE_TEST_PASS / CODEX_USER_GLOBAL_INSTALL_PASS / CROSS_DIRECTORY_DISCOVERY_AND_READONLY_SMOKE_TEST_PASS / TASK_HANDOFF_AND_LOCAL_ASSET_PREFLIGHT_PASS / FULL_WORKFLOW_NOT_VALIDATED / EFFICIENCY_REVIEW_REQUIRED / NOT_COMMITTED / AB_TEST_NOT_RUN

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


## 8. 2026-12-03｜产品C电影化人物肖像模式根因审查与知识库升级

- 根因审查与增量升级记录：[2026-12-03_04_personal_profile_film_mode_root_cause_and_kb_upgrade_v0_1.md](notes/2026-12-03_04_personal_profile_film_mode_root_cause_and_kb_upgrade_v0_1.md)
- Project Instructions候选与部署边界：[2026-12-03_05_project_instructions_film_mode_route_candidate_and_deployment_status.md](notes/2026-12-03_05_project_instructions_film_mode_route_candidate_and_deployment_status.md)
- 最终回读与部署状态：[2026-12-03_06_film_mode_candidate_final_readback_status_v0_1.md](notes/2026-12-03_06_film_mode_candidate_final_readback_status_v0_1.md)
- Project Sources索引P0版本对齐：[2026-12-03_07_project_sources_index_p0_alignment_readback_v0_1.md](notes/2026-12-03_07_project_sources_index_p0_alignment_readback_v0_1.md)
- Task Hub归档分支：`feat/jt-system-challenger-film-mode-2026-12-03`（未合并main）
- 状态：`ROOT_CAUSE_AUDIT_VERIFIED / C-F_METHOD_CANDIDATE_CREATED / NOT_FROZEN / PROJECT_SOURCES_NOT_DEPLOYED / RUNTIME_NOT_VALIDATED`
- PRIVATE专业方法仓库分支：`feat/jt-system-challenger-film-mode-2026-12-03`
- PRIVATE最新写入Commit：`41fe810b9969dc9e658ddcbc99bc09e314f363e6`
- 新增方法：`JT-C-PERSONAL-FILM-001`，定义产品C的C-F电影化人物肖像模式；保留C-V事业价值型名片模式。
- 新增Project Instructions候选：`06_ProjectInstructions_挑战者独立项目_V0.2_电影化个人名片路由候选.md`；Blob SHA `604ccdc7a94058e13b403b59cd735e5947277b79`；尚未保存到Project设置。
- 本轮只在B系统专业方法仓库新增候选文件；A系统保持不变。
- B Project Sources、Project Instructions和Codex本地Skill均未更新；真实M4/M5端到端运行及成片验证未完成。


## 9. 2026-12-03｜产品C事业主线与商业信任修订

- 本轮修订记录：[2026-12-03_08_product_c_business_mainline_trust_revision_v0_2.md](notes/2026-12-03_08_product_c_business_mainline_trust_revision_v0_2.md)
- 状态：`PRODUCT_C_RULES_REVISED / PRIVATE_GITHUB_READBACK_VERIFIED / NOT_FROZEN / PROJECT_SOURCES_NOT_DEPLOYED / PROJECT_INSTRUCTIONS_NOT_SAVED / RUNTIME_NOT_VALIDATED`
- PRIVATE专业方法仓库分支：`feat/jt-system-challenger-film-mode-2026-12-03`，相对B建设基线ahead 24 / behind 0。
- 新专项方法：`JT-C-PERSONAL-TRUST-001`，文件`13_个人高端名片片事业主线与商业信任创作方法_V0.2_修订候选.md`。
- 核心纠偏：撤回C-F/C-V双模式；产品C统一以事业主线、专业供给、个人/组织能力、做事方式、观点与价值观建立信任；人生经历仅作辅助证明；电影化为表达手段。
- 账号权威`PROJECT_REGISTRY.md`显示个人高端名片片V1.0所属Task为`JT-METHOD-PRODUCT-001`；V1.0状态`READY_FOR_REVIEW / NOT_FROZEN`。
- A系统原始方法与Project配置未修改；旧候选文件保留。
- B Project Instructions V0.3、Project Sources R4尚未部署；Codex本地Skill未更新；当前嘉宾脚本重构未开始。
