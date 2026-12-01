# 拉片质量控制与完整性验收｜R2

状态：GENERAL_METHOD / NOT_RUNTIME_VALIDATED

## 1. 来源质量门
- 原片来源、版本和权利边界明确；
- 原始视频/音频能实际读取；
- 用户表格、剧本、字幕和历史拆解均标注版本；
- 文件冲突、时间码差异和缺失附件有记录；
- 摘要、OCR、ASR不能替代原始来源。

## 2. 完整性门槛
- P0：来源盘点完成；
- P1：完整观看完成；
- P2：Sequence/Scene地图完成；
- P3：逐Shot清单完成；
- P4：重要镜头深挖完成；
- P5：完整声音听审完成；
- P6：机制综合与适用边界完成；
- P7：独立迁移验证（单独状态）。

P0—P6任一重要层级未完成时，不得标记FULL_PULL_VERIFIED。可标记PARTIAL_PULL_REVIEW并明确已完成等级、缺失来源和阻塞原因。

## 3. 事实与推断门
逐项检查：
- 原片可见/可听事实是否有时间码；
- 用户来源/历史表格是否标SOURCE_REPORTED；
- 导演动机、人物潜台词、观众心理是否标INFERRED；
- 复现方案是否标RECONSTRUCTION_PROPOSAL；
- 未知摄影参数、灯位、说话人、产品事实是否标UNKNOWN/UNVERIFIED；
- 是否存在把角色台词当真实用户评价或客观证明的情况。

## 4. 结构与时间码门
- Sequence、Scene、Shot是否混用；
- 时间码是精确帧、近似区间还是自动检测结果；
- 镜头边界是否由人工核验；
- 自动场景检测是否被误当成最终镜头表；
- 镜头时长统计是否被错误当作质量评分。

### 4.1 P3边界/转场验收门

- 先声明本次P3覆盖范围、Shot数量及连续性；N个连续Shot通常对应N-1条相邻边界记录。未覆盖的边界必须列出，不得用“逐镜头表已完成”掩盖缺口。
- 每条边界至少记录前后Shot、转场类型、时间/源帧区间、前一画面最后稳定帧、后一画面首次可见帧及稳定帧、精确切点或UNKNOWN、置信度、证据状态。
- HARD_CUT须有切点前后相邻源帧依据；DISSOLVE/FADE/WIPE/FOREGROUND_OCCLUSION须记录区间。遮挡导致精确切点不可见时，允许切点为UNKNOWN，但必须保留区间与原因。
- 摄影机运动、主体运动、焦点/曝光变化等镜内变化不得误记为剪辑边界。
- 源帧号须对应原始视频流；CFR按帧率换算，VFR记录PTS/timebase。自动场景检测只能定位候选，不能作为最终边界证据。
- 单次局部帧序列观察标OBSERVED_ONCE；只有声明范围内边界逐项回到原始素材复核、证据与时间/帧号可回读时，才可标P3_BOUNDARY_REVIEW_VERIFIED。未覆盖完整范围标P3_BOUNDARY_REVIEW_PARTIAL。
- 产品首次可见、首次可识别、首次使用和稳定Hero展示须分别记录；人物台词或剧情内反馈不得替代客观产品Proof。

## 5. 声音门
- 原声是否实际听审；
- ASR、字幕、剧本和人工听校是否分开；
- 说话人、语气、停顿、重叠和口型是否有证据；
- 环境声、拟音、音效、音乐、静默、声桥和混音是否检查；
- 未完成时是否明确降低完整性等级。

## 6. 机制门
- 机制是否关联具体证据；
- 是否说明前后协同；
- 是否说明观众/商业功能；
- 是否考虑替代解释和反例；
- 是否写出适用条件和失败边界；
- 是否把表层桥段误写成可迁移机制。

## 7. 产品商业门
- 产品首次暗示/露出/识别/使用/体验/反馈/主张/证明/品牌收束是否区分；
- 角色对白、剧情内评价和客观证明是否分开；
- Claim/Proof是否对应；
- CTA是否有真实目标和承接路径；
- 是否存在叙事遮蔽产品识别或商业信息打断叙事。

## 8. 最终报告状态
可用状态：
- SOURCE_INVENTORY_VERIFIED
- FULL_VIEW_OBSERVED
- VISUAL_REVIEW_OBSERVED_ONCE
- P3_BOUNDARY_REVIEW_PARTIAL
- P3_BOUNDARY_REVIEW_OBSERVED_ONCE
- P3_BOUNDARY_REVIEW_VERIFIED
- SUBTITLE_REVIEW_OBSERVED_ONCE
- AUDIO_REVIEW_NOT_COMPLETED
- PARTIAL_PULL_REVIEW
- FULL_PULL_VERIFIED
- MECHANISM_SYNTHESIS_PROPOSED
- TRANSFER_TEST_NOT_STARTED
- BLOCKED

不得用“已分析”“已完成”笼统替代具体等级和证据状态。

## 9. 独立复核
复杂或重要样片应由未参与原始分析的评审者抽查关键时间码、事实与推断边界、声音证据和机制泛化。没有独立复核时如实标记，不能自我宣布质量通过。
