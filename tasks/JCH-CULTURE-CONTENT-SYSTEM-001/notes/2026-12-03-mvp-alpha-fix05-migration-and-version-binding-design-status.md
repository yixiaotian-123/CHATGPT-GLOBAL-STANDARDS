# JCH-CULTURE-CONTENT-SYSTEM-001｜Fix-05数据库迁移与版本关联设计状态

- 日期：2026-12-03（UTC+08:00）
- Fix-04：ACCEPTED（用户明确确认）
- Fix-05：AUDIT_COMPLETE / DESIGN_PROPOSED / WAITING_USER_DECISION / NO_CODE_CHANGES / NO_DATABASE_ACCESS

## 已验证审计结论

- 当前db.mjs每次启动执行完整schema.sql，并无条件设置PRAGMA user_version=2；没有版本化增量迁移执行器。
- schema.sql是CREATE IF NOT EXISTS基线快照，不会自动给既有表增加新列。
- production_plans没有version_no；具体导演制作批准快照由freezes.id、snapshot_json、snapshot_sha256及version_ref标识。
- deliverables没有production plan关联。
- supersedes_freeze_id当前缺少完整应用层版本链校验。
- 实际app/data/jch.sqlite、WAL/SHM未访问，真实user_version和历史数据状态未知。

## 推荐方案（待用户批准）

1. 先建立基于PRAGMA user_version的迁移执行器，以v2为已核验代码基线，新增v2→v3迁移。
2. 新增`deliverables.director_production_freeze_id`，外键指向不可变`freezes.id`，而非仅指向production_plan.id。
3. 一条deliverable绑定一个明确的DIRECTOR_PRODUCTION_FREEZE；一个freeze可被多个deliverables引用。
4. SQLite触发器与应用层共同校验freeze类型、target_type、content_item归属。
5. 新deliverable必须绑定；历史行允许NULL。
6. 不自动回填历史关系；已FINAL_CUT冻结的旧记录不修改快照。未最终冻结的旧记录只有经PROJECT_OWNER明确确认后才可补链并记录审计。
7. FINAL_CUT快照记录准确的freeze id、plan id、version_ref及SHA-256。
8. 保持MVP最小模型，暂不引入多对多关系表。

## 原型验证

独立内存SQLite已验证ALTER TABLE新增外键列、旧行NULL保留、错误freeze类型/跨内容单元绑定被拒绝、foreign_key_check通过，以及迁移失败ROLLBACK保留原user_version和Schema。这是SQL原型验证，不是应用迁移器或真实数据库升级。

## 保护状态

- PRIVATE工程分支：`feat/jch-mvp-alpha-source-sync-2026-12-02`，R13审计前HEAD `c54adc1a518b803d109d72055a5da55996b6b65d`。
- Fix-01至Fix-04源码仍只有三个Mac本地未提交文件；本轮未修改。
- 正式数据库未访问，4310 PID 55688未重启，未部署。
- 详细审计与R13见PRIVATE仓库。

## 下一步

等待用户批准Fix-05设计；批准后先实现并测试迁移执行器，不直接迁移真实数据库。
