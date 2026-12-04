# JCH-CULTURE-CONTENT-SYSTEM-001｜活动SQLite V2只读盘点、备份与隔离迁移演练

- 日期：2026-12-04
- 活动本地SQLite：V2_READONLY_AUDIT_PASS
- V2备份：CREATED / SHA256_VERIFIED / RESTORE_DRILL_PASS
- 隔离副本V2→V3：PASS / DATA_UNCHANGED
- 正式活动数据库：NOT_MIGRATED
- 服务：PID 55688仍运行，未重启
- 源码：9个本地未提交文件受保护，未commit/push

## 现场与结构

lsof确认本机4310活动服务PID 55688实际打开项目app/data/jch.sqlite及其WAL/SHM。WAL-aware只读连接得到有效user_version=2；主文件头部单独显示1，不能脱离WAL判断。活动库journal_mode=WAL。

36张表、60个schema对象与当前app/schema.sql基线完全匹配：缺失0、多余0、定义差异0。integrity_check=ok，foreign_key_check=0。数据仅有users1、roles11、user_roles2、sessions1、audit_log1；projects、content_items、deliverables、freezes、user_approvals均为0。没有历史成片需要补链。

## 备份与恢复

已在项目仓库外本机受限目录创建V2备份，采用SQLite Online Backup API从query_only只读连接生成一致性快照，包含WAL已提交数据。备份SHA-256：
364dc260eb62c5972a18070282e2233681290af9537a261a51e5859088a28202

目录权限0700，备份和manifest权限0600。备份数据摘要与源快照一致；独立恢复演练通过，integrity_check=ok、foreign_key_check=0。备份仅在本机保存，未上传GitHub/Project Sources，异地灾备未建立。

## 隔离迁移演练

将真实V2备份复制到临时数据库，使用当前项目Node.js node:sqlite 3.53.0实际执行V2→V3迁移。隔离副本升级至V3，新字段、索引、两个业务触发器均存在；integrity_check=ok、foreign_key_check=0，全部36张表记录数及逐表数据摘要保持一致。临时副本已清理，永久V2备份保留。

## 正式库边界

活动数据库复核后仍为V2，V3列/触发器不存在；没有执行正式迁移、服务停止/重启、部署或源码提交/推送。PID 55688仍监听4310。是否另有远程托管生产数据库未知，本轮只核验本机活动服务实际使用的数据库。

## 下一步

等待用户明确授权维护窗口：停止4310活动服务并执行本地活动SQLite的V2→V3正式迁移。迁移完成后保持服务停止并报告结果；服务重启另行授权。9个未提交源码文件必须保护。