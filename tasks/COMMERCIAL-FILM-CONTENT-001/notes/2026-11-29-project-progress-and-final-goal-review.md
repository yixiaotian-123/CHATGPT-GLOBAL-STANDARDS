# 项目最终目标与当前进度复盘｜2026-11-29

- Task ID：COMMERCIAL-FILM-CONTENT-001
- 所属Project：商业产品短剧创作方法研究与实战
- 任务名称：商业短片内容框架、商业目标、故事策划与文案创作
- 本轮依据：GitHub main 当前治理文件、Task README、R27/Stage32、2026-11-29两份P5增量note；当前Project附件02/03/04/07/08、V1.1 RTF、历史对话PDF及V1.0 XLSX。
- GitHub main HEAD：16083b58916337dd8450895faa37074b3cc9d2c8
- 状态：PROJECT_GOAL_RECONFIRMED / TASK_BOUNDARY_RECONFIRMED / R0_2_1_CANDIDATE_NOT_FROZEN / R2_CANDIDATE_STATIC_VALIDATED_NOT_RUNTIME_VALIDATED / REFERENCE_PULL_PARTIAL / P1_CONTINUOUS_NOT_PASSED / P5_PARTIAL / P3_P4_P6_PENDING / P7_CROSS_CATEGORY_TEST_PAUSED / MAC_MIRROR_CURRENT_HEAD_UNVERIFIED / PROJECT_SOURCES_FULL_SET_NOT_REFRESHED

## 1. 最终目标

### 项目级最终目标
以真实优秀商业短片为样本，逆向研究商业目标、受众、内容策略、故事文案、人物表演、产品植入、场景道具、摄影构图、灯光、声音、剪辑与AI/实拍执行，识别底层可迁移机制；再通过不同品类的真实创作、导演交接、拍摄/AI生成、成片验收与商业数据复盘，建立可执行、可复用、可复盘的商业短片创作能力。

最终不是固定文案公式、提示词集合或单一参考片复刻，而是：给定新的品牌、产品、受众与商业目标，能够重新发现原创表达，形成可制作内容，并以真实结果验证其质量。

### 当前Task的职责
COMMERCIAL-FILM-CONTENT-001负责前端内容策划：第一商业目标、受众情境与洞察、产品/品牌价值和Claim/Proof、内容引擎、创意概念、故事/论证/体验结构、人物关系与行动、对白/旁白/字幕、节奏、AV Script、产品商业整合和CONTENT_PACKAGE导演交接。

不负责新项目逐镜头摄影灯光技术参数、AI图像/视频Prompt、模型适配、最终镜面/动作/视觉连续性合同及实际拍摄/生成技术验收；这些由独立COMMERCIAL-FILM-METHOD-001和AIFILM专业能力接口承担。不得合并Task。

## 2. 已形成的核心方法资产

- R0.2.1《商业短片内容创作方法基线》：用户于2026-11-25批准P01—P07七项最小修订并已实施。状态仍为CANDIDATE / NOT_FROZEN / NOT_CROSS_CATEGORY_VALIDATED。
- R0.2.1核心链：商业Brief → 受众情境与洞察 → 产品真实价值/证据 → 内容引擎选择 → 创意概念 → 故事/论证/体验结构 → 完整文案 → AV Script → 导演交接 → 实际成片验收 → 商业数据复盘。
- 方法不强制所有商业短片都使用人物故事；人物/关系、事件/发现、过程/工艺、产品演示/体验、实验/证据可作为常见内容驱动方式；观点/决策论证和感官/审美/意象体验也可独立成立。
- 产品价值按任务选择功能/性能、体验/感官、审美/设计、身份/文化、关系/礼赠、服务/信任等路径；产品进入不等于产品证明，主观人物评价不替代客观证据。
- 八段候选结构“开场钩子→人物情境→冲突/需求→情绪转折→产品自然进入→价值证明→情感回报→品牌收束”仅作人物故事型检查表，不是通用公式，不冻结顺序、比例或时长。
- 内容—导演交接标准R0.2.1为候选标准；完整导演交接与实际联合验收尚未完成。

## 3. Skill建设状态

- 正式V0.1保留，未覆盖。
- V0.2.0 Candidate R1、R2独立保留。
- Candidate R2位于legacy branch feat/commercial-film-method-handoff-2026-11-25 的 tasks/COMMERCIAL-FILM-CONTENT-001/artifacts/skill-v0.2.0-candidate-r2/，共18个文件（SKILL.md、agents/openai.yaml、16个references）。
- R2静态检查与OpenAI Skill元数据规范检查：PASSED。
- R2实际Runtime触发、独立未污染能力测试、真实导演交接及真实拍摄/生成效果：NOT_VALIDATED。
- R2未安装、未启用；不得替换V0.1。
- legacy branch与main已分叉，禁止直接merge/rebase/force-push；保留历史资料和R2候选。

## 4. 参考样片研究进度

### 原始资料和已完成的观察
- 参考视频历史记录参数：约104.42秒、720×1280、24fps、9:16；原片SHA-256曾与Mac原片核对一致（见R27/Stage32）。
- 用户V1.0工作簿已在本轮容器实际读取：7个工作表，逐镜头表整理36个主要镜头段，另有人物与造型、场景道具、摄影灯光、产品植入、拍摄前清单；时间码明确为近似，仍需逐帧复核。
- 历史复核报告把样片初步组织为7个Sequence/叙事段落，并完成画面/字幕层面的阶段性分析。
- Qwen3-VL 4B曾完成209帧、2fps、27批图像序列观察；Whisper有31段中文时间码转写。两者不等于原生视频连续观看或人工听审。
- 参考片视觉/字幕拉片报告明确为PARTIAL，不得称完整视听拉片完成。

