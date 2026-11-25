# S07阶段执行报告｜S08结构化映射、镜面空间审查与资产清单 R0.1

- Task ID：COMMERCIAL-FILM-METHOD-001
- Benchmark：BENCH-REFERENCE-AD-001
- 日期：2026-11-25
- 状态：PARTIAL PASS / DESIGN CANDIDATE / NOT APPROVED / NO GENERATION
- 上游独立项目：AIFILM-SKILL-001（只读消费）

## 1. 本阶段直接读取和核验的输入

1. AIFILM S08_LIGHTING_PLAN_R0.1.md、S08_SKILL_RESULT.json、S09_PERFORMANCE_PLAN_R0.1.md。
2. AIFILM lighting-director、performance-director、cinematography-storyboard、visual-development、film-task-director五份Skill文件。
3. 本Task S04 R0.2整合设计、36镜头连续性审查、S04 R0.2候选合同及上游字段审计。
4. 用户上传原始视频 stodownload.mp4 与V1.2-R1《视频逆向导演执行拆解_V1.2-R1_动作事实修订.xlsx》。
5. 视频SHA-256：f4aa837e777e80ff0a7ab25358e67c124c098999670c43f9bd595f494d430635；与Mac Downloads副本SHA一致。视频参数720×1280、9:16、24fps、2506帧，容器时长约104.442s。
6. 本地工作簿SHA-256：5a3cb75adadd587ff47c17edd60f47d915cd828f44146906270b43c1e2ed8c2b。工作簿包含10个工作表；已直接检查产品使用与镜像动作拆解、摄影灯光执行、场景与道具、人物与造型、逐镜头执行表。

## 2. 已完成

### 2.1 S08灯光字段结构化映射
- 读取S08 R0.1原始Markdown灯光方案，解析16个逐镜头表格行。
- 建立 S08_LIGHTING_PLAN_STRUCTURED_MAP_R0.1.json，16/16覆盖。
- 映射字段：lighting_intent、motivated_sources、key_and_fill、separation_and_background、skin_and_performance_visibility、material_response、reflection_plan、exposure_and_contrast、continuity_rules、generation_translation、risks_and_acceptance。
- 每镜保留原始Markdown source_row、原始列名/值、上游文件路径和版本；没有丢弃源文本。
- 对S08没有明确写出的灯具/光源/模型参数不作臆造。S08的source observation仍继承SOURCE_BRIEF，不宣称S08作者当时直接复看了原片。
- JSON解析通过；16镜全部具有源行与映射字段。

### 2.2 原片源帧索引
- 生成29张指定时间点源帧，含S14、S26–S30及产品/人物/场景对照帧。
- SOURCE_FRAME_INDEX.csv、S07_SOURCE_FRAME_MANIFEST.json记录时间点、文件路径、单帧SHA-256。
- 29/29源帧文件SHA回读校验一致。
- 原视频SHA与用户上传副本匹配。
- S07_SOURCE_FRAME_CONTACT_SHEET.jpg已生成并检查文件存在。

### 2.3 镜面空间审查
- S14是矩形镜面构图，镜中女主面部与镜外真实人物背侧同框；镜子固定/安装方式仍unknown。
- S26为女主本体近景，镜子背面/边缘在右前景，女主对镜点涂；不能把此镜头写成镜中脸特写。
- S26→S27出现镜子持有人变化：S26源帧可见镜前操作，S27丈夫双手持方镜。没有可见递镜动作，合同应标为cut-level holder change / inferred off-screen transfer，不虚构递镜。
- S27明确丈夫双手持镜，镜中出现女主及点涂手。
- S28是女主本体面部近景，镜框只作右侧前景元素；焦点是女主本体眼睛/面部。
- S29是丈夫本体近景，右侧保留女主局部镜像。
- S30丈夫screen-left、女主screen-right，为源帧可见事实；屏幕左右不等于解剖学左右手。
- 精确镜面法线、人物世界坐标、解剖学左右手仍无法由现有单机位关键帧唯一恢复，已保留unknown。

