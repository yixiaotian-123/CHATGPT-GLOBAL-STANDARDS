# AI-AUTO-EDIT-V2-001｜阶段记录 09：OpenFilm独立功能实测

- 日期：2026-11-25
- Task ID：AI-AUTO-EDIT-V2-001（PROVISIONAL）
- ChatGPT Project：AI自动剪辑项目
- 本地完整报告：项目文档/OpenFilm_独立功能实测报告_20261125.md
- 本地报告SHA-256：94c7d208f6b36f4e9b17e59ce19e86f0e222c846a1247e827bbe1fcf9c7821ed
- OpenFilm：0.4.1；Apple M2 Max / macOS 15.7.7；FFmpeg/FFprobe 8.0.1
- 独立测试工程：实验区/OpenFilm_独立功能实测_20261125
- OpenFilm Project ID：07JHhEtQ2TD6
- 测试数据：仅本机生成的4K测试图案与440Hz合成音频；没有使用艺特实业/其他商业原始素材。
- 原则：不触碰既有openfilm-intro与未命名项目；不改生产代码或既有Skill。

## 1. 实际执行

- 使用OpenFilm CLI open创建全新独立项目；Studio返回Project ID 07JHhEtQ2TD6，报告已在现有浏览器显示该项目。
- 创建3840×2160、25fps、5秒H.264测试视频；另建440Hz、48kHz、双声道、24-bit PCM、5秒WAV。
- HTML/Canvas覆盖页使用window.film.frame(t)绘制标题、移动圆形和进度线；没有使用自主动画循环。
- 主film.html以iframe、video、audio组织内容；alpha-only子工程独立验证透明背景。
- OpenFilm .film/media.json登记video/audio两份素材。
- OpenFilm Studio服务HTTP 200；open命令在主项目与alpha子工程之间切换，并最终切回主项目。

## 2. VERIFIED测试结果

### 4K H.264/AAC主输出
- openfilm look 0-5成功；3840×2160、5秒；12个采样帧在两种随机顺序重复绘制，same t输出same picture。
- 主片render成功：125帧、3840×2160、25fps、5秒；H.264 VideoToolbox + AAC；2 workers；约9.85秒；文件约24MB。
- 响度：从-12.8 LUFS归一到-14.0 LUFS；true peak从-12.1降至-13.0 dBTP。
- ffprobe：视频和音频start_time均0.000000，duration均5.000000；视频nb_read_frames=125；音频48kHz双声道。
- look <输出文件> --full逐帧检查125帧，无white flash、jumping frame、still picture或black。

### 透明ProRes输出
- alpha-only子工程render --4k --fps 25 --alpha成功。
- 125帧、3840×2160、25fps、5秒；ProRes VideoToolbox；约6.45秒；约53MB。
- ffprobe pixel format=yuva444p12le。
- FFmpeg alphaextract首帧实际像素统计：alpha min=0/max=255；完全透明7,575,489像素；完全不透明84,869像素；部分透明634,042像素；总像素8,294,400。确认真实透明和半透明像素存在。
- look --full检查透明MOV无white flash、jumping frame、still picture；该工具明确注明transparent black not judged。

## 3. 输出SHA-256

- OpenFilm_4K_Mix_Test.mp4：ec5eb56d45e380de4658454e59b480788ed60a146c3cba671a9a43b5b4b6fbf9
- OpenFilm_Transparent_Overlay_Test.mov：323d2243e948db5a9aab59d31fa217ee2148a8d853915ba132bf97ba10fe418a
- 主film.html：cd37274c069341303c44c1631a4553e1f044ea6339acb721d4a7b9b105c72dd8
- overlay.html：497168730a6d1ce1ced183500cfefc816daf43801a33f152c8b6078d59b740a4

## 4. 未验证边界

- 未通过GUI控件实际拖动/编辑元素并保存回读；本轮Remote工具无Studio UI点击/键盘控制。open命令显示项目、HTTP 200和项目文件可读不等于GUI编辑往返通过。
- 未验证ChatCut/Premiere/Resolve原生工程互通、真实相机素材/VFR/HDR/Log/复杂色彩管理、多机位、长片、多轨混音和调色。
- 不宣称OpenFilm可以替代ChatCut/Resolve完成整部实拍商业片。

## 5. 结论

推荐将OpenFilm定位为程序化镜头、品牌视觉包装、HTML/Canvas动态图形和透明ProRes叠加模块，不作为当前主NLE。已证明其本机4K确定性渲染、透明alpha输出、独立音轨与响度归一化、逐帧技术检查具备可用性。5秒合成素材的渲染耗时仅代表本机合成测试，不外推长片性能。

下一步：先寻找可用的Studio GUI控制方式，完成实际编辑保存/回读；随后用获授权的真实实拍工作副本验证媒体兼容与色彩。未经单独授权，不将艺特实业原始素材导入OpenFilm。

## 6. 现场保护与Git状态

- 本地业务项目仍处于master且无首次commit；工作区已有大量未跟踪内容。
- 本次新增测试项目位于既有实验区目录；新增报告位于项目文档。
- 没有清理、删除、覆盖、提交或配置本地业务Git。
- 仅写入任务级GitHub阶段记录，不上传视频/MOV大文件、原始素材或私密数据。