### P0—P7质量门
- P0来源/原片身份与基本元数据：历史SHA/媒体参数有记录，SOURCE_IDENTITY_VERIFIED。
- P1完整连续观看：NOT PASSED。209帧抽样不能代替从头到尾观看。
- P2 Sequence/Scene地图：已有7段Sequence初步成果；当前未找到独立完整验收记录，保守标记为部分完成/待核验。
- P3逐Shot精确切点与镜头边界：PENDING；36段时间码为近似，尚未逐帧确认。
- P4重点镜头深挖：PENDING；需研究产品出入/挤膏/点涂、镜面、帘子观察、时间跳跃、Hero Shot及关键表演反应。
- P5完整声音拉片：PARTIAL。
- P6机制综合、适用条件、反例与迁移边界：PENDING。
- P7跨品类迁移验证：PAUSED，等待用户重新明确授权。

## 5. P5当前进度（截至2026-11-29）

- A/B/C/D四段WAV已在当前会话读取，PCM 16-bit、44.1kHz、stereo，总长约55.142秒；FFmpeg EBU R128复核与Stage32既有测量一致。
- Integrated loudness：A -13.1 LUFS、B -15.2 LUFS、C -16.3 LUFS、D -13.0 LUFS。
- 已核实波形/频谱/响度/峰值/声道统计；这些不能识别具体BGM、乐器、环境声、SFX、人物语气、混响或声像移动。
- 用户确认四段曾通过当前语音对话麦克风播放电脑扬声器音频；本轮可见的是语音转写文字，不是可回放的原始麦克风音轨。
- 转写与既有对白主表存在A段开场首词、B段句首、省略词、D段重复“老板”及“来了/来啦”等差异，已登记但不覆盖用户对白主表。
- MANUAL_AUDIO_LISTEN仍PENDING；P5仍PARTIAL。不得因用户确认麦克风播放就声称已辨识所有声源。下一步不再要求重复上传相同WAV；需寻找可取得/回放原始音频的受支持路径。

## 6. 真实案例与暂停决定

- 《十分钟后再走》曾做过一次只读剧本/视频诊断，结论为MANUAL RUBRIC APPLICATION / OBSERVED_ONCE，不是Candidate Skill Runtime测试，也不是跨品类能力证明。
- 历史上曾尝试转向紫梅山青梅酒产品测试，用户明确纠正：当前主线应先完成样片方法研究，不要过早进入产品创作；之后新产品、新SKU和跨品类创意测试均保持PAUSED，未经用户重新明确授权不得启动。
- 不得把“暂停新品测试”理解为禁止研究产品真实特点、材质、工艺或卖点；原则是按具体品类与真实证据判断哪些内容重要，既不强行排除，也不凭空添加。

## 7. 当前项目治理与同步状态

- Task已于2026-11-27正式REGISTERED于GitHub main，Task ID沿用COMMERCIAL-FILM-CONTENT-001。
- 当前main HEAD为16083b58916337dd8450895faa37074b3cc9d2c8；本轮前后两份P5增量note均已新增、回读并核验Task ID、正文结构、Commit与Blob SHA。
- R27/Stage32的HQ curated root index refresh有独立验收note，状态HQ_CURATED_INDEX_REFRESH_VERIFIED；但本轮未检查Mac AUTO-MIRROR是否已拾取2026-11-29新增提交，当前Mac镜像状态不得报告为已同步。
- Task README正文仍有一处旧句称HQ root indexes待R27刷新，与PROJECT_REGISTRY、CHANGELOG及独立HQ验收note的已刷新状态冲突；以后应在单独受控修订中清理过期描述，不覆盖历史。
- 当前Project附件02/03/04/07/08、V1.1 RTF、历史对话PDF和V1.0 XLSX本轮可读取；这不等于本轮核验了Project Sources完整清单。权威记录仍标注原25-source集合未更新/未完成完整部署验收。
- Project Instructions在当前聊天中可见；GitHub注册表对该Project独立设置回读/新聊天验收仍标记UNVERIFIED。

## 8. 独立判断与下一阶段优先级

当前不是“已经具备跨品类创作能力”的阶段，而是“方法候选和Skill候选已形成，参考样片完整性门槛尚未通过”的阶段。最大的缺口不是再增加理论文档，而是完成参考片证据闭环，并把候选方法在干净Runtime与真实制作中验证。

优先顺序：
1. 完成P1原生视频从头到尾连续观看，建立可核验的全片结构与信息/情绪变化记录；未通过前不得声称完整拉片。
2. 完成P3精确Shot边界与逐镜头复核；完成P4重点镜头深挖。
3. 解决P5原始音频可辨识输入问题，完成对白/音乐/环境声/拟音/设计音效/空间/混音/声画关系听审。
4. 完成P6机制综合：每项机制包含原片证据、导演选择推断、有效性解释、适用条件、反例/失败边界、可迁移机制及不可迁移表达。
5. 在研究门槛完成后，审查R2最小必要修订并开展未污染的Skill Runtime验收；先测试能力，不自动安装/启用或替换V0.1。
6. 只有用户重新授权后才启动P7跨品类测试；先完成内容策划与AV Script，再交独立导演Task执行真实拍摄/生成，分别验收内容、导演技术、联合成片及商业数据。

## 9. 保护

保留R0.1、R0.2、R0.2.1、V0.1、R1、R2、所有历史Stage/快照、原始视频、V1.0工作簿、关键帧、Qwen/Whisper、A/B/C/D WAV、旧案例和紫梅山历史资料。不得覆盖、删除或合并其他Task、legacy branch、Project Sources或TaskHubMirror未提交数据；未经授权不安装/启用R2，不开展新品/跨品类测试。