### 2.4 资产清单候选
- 建立20项候选资产身份/服装/场景/道具/产品清单。
- 人物身份与服装版本分离；S31换装只换服装版本，不换人物身份。
- S14矩形镜与S27–S30方形手持镜分开。
- PROD-GOLD-TUBE标记blocked，品牌/品类/成分/规格/功效/正反面高清图/授权范围均未核验。
- 视觉资产注册数仍为0；没有生成或虚构AssetVersion ID。
- 仅将源视频本身登记为source_media AssetSpec，当前validator只读验证通过；rights_status=unknown且third_party_upload_allowed=false。
- 候选资产均未允许第三方上传。

### 2.5 S04 R0.2.1候选合同
新增 S04_R0.2.1_SHOT_CONTRACTS_CANDIDATE.json：
- 16镜均接入结构化S08 mapping snapshot。
- S14、S26、S27、S28、S29、S30新增逐镜空间审查。
- 所有镜头明确asset_binding_status=pending_no_approved_visual_asset_versions。
- 没有改写S04 R0.1，也没有改写AIFILM文件。

## 3. 验证结果

- S08映射JSON：PASS，16镜。
- 源视频SHA匹配：PASS。
- 源帧SHA：29/29 PASS。
- 源视频AssetSpec：当前AIFILM validate_asset_spec只读验证PASS。
- S04 ShotContract：16/16 PASS。
- S04 ContinuityContract：16/16 PASS。
- SEQ-REF-A：5镜、0 findings、PASS。
- SEQ-REF-B：11镜、0 findings、PASS。
- 结构验证不代表实际灯光/表演/反射质量通过。
- 实际图片/视频生成未执行，visual_generation_status=not_executed。

## 4. 本轮尚未完成 / 阻断

1. 剩余20镜S01–S11、S17–S19、S31–S36仍缺S08/S09逐镜专业方案。
2. 20项候选资产身份尚未建立可用视觉版本；正式shot asset refs仍为空。
3. 真实产品图及外部上传/商业使用授权未知，禁止外传模型平台。
4. S14/S27镜面安装/法线与相机/人物精确3D位置未知。
5. S26手部解剖学左右、镜子/软管握持手归属尚未逐帧完全确认。
6. S26→S27镜子交接没有可见连续动作，复拍时建议补拍短交接镜头或明确剪辑省略。
7. S08映射是来源字段结构化转换，不是S08 Skill Runtime独立调用；不宣称模型生成灯光效果验证。

## 5. 新增文件

本目录：
- S08_LIGHTING_PLAN_STRUCTURED_MAP_R0.1.json
- S07_MIRROR_SPATIAL_AUDIT_R0.1.md
- ASSET_MANIFEST_CANDIDATE_R0.1.json
- SOURCE_FRAME_INDEX.csv
- S07_SOURCE_FRAME_MANIFEST.json
- S07_SOURCE_FRAME_CONTACT_SHEET.jpg
- extract_stage07_source_frames.py
- build_stage07_structured_assets.py
- apply_stage07_to_s04_candidate.py

S04目录：
- S04_R0.2.1_SHOT_CONTRACTS_CANDIDATE.json

## 6. 下一阶段建议

1. 先处理镜子持有人交接与S26左右手/产品手归属；这是当前最明显的镜头执行缺口。
2. 建立最小必要视觉资产：女主/丈夫身份参考、A段服装、产品使用服装、方形镜、矩形镜、金色软管真实产品图、S26–S30场景Blocking图。
3. 取得产品高清正反面图与授权边界后，才建立产品AssetVersion。
4. 分批补齐20镜S09/S08，形成完整36镜专业输入。
5. 再生成完整36镜S04合同和平台无关提示词母稿。
6. 选择S14或S27作为高难度镜面代表镜头，做一次真实图像/视频模型测试；测试前明确模型、版本、输入参考与权利许可。

## 7. 保护状态
- S04 R0.1原始成果保留。
- S04 R0.2原候选文件保留。
- AIFILM代码、Skill、Schema、Registry、Git工作区未修改。
- 本阶段新增内容只写入COMMERCIAL-FILM-METHOD-001任务目录。
- 没有调用外部生成平台、没有上传媒体、没有付费操作。