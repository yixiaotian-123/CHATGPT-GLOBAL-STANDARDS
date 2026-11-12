# GLOBAL-HANDOFF-OPS-001｜阶段记录05：V1.5认证复核与CAS并发锁验证

- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属Project：全领域专家
- 任务：全局交接中枢运行能力审计与闭环完善
- 日期：2026-11-12
- 阶段：V1.5 / Authentication Review + Compare-and-Set Lock
- GitHub：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（main）
- n8n Project ID：`53MDS163k59LUR9V`

## 1. 接管与现场核验

- 读取GLOBAL_STANDARDS.md、PROJECT_REGISTRY.md、R05、阶段记录04和R04。
- 读取n8n偏好：无已保存的instance/user/project偏好。
- 确认当前n8n个人项目及GLOBAL-HANDOFF独立目录。
- 读取事件接收工作流当前版本、历史版本、连接图、节点参数和事件Data Table记录。
- Mac Remote设备在线；allowedDirectories仍为空数组，本阶段未修改配置。
- 没有修改其他Task工作流、表、凭据。

## 2. 认证复核结论

### 已确认事实
- n8n Webhook V2.2节点类型定义支持authentication取值：basicAuth、headerAuth、jwtAuth、n8nOAuth2、none。
- n8nOAuth2模式的requireExecuteAccess和trustedSource参数属于该模式的有效参数。
- 当前事件接收Webhook参数为POST、authentication=n8nOAuth2、requireExecuteAccess=true、trustedSource=n8n-internal。
- n8n工作流详情生成的triggerInfo显示“No credentials required”；这与节点类型定义本身不能单独证明Webhook没有认证。n8nOAuth2属于n8n用户身份/执行权限路径，不等同于服务器间共享密钥。
- 当前n8n项目可见4个Header Auth凭据，其中JT Dispatch Webhook Auth V01及其他凭据归属于既有集成工作流/其他用途；未复用、未读取密钥、未修改它们。
- 当前n8n连接器工具没有可用的凭据创建/设置密钥工具；本阶段不能安全地创建新的独立Header Auth凭据。

### 未验证
- 真实外部HTTP请求是否能以目标调用方身份通过n8nOAuth2认证。
- ChatGPT/Codex/Mac调用方是否能获得并安全管理适当的Bearer身份凭据。
- 未通过真实HTTP请求测试无身份、错误身份、有效身份三组响应。

### 结论
n8nOAuth2不是无效配置，但当前不能宣称外部调用认证已验收。保持现有工作流未发布，不把其他Task的Header Auth密钥借用给本Task。下一步需确定目标调用方的身份来源，或由用户在n8n界面创建专属Header Auth凭据后再绑定与验收。

## 3. CAS锁资源

### 新建锁表
- 名称：`GLOBAL_HANDOFF_LOCKS_V01`
- Data Table ID：`iVqo9O4h5rlTvo0t`
- 字段：lock_key、lock_state、owner_execution_id、lease_expires_at、updated_at。
- 初始记录：lock_key=`global-event-intake`，lock_state=`free`。
- 创建后回读确认一条锁记录。

### CAS锁测试工作流
- 名称：`GLOBAL-HANDOFF-OPS-001｜全局事件锁并发验证 V0.1`
- Workflow ID：`hVnKqzWLXNQKlBLQ`
- 位置：GLOBAL-HANDOFF-OPS-001独立n8n目录
- 4节点：Manual Trigger → Data Table条件UPDATE(lock_state=free) → Wait 5秒 → owner-only release。
- 未发布。
- 用途：验证条件UPDATE在同一锁行上的并发竞争行为。

## 4. 并发测试证据

### CAS竞争测试
- Execution 117：获取锁成功，进入Wait 5秒，再由锁拥有者释放。
- Execution 118：同时启动，条件UPDATE未取得行，执行停在获取锁节点；未进入持锁等待和释放路径。
- 两个执行均success；最终锁记录回读为free，owner_execution_id为空。
- 结论：单行条件UPDATE在本次同一n8n实例并发测试中表现为竞争锁；仅一个执行取得该锁。状态：VERIFIED（本次测试范围）。

