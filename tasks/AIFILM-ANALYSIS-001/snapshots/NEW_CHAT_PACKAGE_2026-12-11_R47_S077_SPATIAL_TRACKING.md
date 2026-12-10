# NEW CHAT PACKAGE｜AIFILM-ANALYSIS-001｜R47

请接管并继续同一个长期任务，不要重新访谈或另建Task ID。

## 身份
- ChatGPT Project：AI影视专业 Skill 体系建设
- Task ID：AIFILM-ANALYSIS-001
- Task：AI影视专业拉片与创作研究系统
- 仓库：`yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`
- 分支：`feat/aifilm-analysis-001-bootstrap-2026-11-27`
- 最新交接：`tasks/AIFILM-ANALYSIS-001/snapshots/HANDOFF_2026-12-11_R47_NEW_CHAT_TAKEOVER_AND_S077_SPATIAL_NEXT_STEP.md`
- 本文件：`tasks/AIFILM-ANALYSIS-001/snapshots/NEW_CHAT_PACKAGE_2026-12-11_R47_S077_SPATIAL_TRACKING.md`

## 接管前必须动态读取
读取当前分支最新版本：
1. `tasks/AIFILM-ANALYSIS-001/README.md`
2. 上述R47 snapshot
3. 本New Chat Package
4. R46 snapshot：`snapshots/HANDOFF_2026-12-11_R46_S077_PUBLIC_SOURCE_RECONSTRUCTION_AND_MOTION_REVIEW.md`
5. R46研究Note：`notes/2026-12-11_PASS15B_S077_PUBLIC_SOURCE_RECONSTRUCTION_AND_FULL_MOTION_SPATIAL_REVIEW_V0.1.md`
6. R46资产核验Note：`notes/2026-12-11_R46_GITHUB_WRITEBACK_AND_LOCAL_ASSET_VERIFICATION.md`

同时核验GitHub分支当前HEAD、main HEAD和compare状态。不得假定本包记录的SHA在新聊天中仍是最新值。

## 当前工作进度
Pass15B｜Tears of Steel｜S077。
- 已通过公开镜像提取115帧局部片段，24fps、1280×534。
- 115/115帧接触表已观察一次。
- 114组相邻帧SIFT/RANSAC运动诊断已生成。
- 第一处快速横向运动：连续Whip Pan是领先假设，但F11268→F11269隐藏剪辑仍UNRESOLVED。
- 第二处快速重构图：F11329–F11340，属于pan-like reframe / camera-subject coupled movement（OBSERVED_ONCE / INFERRED）。
- 已形成五阶段初步空间分段。
- Shot Register V0.3仍PROVISIONAL_NOT_FROZEN；Method V0.2仍PROPOSED_NOT_FROZEN。

## 本地素材
Mac Remote：MacBook-Pro.local。
目录：
`/Users/jitaji/Downloads/S077_REMOTE_RECONSTRUCTION_2026-12-11/`

重点文件：
- `S077_full_native_24fps_frames11240_11354.mp4`
- `S077_full_115_frame_camera_motion_profile.csv`
- `S077_full_contact_sheet_01.jpg`
- `S077_full_contact_sheet_02.jpg`
- `full_frames_fullres/F11240.png` 至 `F11354.png`

R47前已重新确认Mac Remote可用，且MP4、CSV、首尾全分辨率帧仍存在。新聊天仍需通过Remote工具做轻量存在性核验，不需要重新下载影片。

## 立即执行的下一步
直接开展 **S077时间化空间调度与动作连续性分析**：
1. 以F11240–F11354建立统一时间轴。
2. 对人物、机器人、机械臂、石柱、植物/枝叶等建立临时对象ID；遮挡前后身份不确定时不强行关联。
3. 对代表帧记录归一化屏幕位置、可见范围、相对尺寸、朝向/动作状态、屏幕运动方向、前后景关系、遮挡顺序和置信度。
4. 区分直接观察与推断，不将二维屏幕运动写成真实三维轨迹。
5. 优先拆分F11329–F11340中的背景建筑锚点运动与机器人主体运动。
6. 输出时间化空间调度表、遮挡/主体连续性图，以及可迁移的导演/摄影方法分析。
7. 不重复Whip Pan边界低价值测试，不重审整部影片，不改Shot Register或Method冻结状态。

## 保护规则
- 不覆盖、删除原始媒体、历史快照或其他Task文件。
- 不上传电影媒体、提取帧、接触表或音频到GitHub。
- 不合并main、不rebase、不force-push、不reset。
- 不将AIFILM-ANALYSIS-001与AIFILM-SKILL-001/AIVP-AGENT-001合并。
- 研究成果按Task专属notes增量归档，写后回读并核验Commit/Blob SHA。

## 请在接管后直接执行
不要只复述交接内容，不要再次向用户确认已确认事项。完成动态读取和素材存在性核验后，立即开始S077空间调度分析。
