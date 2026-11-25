# Stage10-4｜Seedance 2.5 目标模型确认与生成验证入口

- Task ID：COMMERCIAL-FILM-METHOD-001
- Project：商业短片创作方法研究与实战
- Benchmark：BENCH-REFERENCE-AD-001
- 日期：2026-11-25 20:11 +08:00
- 状态：MODEL_SELECTED_BY_USER / ADAPTATION_PENDING / NOT_GENERATED / NOT_FROZEN
- 前序阶段：Stage10-3 / S04 R0.6 36镜头平台无关Prompt母稿

## 一、本轮已确认决策

用户在当前对话中明确选择 **Seedance 2.5** 作为下一阶段目标视频生成模型。

证据状态：
- 用户选择“Seedance 2.5”：VERIFIED（当前对话中的明确用户决策）。
- 用户账号/平台界面是否可实际选择该具体版本、当前入口名称、功能参数和使用限制：UNVERIFIED，尚未独立核验。
- Seedance 2.5的官方能力、提示词规范、参考图/参考视频输入、时长、比例、分辨率、声音和运镜支持：尚未依据当前官方资料核验，不得提前写成事实。

## 二、沿用的已完成基线

- S04 R0.6：36/36静态图片/关键帧Prompt、36/36视频Prompt、36/36逐镜验收标准，共72条平台无关母稿。
- 本地Prompt母稿：
  `01_参考片逆向研究/BENCH-REFERENCE-AD-001/S04_R0.2_整合设计/S04_R0.6_36镜头平台无关图片与视频Prompt母稿_R0.1.md`
- 实际本地SHA-256：`5a800384ede880234ce4eb7226eeaab630593c8cc64a2939d34dc0f8800e0aae`
- 本轮重跑校验器：11项PASS，包括36镜头唯一、36图像Prompt、36视频Prompt、36验收标准、镜面持有人纠错、S28反射几何未知、S36锁机、AssetVersion门槛、音频门槛、无伪造模型语法、无灯光缺项回退。

## 三、元数据核对说明

本地历史文件 `STAGE_RECORD_STAGE10_3_S04_R0.6_PROMPT_MASTER_2026-11-25.md` 内记录的R0.6 SHA-256为 `1ad052848893661b9b53e4d2b00c49a55349d969ae617e6bb5e5852a0076ca3f`，与当前实际母稿文件SHA不一致。

当前实际母稿经Mac现场重新计算为 `5a800384ede880234ce4eb7226eeaab630593c8cc64a2939d34dc0f8800e0aae`；GitHub上的Stage10-3记录亦记录此正确值。保留原Stage10-3本地文件，不覆盖历史；以本Stage10-4及GitHub Stage10-3记录作为SHA核对补充依据。

## 四、尚未完成

- 未进行Seedance 2.5专属Prompt适配。
- 未生成任何图片或视频。
- 未进行人物、服装、镜面、动作、光影、产品、镜头连续性和成片质量的视觉验收。
- 正式视觉AssetVersion仍为0；真实产品身份、高清产品图及第三方上传授权未核验。
- 音轨人工听审、说话人/口型/音乐/音效核验未完成。

## 五、下一阶段执行顺序

1. 先读取并核验Seedance 2.5当前官方产品说明及用户实际可用界面，确认具体模型入口、生成模式、参考素材输入方式、时长/比例/分辨率限制、声音与镜头控制能力；不得依据其他Seedance版本推断。
2. 基于已确认能力，制定R0.6到Seedance 2.5的最小适配规则；保留平台无关母稿，不覆盖R0.6。
3. 选取少量高风险镜头进行静帧/关键帧测试，再进行短视频测试。候选优先包括S14（矩形镜）、S26–S30（方形手持镜与人物关系）、S17/S19（手部/器物动作）、S35（人物发丝与微表演）。S36真实产品镜头须等待正式AssetVersion与产品素材/授权门槛满足。
4. 对真实生成结果逐项验收，记录模型实际参数、Prompt版本、输入资产版本、结果、缺陷、定向修复和复测证据。
5. 只有实际生成结果通过验收后，才能标记视觉质量通过；Prompt文本检查不能替代生成质量验收。

## 六、任务边界与保护

- 当前Task负责参考片逆向、导演/制作方法、视觉执行、模型适配与真实生成验收。
- COMMERCIAL-FILM-CONTENT-001独立负责商业目标、受众、故事和文案，不合并其资料与交接。
- AIFILM专业Skill体系保持独立，仅作为专业能力接口。
- 不修改/覆盖R0.1–R0.6历史候选，不删除原片、V1.2-R1工作簿、帧证据、镜面专项报告或未提交成果。
- 不上传真实产品图至外部模型，除非产品身份与第三方上传/传播授权已核验。
- 当前Task ID在项目指令和任务归档中沿用；但main分支权威注册表中尚未发现该Task条目，正式登记状态仍需单独核实，不在本记录中擅自更改注册表。

## 证据状态

- VERIFIED：当前对话中用户确认Seedance 2.5；本地母稿SHA；校验器11项PASS；GitHub Stage10-3记录的母稿SHA。
- UNVERIFIED：Seedance 2.5实际账号可用性及官方参数；真实产品AssetVersion/授权；音轨人工听审；真实生成效果。
- PROPOSED：小批高风险镜头测试与适配顺序。


## GitHub stage metadata
This record was verified and supplemented by handoff R08. User-selected target model: Seedance 2.5. Model-specific adaptation and actual generation remain pending.