### 同一事件并发提交
- 事件ID：`GHO-TEST-20261112-LOCK-001`
- Execution 119：首次登记，最终到达“返回已接收”。
- Execution 120：识别为已登记，最终到达“返回重复事件（不覆盖原记录）”。
- 事件Data Table按event_id精确过滤回读：count=1。
- 全局锁表回读：lock_state=free、owner_execution_id为空。
- 结论：同一n8n实例并发提交同一event_id时，当前锁保护流程只登记一条记录，重复请求被抑制。状态：VERIFIED（本次测试范围）。

## 5. 事件接收工作流更新

- Workflow ID：`ZpjCnYQYggXOwTAb`
- 当前草案版本ID：`18094a3d-a9bf-422c-b25a-e6ea48e7ffc6`
- 工作流显示名称仍为V0.1，但版本历史新增V0.2。
- 当前active=false，activeVersionId=null，未发布。
- 新流程：字段校验 → 获取空闲锁 → 若获取失败则尝试回收已过期锁 → 若仍失败返回423 busy → 锁内查询event_id → 重复时释放锁并返回duplicate → 新事件插入 → 释放锁 → 返回202。
- 租约为2分钟；锁释放必须匹配owner_execution_id，避免非拥有者释放。
- 过期租约回收使用条件UPDATE(lock_state=busy AND lease_expires_at<now)。
- 通过节点配置回读确认alwaysOutputData设置在无更新/无查询结果时保留分支判断路径。

## 6. 限制与剩余风险

1. 当前CAS锁测试和事件并发测试均在同一n8n实例上完成，不代表跨区域/多实例/数据库故障下已完整验收。
2. 两分钟租约回收存在长时间执行超出租约时的风险；未来应采用租约续期或更严谨的 fencing token。当前事件流程很短，但不能把两分钟租约视为永久正确。
3. Data Table没有event_id唯一约束；幂等性依赖所有写入方都经过这把全局锁。禁止绕过工作流直接写事件表。
4. 节点失败时锁可能保留至租约过期；租约回收可缓解，但错误路径告警、续租与故障恢复尚未完整测试。
5. 真实Webhook HTTP认证未验收；工作流不得发布。
6. 人工审批状态机未实现。
7. GitHub/Mac正式归档工作流未实现。
8. n8n当前工作流名称尚未同步改为V0.2；版本历史是V0.2。

## 7. 保护边界

- V1.0冻结规则不变。
- 不发布主Webhook或CAS测试工作流。
- 不复用JT-N8N-INTEGRATION-001或其他Task的Header Auth凭据。
- 不删除GHO-TEST-INVALID-001历史错误记录或其他测试事件。
- 不修改其他Task的工作流、Data Table、凭据或Mac文件。
- 不修改Remote全局allowedDirectories。
- 不自动写GitHub/Mac生产交接文件。

## 8. 下一阶段优先级

1. 认证：明确真实调用方（ChatGPT/n8n内部、Codex、Mac Remote分别评估），选定身份方式；若使用Header Auth，在n8n UI建立专用凭据，完成无头/错误头/有效头真实HTTP测试。
2. 幂等强化：评估锁租约续期、fencing token、超时和异常分支释放；测试并发、超时、节点失败、锁过期回收。
3. 人工审批：实现pending → approved/rejected，审核人、时间、说明和版本指纹；审批前禁止外部归档。
4. GitHub/Mac归档：GitHub先写后读；Mac镜像后回读；冲突保留差异副本；审批前不得覆盖。
5. 通过安全验收后再单独请求用户确认发布。

## 9. 新聊天接管指令

继续GLOBAL-HANDOFF-OPS-001（全领域专家）。先读取R06、阶段记录05、PROJECT_REGISTRY、GLOBAL_STANDARDS及R05/阶段记录04。核验n8n主工作流`ZpjCnYQYggXOwTAb`、CAS测试工作流`hVnKqzWLXNQKlBLQ`、事件表`ZW4Nvuf2Ow1f06hp`和锁表`iVqo9O4h5rlTvo0t`。两个工作流均未发布。当前同实例CAS竞争与同event_id并发单记录已通过测试，但外部HTTP认证未验收。不得复用其他Task凭据。下一步先解决真实调用方认证，再强化租约/故障恢复，然后建设人工审批及双端归档。
