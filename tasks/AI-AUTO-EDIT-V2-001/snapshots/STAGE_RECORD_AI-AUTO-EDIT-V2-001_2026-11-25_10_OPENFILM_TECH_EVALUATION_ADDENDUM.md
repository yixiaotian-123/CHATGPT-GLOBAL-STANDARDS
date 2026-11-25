# AI-AUTO-EDIT-V2-001｜阶段记录 10：OpenFilm技术评估增补

- 日期：2026-11-25
- Task ID：AI-AUTO-EDIT-V2-001（PROVISIONAL）
- ChatGPT Project：AI自动剪辑项目
- 本地完整实测报告：项目文档/OpenFilm_独立功能实测报告_20261125.md
- 本地实测报告SHA-256：94c7d208f6b36f4e9b17e59ce19e86f0e222c846a1247e827bbe1fcf9c7821ed
- 本地核心技术选型报告：项目文档/AI自动剪辑核心技术选型与整合评估_V1.0_DRAFT_20261125.md
- 本地选型报告当前SHA-256：1af945461c3a64dd2b6ab92b6ad02fdc7769c684ae685d3e0090925b8fabb3bb

## 1. 实测阶段09结论摘要

- OpenFilm 0.4.1在M2 Max上成功创建独立测试工程。
- 4K主输出3840×2160、25fps、5秒125帧，H.264 VideoToolbox + AAC；音频48kHz双声道；音画起止均0、时长均5秒；响度-14 LUFS；约9.85秒完成。
- look对12个时间点随机顺序重复绘制，same t画面一致。
- look --full检查125帧，无闪白、跳帧、静帧或黑帧报告。
- 透明输出3840×2160、25fps、5秒ProRes，pix_fmt=yuva444p12le；alphaextract统计证明实际透明/半透明像素存在；全帧检查无闪白/跳帧/静帧。
- Studio HTTP 200；CLI打开主项目/alpha子项目；主项目最终保持为当前Studio项目。
- 仅合成测试素材，无商业原始素材。

## 2. 更新技术定位

OpenFilm适合作为程序化镜头、品牌视觉包装、HTML/Canvas动态图形、透明ProRes叠加模块；不是当前主NLE，不替代ChatCut/Resolve。

## 3. 未验证边界

- Studio UI手动编辑保存/回读。
- 真实相机素材/VFR/HDR/Log/色彩管理。
- ChatCut/Premiere/Resolve原生工程互通。
- 多机位、长片、专业多轨混音与调色。

## 4. 核心技术选型报告增补

已在本地《AI自动剪辑核心技术选型与整合评估_V1.0_DRAFT_20261125.md》追加第10节，明确以上新证据优先于该报告初版中的OpenFilm“未验证”状态。历史内容保留未覆盖。

## 5. 现场保护

- 未修改openfilm-intro、既有未命名项目。
- 未修改生产Skill/代码。
- 未导入艺特实业素材。
- 未安装/升级软件。
- 未清理、删除、覆盖、提交本地业务Git工作区。
- GitHub本阶段只归档任务级记录；未上传大体积MP4/MOV或商业原始素材。
