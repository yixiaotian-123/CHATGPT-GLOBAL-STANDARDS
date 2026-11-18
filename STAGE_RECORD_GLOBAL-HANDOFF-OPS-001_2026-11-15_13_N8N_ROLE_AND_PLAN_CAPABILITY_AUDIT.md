# GLOBAL-HANDOFF-OPS-001｜阶段记录13：n8n用户、角色与套餐能力审计

- 日期：2026-11-15
- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属Project：全领域专家
- 前序快照：GLOBAL_HANDOFF_GLOBAL-HANDOFF-OPS-001_2026-11-15_R13.md
- 本阶段性质：只读检查；未邀请用户、未创建项目、未调整角色或套餐、未执行OAuth。

## 1. 现场检查

### 用户管理页面（VERIFIED）
通过授权Mac Chrome登录态读取 https://jitaji.app.n8n.cloud/settings/users：
- 用户表仅列出当前所有者账户。
- 实例角色显示“所有者”，项目列显示“所有项目”。
- 页面显示“升级即可解锁创建更多管理员用户的功能”。
- 页面有邀请入口，但未打开邀请流程，也未提交邀请。

这只能证明当前页面显示内容，不能断言普通成员邀请不可用，也不能确认当前套餐名称。

### 角色管理页面（VERIFIED）
读取 https://jitaji.app.n8n.cloud/settings/roles：
- 页面有“实例角色”和“项目角色”分类。
- 页面明确提示自定义角色需升级到Enterprise。
- 页面说明自定义角色可配置工作流、凭据、项目资源和实例设置的细粒度权限。
- 未创建或修改角色。

### 项目清单（VERIFIED）
通过n8n连接器读取全部项目及Team项目：
- 当前可访问项目共1个：吉他吉个人项目，ID 53MDS163k59LUR9V，type=personal。
- Team项目数量为0。
- teamProjectsEnabled=true。

Team Projects功能标志为true，不代表已经创建或分配Team Project。

### 套餐状态（UNVERIFIED）
本轮未取得Cloud Console账单页中的当前套餐名称、计费周期和续费状态。不能根据升级提示推断精确套餐。

外部官方资料仅作能力对照，不代表当前账户订阅：
- https://n8n.io/pricing/
- https://support.n8n.io/article/n-8-n-cloud-subscription-features-per-tier
官方定价资料显示Custom roles属于Enterprise能力；Starter、Pro、Enterprise在共享项目及项目/实例角色能力上存在差异。

## 2. 对Codex OAuth设计的影响

- 不能把workflow-specific resource URL单独当成Task级权限隔离证明。
- 不能把owner账户作为Codex长期身份。
- 当前没有证据证明能建立“非管理员、仅属于GLOBAL-HANDOFF-OPS-001专属项目、仅可执行只读探针”的专用身份。
- 不为推进OAuth而直接邀请用户、变更项目归属或降低权限检查。

## 3. 阶段结论

权限设计决策门未通过。暂停DCR、OAuth登录和Token获取。

本阶段没有：
- 邀请或创建n8n用户；
- 新建Team Project或移动工作流；
- 修改用户/项目角色；
- 升级套餐或发起付费；
- DCR注册、OAuth授权或Token交换；
- 发布MCP探针。

探针Workflow Mw6cEY362TkIzylH继续保持active=false、activeVersionId=null。

## 4. 下一阶段优先级

1. 只读核对Cloud Console账单页的当前套餐、续费状态和团队协作权限。
2. 只读检查邀请对话框中的可用成员角色和项目分配选项，不提交邀请。
3. 若允许邀请非管理员成员，继续核实其最小项目权限与执行权限；任何新增用户或权限变更均须另获明确批准。
4. 若当前实例无法实现可靠隔离，比较独立n8n实例或独立OAuth代理。
5. 只有另获明确授权后，才执行DCR注册、OAuth登录或Token获取。

## 5. 保护与未执行事项

- 未更改任何n8n用户、角色、项目、工作流、凭据、Data Table或套餐。
- 未发布任何工作流。
- 未注册OAuth客户端、未登录OAuth、未获取Token、未连接Codex Desktop MCP。
- 未触碰主事件Webhook ZpjCnYQYggXOwTAb和CAS工作流hVnKqzWLXNQKlBLQ。
- 未修改其他Task资源。
