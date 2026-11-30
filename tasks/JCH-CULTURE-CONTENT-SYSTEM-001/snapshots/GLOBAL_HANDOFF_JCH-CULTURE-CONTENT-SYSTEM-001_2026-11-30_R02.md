# GLOBAL HANDOFF｜JCH-CULTURE-CONTENT-SYSTEM-001｜R02

- Task ID：JCH-CULTURE-CONTENT-SYSTEM-001
- ChatGPT Project：匠仓文化｜独立商业影像品牌与AI制作体系建设
- Task name：匠仓文化非遗故事化内容系统建设
- Snapshot date：2026-11-30
- Evidence：项目仓库读写和逐文件回读 VERIFIED；阶段一状态 SOURCE_REPORTED；Gemini访问 UNVERIFIED。

## 1. Final goal

建设匠仓文化专属、可实际运行的中国文化与非遗故事化内容生产系统，覆盖选题研究、证据溯源、故事创作、动态IP选角、导演制作、真实性审核、版本归档、交付与发布复盘。先建设可运行系统，再用真实题材项目进行端到端验证。

## 2. Current status

- Stage 1：V1.1研究报告有条件通过（SOURCE_REPORTED）；V1.0、V1.1和勘误已归档，未验证项继续保留。
- Stage 2：V1.0-R1.1.1工作基线；NOT_APPROVED / NOT_FROZEN。非关键细节不再触发全面重修。
- Stage 3：总体架构与人机协作蓝图V1.0-DRAFT已形成；MVP范围与验收标准V0.1-DRAFT已形成；均未批准、未冻结。
- Software / Database / Deployment：NOT_STARTED。
- Real case production：NOT_STARTED。

## 3. Verified repository state

- Project repo：https://github.com/yixiaotian-123/jiangcang-heritage-content-system
- Visibility：PRIVATE
- Default branch：main
- Core archive commit：6d6be333e2b388f8ce09d3dbdb0202944fd5cf08
- Latest HEAD at snapshot：2a629e4e265bddc811fabb28fd5fc47ba6c04a61
- ChatGPT GitHub Connector：已读取仓库、写入文件并逐文件回读核验。
- 15个阶段/架构文件和3个Task文件的Blob SHA均与写入SHA一致。
- Gemini/Google AI Studio私有仓库读取权限尚未验证。
- Mac Remote镜像与Project Sources本轮未核验。

## 4. Imported stage materials

阶段一：
- 国内外优秀内容账号与创作方法深度研究报告V1.0
- 国内外优秀内容账号与创作方法深度研究报告V1.1
- V1.1评审修订记录与来源勘误

阶段二：
- 方法论V1.0原始草案
- V1.0-R1评审修订记录与修订候选稿
- V1.0-R1.1.1定向修订记录
- 方法论V1.0-R1.1.1完整修订稿
- 版本历史与缺失项说明

V1.0-R1.1独立完整原件未找到，已明确登记缺失，不伪造补写。

## 5. Hard constraints

1. 系统先于真实案例。
2. 聚焦中国文化与非遗，不改造成商业品牌故事/产品广告系统。
3. 真人实拍+AI画面，兼容新拍与既有素材复用。
4. 匠仓IP动态选角，不固定主演，不虚构真实人物资料。
5. 现有HC岗位配置独立保留，不覆盖、不重写。
6. HC-A1事实核查四态与HC-00任务执行六态分离。
7. AI不得事实签发、替代真人审核或用户审批。
8. 每个具体任务必须且只有一个OWNER。
9. G1–G4质量门禁与四个用户审批冻结节点分离。
10. Brief、方案、生成执行记录、实际资产、验收记录、正式冻结记录属于不同业务对象。
11. 大型媒体文件不直接存Git；不存储凭证。

## 6. Key paths

Private repo：
- README.md
- docs/00_项目治理/
- docs/01_阶段成果/阶段一_研究/
- docs/01_阶段成果/阶段二_方法论/
- docs/03_系统架构/
- tasks/JCH-CULTURE-CONTENT-SYSTEM-001/README.md
- tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/
- tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/

Task Hub：
- tasks/JCH-CULTURE-CONTENT-SYSTEM-001/README.md
- tasks/JCH-CULTURE-CONTENT-SYSTEM-001/notes/2026-11-30-private-repo-created-and-stage3-architecture-draft.md
- tasks/JCH-CULTURE-CONTENT-SYSTEM-001/snapshots/GLOBAL_HANDOFF_JCH-CULTURE-CONTENT-SYSTEM-001_2026-11-30_R02.md

## 7. Open issues

- 现行HC-00、HC-A1、HC-C1/C2/C3、HC-B1正式原件需在开发前读取核对；方法论部分细则仍有“索引核验/正文待核”边界。
- HC-B2视觉资产执行配置待核。
- 实际团队人员与兼岗映射未验证。
- MVP最终边界仍待用户评审。
- 平台优先级、官方API与授权数据源未验证。
- Gemini私有仓库访问未验证。
- 外部文件存储、部署、身份认证和备份技术尚未选型。

## 8. Next actions

1. 对阶段三架构草案做一次聚焦评审，只处理影响产品边界、真实性、权限和MVP的重大问题。
2. 制作五个核心工作区的可交互原型：项目总览、研究证据、故事剧本与人物、导演制作与资产、质量门禁与交付。
3. 用明确标记的Demo数据走通流程，不将虚构数据冒充史实。
4. 原型评审通过后确认MVP范围与技术选型，再开发最小可运行版本。
5. MVP验收后再进入真实题材端到端试点。

## 9. Fresh-chat takeover

继续使用Task ID JCH-CULTURE-CONTENT-SYSTEM-001。先读取本Task README、最新snapshot及其后notes，再核对项目Private仓库main当前HEAD。不要重做阶段一研究，不要重写阶段二方法论。当前主线为阶段三架构评审与可交互原型，优先推进可运行、可验证成果。不得弱化真实性、HC权责、AI权限和用户审批边界。
