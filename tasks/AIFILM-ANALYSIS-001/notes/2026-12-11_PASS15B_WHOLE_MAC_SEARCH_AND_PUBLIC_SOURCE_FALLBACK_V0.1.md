# Pass15B｜整机多路径检索结果与公开来源备选方案 V0.1

- Task ID: AIFILM-ANALYSIS-001
- 所属Project: AI影视专业 Skill 体系建设
- 日期: 2026-12-11（Asia/Singapore）
- 继承: R50｜S080下一高优先级候选与来源访问阻断
- 状态: WHOLE_MAC_SEARCH_ATTEMPTED_NOT_COMPLETED / SPOTLIGHT_EXACT_MATCH_NO_RESULT / REMOTE_AGENT_NO_RESPONSE / GOOGLE_DRIVE_NO_MATCH / GITHUB_SOURCE_DATA_NOT_PRESENT / OFFICIAL_PUBLIC_SOURCE_IDENTIFIED / S080_EXACT_RANGE_UNVERIFIED

## 1. 用户请求

用户明确要求不局限于原Downloads目录或Trash，扩大到整台Mac；如果本机没有资料，应换其他办法，不要固守单一路径。

本轮只读检索；没有移动、删除、覆盖、恢复或重新下载任何文件。

## 2. Mac本地检索：已执行与未完成必须区分

### 2.1 已执行的检索

设备：MacBook-Pro.local（device ID 109cdff4-d3ee-4382-ac18-ef5fbc71a0d1）。

Remote配置读取成功时：
- macOS / arm64。
- allowedDirectories包含Downloads、Desktop/HQ、Documents/匠仓文化内容生产中台、原AIFILM下载路径、部分外接卷目录等；不包含/Users/jitaji/.Trash。
- 当时/Volumes列表显示Antigravity和Macintosh HD（指向根卷）；没有显示“日常素材盘”或“匠心·Talk”外接卷。

Spotlight（mdfind）对以下确切文件名均未返回结果：
- SHOT_REGISTER_V0.2_PROVISIONAL.csv
- interval_audit_register_v1.0.csv
- CONTINUOUS_24FPS_REVIEW_QUEUE_V1.0.csv
- tears_of_steel_720p.mov

Spotlight还对AIFILM-ANALYSIS-001、Tears/Steel和Pass15名称变体执行查询，未返回结果。

### 2.2 全用户目录与挂载卷扫描尝试

已发起只读文件系统扫描，范围：
- /Users/jitaji
- /Volumes

目标包括：
- AIFILM-ANALYSIS-001、Pass15、Tears of Steel目录名。
- SHOT_REGISTER各版本、interval_audit_register、CONTINUOUS_24FPS_REVIEW_QUEUE、S080相关文件名。
- Tears/Steel/Robot/Film等可能命名的较大MOV/MP4/MKV视频。

但Remote Desktop Commander在该广泛find执行期间无响应，start_process调用超时；随后list_sessions/get_config/start_process调用也出现设备无响应超时。list_devices仍显示设备Online，但Last seen约6分钟，不能据此认定搜索完成。

**结论：全盘find没有获得完整结果；不能声称整台Mac已搜索完毕，也不能将“未返回结果”解释为文件不存在。**

### 2.3 权限边界

- 原先发现的Trash路径不在Remote allowedDirectories中。
- 本轮没有将allowedDirectories改成全盘开放，也没有修改Remote安全配置。
- 没有通过shell读取受限Trash文件内容。
- 没有终止未知进程或改动用户文件。

## 3. 其他存储通道检索

### Google Drive
使用Tears of Steel、AIFILM-ANALYSIS-001、SHOT_REGISTER_V0.2_PROVISIONAL、interval_audit_register_v1.0等词搜索，均无匹配。

### ChatGPT Files / Library
- 当前对话没有附件。
- Library搜索未找到上述原始CSV、影片或S080接触表。
- 返回的部分shot_map文件属于其他作品/任务，不能代替Tears of Steel原始资料。

### GitHub
仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
分支：feat/aifilm-analysis-001-bootstrap-2026-11-27

当前feature branch的AIFILM-ANALYSIS-001目录共113个tree条目。包含Pass15A/Pass15B研究Note、交接快照和S077分析CSV，但不包含：
- SHOT_REGISTER_V0.3_PROVISIONAL.csv
- shot_boundary_register_v0.3.csv
- candidate_review_correction_v0.3.csv
- priority_interval_audit_v0.1.csv
- interval_audit_register_v1.0.csv
- CONTINUOUS_24FPS_REVIEW_QUEUE_V1.0.csv
- Pass15A代表帧接触表/原始媒体

当前main分支树中没有AIFILM-ANALYSIS-001任务目录。上述文件没有在本轮GitHub树中找到，不能声称已从GitHub恢复。

## 4. 重要历史版本纠正：当前应以V0.3为准

