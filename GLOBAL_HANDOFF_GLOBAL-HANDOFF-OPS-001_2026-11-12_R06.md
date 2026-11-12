# GLOBAL-HANDOFF-OPS-001｜交接快照 R06

- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属Project：全领域专家
- 任务：全局交接中枢运行能力审计与闭环完善
- 日期：2026-11-12
- GitHub权威仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（main）
- 最新阶段记录：STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-12_05_V15_AUTH_CAS_LOCK.md
- n8n项目：个人项目（ID 53MDS163k59LUR9V）
- 独立n8n目录：GLOBAL-HANDOFF-OPS-001｜全局交接中枢（ID wYZdXjbmC4w2Iomg）
- 主事件接收工作流：ZpjCnYQYggXOwTAb（active=false，未发布，草案已更新至V0.2）
- CAS锁测试工作流：hVnKqzWLXNQKlBLQ（active=false，未发布）
- 事件Data Table：GLOBAL_HANDOFF_EVENTS_V01（ID ZW4Nvuf2Ow1f06hp）
- 锁Data Table：GLOBAL_HANDOFF_LOCKS_V01（ID iVqo9O4h5rlTvo0t）

## 1. 当前状态

V1.0基础交接闭环保持FROZEN WITH LIMITATIONS。V1.5事件接收原型已增加单行条件UPDATE锁。当前在同一n8n实例内，CAS锁竞争和同event_id并发提交测试通过；外部HTTP身份认证尚未验收，系统不是生产就绪状态。

## 2. 本阶段已完成

- 重新读取项目治理标准、注册表、R05、阶段记录04及n8n现场。
- 读取Webhook V2.2节点定义，确认n8nOAuth2是有效模式，但它走n8n用户身份/执行权限，不是通用服务密钥。
- 未复用其他Task的Header Auth凭据。
- 创建独立锁表GLOBAL_HANDOFF_LOCKS_V01并初始化唯一锁行。
- 创建独立CAS锁验证工作流。
- 主事件工作流更新为：校验→条件获取锁→必要时尝试回收过期租约→锁内查重→首次追加/重复忽略→由锁拥有者释放。
- Execution 117/118：并发锁竞争仅一项取得锁，另一项未进入持锁路径；锁最终释放。
- Execution 119/120：同event_id并发提交只登记一条记录，另一请求走重复事件分支；锁最终释放。
- 阶段记录05已写入GitHub main。

## 3. 认证状态

- Webhook配置为POST、n8nOAuth2、requireExecuteAccess=true、trustedSource=n8n-internal。
- 该配置属于有效节点模式，但真实外部HTTP身份认证及目标调用方令牌获取尚未测试。
- triggerInfo仍显示“No credentials required”；不能单凭此文字断定未认证，也不能单凭节点配置宣称认证通过。
- 现有4个Header Auth凭据属于已存在用途/其他集成；没有读取密钥、复用或修改。
- 真实HTTP无头、错误身份、有效身份三组测试未执行。
- 当前没有工具安全创建专用Header Auth密钥；如选择服务间Header Auth，需先在n8n界面建立本Task专用凭据，再绑定并实测。

## 4. 并发锁证据与边界

- 锁表ID：iVqo9O4h5rlTvo0t；初始lock_key=global-event-intake，lock_state=free。
- CAS测试工作流ID：hVnKqzWLXNQKlBLQ。
- 主工作流当前版本ID：18094a3d-a9bf-422c-b25a-e6ea48e7ffc6；active=false。
- Execution 117成功取得锁、等待并释放；Execution 118未取得锁。
- Execution 119完成首次事件登记；Execution 120走duplicate分支。
- event_id=GHO-TEST-20261112-LOCK-001最终精确匹配记录数=1。
- 锁表最终lock_state=free、owner_execution_id为空。
- 以上为同一n8n实例、单次并发测试的VERIFIED证据，不代表跨实例/区域/数据库故障下的完整保证。

## 5. 仍未解决的风险

1. 锁租约当前为2分钟；长执行超出租约可能产生风险，需评估续租或fencing token。
2. 节点失败可能使锁保留至租约到期；错误告警与故障恢复尚未完成。
3. event_id本身无数据库唯一约束，所有写入必须经过同一锁工作流，禁止绕过。
4. 真实HTTP身份认证未验收。
5. 人工审批状态机未实现。
6. GitHub/Mac正式归档工作流未实现。
7. 主工作流仍未发布。

## 6. 下一阶段优先级

1. 明确ChatGPT、Codex、Mac等调用方的身份来源与认证模型；完成真实HTTP三组认证测试。
2. 测试租约超时、锁回收、执行失败、并发压力；必要时加入租约续期/fencing token。
3. 建立pending→approved/rejected人工审批状态机，审批前禁止任何外部归档。
4. 建立GitHub先写后读、Mac镜像后回读、冲突保留差异副本的归档流程。
5. 所有安全验收通过后，另行请求用户确认是否发布Webhook。

## 7. 保护边界

- V1.0冻结规则不变。
- 主事件工作流与CAS测试工作流均不发布。
- 不复用其他Task凭据。
- 不删除GHO-TEST-INVALID-001历史错误记录或其他测试记录。
- 不修改其他Task工作流、表、凭据或Mac文件。
- 不修改Remote全局allowedDirectories。
- 不自动覆盖GitHub/Mac正式交接文件。

## 8. 新聊天接管指令

继续GLOBAL-HANDOFF-OPS-001（全领域专家）。读取R06、阶段记录05、PROJECT_REGISTRY、GLOBAL_STANDARDS及R05/阶段记录04。核验n8n主工作流ZpjCnYQYggXOwTAb、CAS测试工作流hVnKqzWLXNQKlBLQ、事件表ZW4Nvuf2Ow1f06hp和锁表iVqo9O4h5rlTvo0t。两工作流均未发布。先解决真实调用方认证，再强化租约与故障恢复，然后建设人工审批及GitHub/Mac归档。不得复用其他Task凭据，不得删除历史测试痕迹，不得发布工作流。
