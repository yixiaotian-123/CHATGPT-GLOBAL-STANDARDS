# 参考方法生产化映射 R0.1

- Task ID: COMMERCIAL-FILM-METHOD-001
- Status: PROPOSED, not frozen; mapping is not proof of generated-media quality.
- Scope: map the tutorial video's explicit six-layer structure, visible character-asset method and readable emotion arcs to the 36 principal shots of the separate reference ad.

## 1. Sources and media boundary
- stodownload.mp4: finished reference ad; ffprobe 104.441905s, 720x1280, 24fps.
- stodownload (1).mp4: tutorial video; ffprobe 115.587007s, 576x1024, 30fps.
- 上下视频方法论映射与复做路径_V1.0.xlsx: two-video relationship and 31 tutorial segment mappings.
- 新视频逐画面逐字导演解析_V1.1_半秒索引版.xlsx and V1.2 report: tutorial frame/text mapping, character asset example, emotion dictionary poster.
- 视频逆向导演执行拆解_V1.2-R1_动作事实修订.xlsx: 36 principal shots, 108 start/peak/end representative anchors, product/mirror action sheet and embedded subtitle notes.
- Do not mix the two videos' timecodes. 36 shots/108 anchors refer to the finished ad; 31 segments refer to the tutorial. The 108 anchors are not full frame-by-frame reconstruction.

## 2. Explicit source six-layer structure
Preserve source order and wording:
1. 镜头：景别、机位、是否运动
2. 人物：身份、年龄、气质、关系
3. 光与场景：光源、色调、背景细节
4. 服化与道具：衣服、发丝、妆容、触发物
5. 情绪时间轴：每一秒的眼神、肌肉、动作变化
6. 收尾与限制：定格点、泪水边界、负面约束

Production mapping:
- Layer 1 output: shot size, camera position/angle, fixed/moving intent, composition, attention/focus target and start/end frame. Do not invent focal length, aperture or camera model as source facts.
- Layer 2 output: character ID, identity/age impression/temperament/relationship, stable identity anchors and per-shot state.
- Layer 3 output: scene ID, motivated source, color/tone and background; direction, softness, contrast, reflection control are director production additions.
- Layer 4 output: wardrobe version, hair strands, makeup/skin, prop/product state and authentic package reference.
- Layer 5 output: trigger, attention target, gaze, brow/eyes/mouth/jaw, body/hand action, breath and tear state in timed order.
- Layer 6 output: final pose/gaze/prop state, tear boundary, completion condition and negative constraints.
- Action beats, continuity and generation QC are project additions (⑦-⑨), not original source layers.

## 3. Character asset method
Tutorial visuals show a front portrait/face, side profile/detail and front full-body; the speaker calls this “人物三视图”. This does not prove standard engineering front/side/back orthographic views.
Visible detail anchors: face shape, ears/nose/cheeks, hair strands, natural skin texture/imperfections, garment folds, apron, straps, cuffs, pants and shoes.
Project production proposal:
- Create one identity master per principal role.
- Lock face shape, facial proportions, age impression, hairline, hairstyle and body proportions.
- Create front portrait, side profile/detail and full-body front; add 45-degree/back views only when useful (production supplement).
- Create separate costume-state versions and optional key-expression/action references (production supplement).
- Assign AssetManifest/AssetVersion IDs only after real assets exist and pass review.
- Proposed placeholder IDs: CHAR-F01 heroine; CHAR-M01 husband; CHAR-F02 friend; PROD-REF-01 gold tube product. These are not registered/generated assets.
- Heroine has state A: dark-blue high-neck + beige apron + red plaid cuff; state B: loose white top + pearl jewelry + arranged hair after S31 time jump.
- Tutorial character example is female only; male/friend references must be extracted from the finished ad separately.

## 4. Emotion dictionary: only visible entries
The poster claims “32种情绪提示词速查 / 8大分区” and says each cell has four fields:
情绪 → 分秒情绪轴（弧线）→ 关键动作与微表情 → 边界与收尾。
Readable crying arcs:
1. 失焦不信→强撑假笑→蓄泪→泪崩→含泪笑→擦泪失控
2. 涣散→聚焦认出→垂眸压泪→含泪强笑
3. 突受刺激→咬唇忍耐→怒意翻涌→冷定→转身
4. 机械进食→停顿→红眼→哽咽→继续进食
5. 空洞→极慢冷笑→抬颌→骄傲中带脆弱
6. 深情注视→心疼落泪→被逼笑→含泪幸福
Readable laughing arcs (some leading words are obscured/uncertain):
- 仰头释放→抬肩遮口笑→眉眼舒展
- 被唤回头→眼中惊喜→垂头捂笑→再回偏头
- 〔首段字样不清〕被触动→拼命忍笑→团扇遮掩
- 闭眼沉醉→慢睁眼→软唇微张→笑意慢递
- 〔首段字样不清〕→目光先到→转头抬颌→浅笑点头
Around 98s a partial heading is visible: “03 本能反应：先写身体，再写第二反应”; its full table is not readable.
Do not claim the full 32 emotions/8 sections have been extracted. Do not mechanically apply crying/laughing arcs to this ad. The reference ad uses bespoke restrained arcs: recognition, polite refusal, fatigue/self-inspection, product acceptance, precise application, mutual gaze and terminal hold.