重新读取GitHub既有R34交接快照：
- Path: tasks/AIFILM-ANALYSIS-001/snapshots/HANDOFF_2026-12-01_R34_PASS15A_02_24FPS_AUDIT_V0.1.md
- Blob SHA: efdfb2f0e6a028daf4e17884709a46736da3e43f

R34明确记录：
- 原V0.2的106段结构经新增硬切修正为V0.3的107段。
- 硬切共106个，Sequence起点/终点各1个。
- 总帧数10,443，区间连续无空隙/重叠。
- 新增确认硬切：source frame 12089，08:23.708。
- 旧S093拆为新S093 [12057,12089)，32帧；新S094 [12089,12141)，52帧。
- 旧S094及之后ID依次后移；旧S106成为新S107。
- V0.3仍为PROVISIONAL，不冻结。

V0.3关键文件SHA-256：
- SHOT_REGISTER_V0.3_PROVISIONAL.csv：cf43f6109b31ad311a6f41542cda28f3283c61014574a33d527e759108640f27
- shot_boundary_register_v0.3.csv：c60cc04f7dabd2c139b5f165e6cf42c20e2b31117ec6dcc9873a5e00fbf5be58
- candidate_review_correction_v0.3.csv：e582d6a19d998c00e91a5bd1e87ded80cd912497f838739f31806354c3cdb754
- priority_interval_audit_v0.1.csv：cff103e77f56fc69fcb7f7b1cbc634b277c7bef2498e0f013033cf18b82e6964
- routine_interval_coverage_v0.1.csv：52a0ab365dd37a1a9c7aa07f3671d9655a2a70be2af9fa55bcada2871d05f5fd

**对S080的影响：** 新增切点发生在旧S093内部，S080位于该切点之前，因此其镜头编号不会因该次S093拆分而后移；但其精确起止帧、时码、描述和代表帧仍未在GitHub Note中找到。R50关于“旧106段结构”的表述应由本Note纠正为：106段是V0.2；最新已验证结构为V0.3、107段。

R34还记录原片：
- tears_of_steel_720p.mov
- 24fps、17,620 frames
- 历史SHA-256：efa9062d9cdb7a338e40ad530dfdf234806743f29ae6a1a136b97ece4e588e8f

该SHA用于未来本地副本身份校验，不代表本轮已找到原片。

## 5. 公开来源备选路径

已确认存在公开来源：
- Blender官方下载/观看页：https://mango.blender.org/production/tears-of-steel-download-watch/
- 官方Blender频道4K公开视频：https://www.youtube.com/watch?v=OHOpb2fS-cM
- 公开镜像目录列出同名720p MOV，约354.9 MiB：https://mirror.nju.edu.cn/blender/demo/movies/ToS/

本轮只核验公开来源存在，没有下载影片。
后续可优先使用官方公开视频进行在线画面复核；如必须恢复原始720p帧精度，再考虑从公开镜像进行流式读取或重新取得文件，但需先确认与历史SHA/时间基准一致。4K重制版与原720p MOV不能未经比对就视为逐帧完全相同。

## 6. S080当前状态

- HIGH优先级：SOURCE_REPORTED。
- 按Pass15A-02既有HIGH队列，S080仍是S077之后下一候选。
- 当前权威结构应以V0.3的107段为基准；S080在S093拆分前，不受编号位移影响。
- S080精确帧区间、时间码、持续帧数、画面内容和代表帧：UNVERIFIED。
- 不能根据S编号顺序猜测帧号或镜头内容。

## 7. 下一步：不再单点等待Trash

1. Remote恢复响应后，按V0.3的SHA优先全用户目录及所有实际挂载卷查找，而不只搜索旧V0.2文件名；检查Downloads、Desktop、Documents、Movies、Library/CloudStorage、Trash、Antigravity及当时未挂载的外接盘。
2. 搜索V0.3文件及五份关键CSV的SHA；同时查找ZIP/备份包/改名副本。
3. 若本地源无法恢复，利用Blender官方公开视频/官方源重建S080对应区间；保留原始帧号与新来源版本的差异记录，不将4K版本直接冒充原720p逐帧源。
4. 不重做全片106/107段抽样，不重跑R46全段诊断，不重做S077已完成的局部跟踪。
5. 任何新重建的Shot Register使用新版本号，不覆盖V0.2/V0.3历史。

## 8. 保护要求

- 不移动、恢复、删除或清理Trash原件。
- 不重下载原片，除非用户后续明确批准。
- 不更改Remote allowedDirectories安全设置。
- 不覆盖V0.2、V0.3、R34及R46–R50历史成果。
- Shot Register V0.3保持PROVISIONAL_NOT_FROZEN。
- Method V0.2保持PROPOSED_NOT_FROZEN。
- 不合并main、不rebase、不force-push、不reset、不修改其他Task。
