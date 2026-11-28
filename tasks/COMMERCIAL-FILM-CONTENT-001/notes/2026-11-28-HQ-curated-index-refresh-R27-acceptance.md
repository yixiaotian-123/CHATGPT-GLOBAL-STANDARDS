# HQ curated index refresh — R27 / Stage32 acceptance

- 日期：2026-11-28
- Task ID：COMMERCIAL-FILM-CONTENT-001
- 基线：R27 / Stage32
- 状态：HQ_CURATED_INDEX_REFRESH_VERIFIED / MAC_AUTO_MIRROR_LAST_VERIFIED_AT_CA488_BASELINE / POST_NOTE_COMMIT_PICKUP_TO_BE_CHECKED

## 1. 写前保护

已创建独立写前备份目录：
- 2026-11-28_before-R27-Stage32-HQ-refresh
- 备份root：PROJECT_REGISTRY.md、CHANGELOG.md、任务索引_本地镜像.md
- 备份Task：README.md、本地索引.md
此前R26阶段的备份目录仍保留：2026-11-28_before-R26-Stage31-HQ-refresh。
本地root README.md为定制运行入口，与GitHub README.md Blob不同，因此未覆盖、未修改。

## 2. HQ root canonical mirror

从Mac AUTO-MIRROR（main）复制：
- root PROJECT_REGISTRY.md
- root CHANGELOG.md
- Task README.md
- Task R27 handoff、Stage32、R27 new-chat package、A/D研究note

逐个运行git hash-object，与AUTO-MIRROR对应文件的Git Blob SHA比较，全部匹配：
- PROJECT_REGISTRY.md：a033437e0c557fe7a5b592f9168c831d9a06ecb6
- CHANGELOG.md：afc6c653d299e97c4cb2eef6c19ff898415f255e
- Task README.md：f7bf5b5dcf876cdb114845f5bf6b344a9b65893f
- A/D note：951785d5102ce525d6a04fb05602676b24bd8097
- R27 handoff：c79b8ba23a26f4b48eff591a7a1501a32482fa12
- Stage32：398d281edbad67028aeb9d6ec73052374907a440
- R27 package：7ff54f96ecc9d2a16ab3ca1a9cbdd46c0b341d0f

## 3. 本地导航索引

- root 任务索引_本地镜像.md已更新到R27 / Stage32，HEAD标注为当时已验证的ca488a3ae24061d18d0c0e387dcb597d266742ef；写后回读确认Task目标行恰好1条，其他Task行保留。
- Task 本地索引.md已更新到R27 / Stage32，列明最新notes、artifact目录、质量门和同步状态；写后回读完成。
- root PROJECT_REGISTRY.md与CHANGELOG.md已复制为GitHub main对应版本并核对Blob SHA。
- root README.md保持本地定制版本，未覆盖。

## 4. 永久研究资料

HQ Task artifact目录：
/Users/jitaji/Desktop/HQ/00_全局交接中枢/任务档案/COMMERCIAL-FILM-CONTENT-001/artifacts/P1_原片多模态与B-C音轨分析_2026-11-28/

- Qwen视觉报告、Whisper转写、progress已复制。
- B/C派生16个文件和A/D派生13个文件均逐个SHA-256核验通过。
- B/C与A/D分别保留独立SHA256清单。
- 原始视频、Qwen/Whisper临时源文件均未删除或修改。

## 5. AUTO-MIRROR状态边界

在本轮HQ索引刷新前，Mac AUTO-MIRROR已通过既有脚本同步到GitHub main HEAD ca488a3ae24061d18d0c0e387dcb597d266742ef，branch main，worktree clean，sync.log 22:33:01 +0800 SUCCESS。
本note及其后续GitHub更新发生在该HEAD之后；必须在本note写入GitHub main后再次执行既有同步脚本，并核对HEAD=origin/main及clean状态。不能把22:33:01的旧同步结果冒充为本note提交后的最终同步。

## 6. 未完成事项

- Project Sources未更新，保持原有25-source集合不动。
- 严格P1连续视频观看未通过；Qwen 209帧图像序列不是连续观看。
- P5人工声音听审未完成。
- P3/P4/P6研究待继续。
- R2不安装、不启用；新产品测试暂停。

## 7. 保护
保留所有历史备份、R27/Stage32、原始视频、Qwen/Whisper源资料、R2候选18文件、legacy branch、Project Sources、其他Task和TaskHubMirror未提交数据。未执行破坏性Git操作。