## 5. Finished ad 36-shot functional mapping
- A S01-S05: 烧烤经营日常 — hand labor, spray can/tongs/meat, couple's spatial relation.
- B S06-S11: 老友相遇/社交落差 — recognition, photo invitation, refusal, return to work.
- C S12-S16: 独处自我审视/丈夫观察 — wash face, mirror gaze, silent observation; internal motives remain inference.
- D S17-S24: 劳动与产品进入 — dish-box handling, product entry, inspection and response.
- E S25-S30: 产品使用/镜面互动 — fingertip cream, mirror application, husband holds mirror, inspection and mutual response.
- F S31-S36: 状态变化/生活回归/产品收束 — costume/time jump, customer service, husband at grill, final product shot.
The structured workbook contains all 36 rows mapped against all six layers, plus the 31 tutorial segment map and 17 key-shot timelines. It is delivered as a separate downloadable workbook in the active conversation, not asserted as Project Source deployment.

## 6. Key-shot timeline anchors
Source anchors are approximate start/peak/end points from the 108-frame worksheet. The micro-beat splits below are PROPOSED director timings, not original per-frame facts.
- S07 15.98/18.20/20.42s: gaze leaves work → locate call → brief surprise/recognition → polite smile.
- S08 20.58/22.55/24.52s: natural smile → lean/gesture invitation → hold.
- S10 25.78/26.65/27.52s: phone rises → slight retreat/turn → polite refusal.
- S11 27.68/28.825/29.97s: polite smile → turn to off-screen customer → smile settles/work resumes.
- S13 32.98/33.65/34.32s: head down → pause → resume/steady at sink; no forced tears.
- S14 34.48/35.75/37.02s: gaze locks to reflection → hold → hand near face/subtle breath.
- S16 39.98/41.425/42.87s: husband appears at curtain gap → watches → silent hold; “concern” is inference.
- S21 50.78/52.90/55.02s: receive product → inspect package → soften/small smile.
- S24 58.48/60.15/61.82s: look at package → gaze to husband → slight smile.
- S25 61.98/62.30/62.62s: finger already has cream and open tube mouth is visible; do not add extrusion.
- S26 62.78/64.10/65.42s: locate cheek point in mirror → touch → short push → release.
- S27 65.58/66.10/66.62s: husband steadies mirror; wife completes same point; no repeated application.
- S28 66.78/68.70/70.62s: inspect point → inspect face → relax/slight smile; not proof of product efficacy.
- S29 70.78/71.80/72.82s: husband sees wife → small smile → hold.
- S30 72.98/74.025/75.07s: wife turns from reflection to husband → mutual gaze → terminal hold.
- S32 84.38/85.60/86.82s: stand/turn → stabilize gaze → natural confident smile.
- S35 95.88/98.75/101.62s: light hair movement → adjust hair → natural smile hold.

## 7. Source conflict and evidence limits
- S25 conflict: old “关键动作帧拆解” row describes extrusion, but V1.2-R1 correction and “产品使用与镜像动作拆解” say original only clearly shows fingertip cream plus open tube mouth. Use the explicit correction; a full extrusion action would be a newly added shot.
- Embedded subtitle extraction is not audio ASR; speaker identity/name readings and subtitle/audio match remain unverified.
- Product identity, brand, category, ingredients, specifications, claims and permissions are unverified.
- “三视图最准确” and “一直领先” are speaker opinions without comparative test evidence.
- “九维四镜” appears as an overlay but its full explanation is not captured; do not adopt it.
- Full 32/8 emotion dictionary is not readable.
- No character/product asset generated; no model/media performance tested.

## 8. Next
Design a new S04 integration contract so each shot consumes the full S08 LightingPlan and S09 PerformancePlan, define AssetManifest/AssetVersion binding rules, and reconcile mirror/hand/product/costume/time-jump continuity. Preserve S04 R0.1; no overwrite.
