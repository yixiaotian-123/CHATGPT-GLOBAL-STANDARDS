# GLOBAL-HANDOFF-OPS-001｜交接快照 R15

- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属ChatGPT Project：全领域专家
- 任务名称：全局交接中枢运行能力审计与闭环完善
- 日期：2026-11-18
- 权威仓库：yixiaotian-123/CHATGPT-GLOBAL-STANDARDS（main）
- 前序快照：R14
- 最新阶段记录：STAGE_RECORD_GLOBAL-HANDOFF-OPS-001_2026-11-18_14_BILLING_AND_PLAN_READONLY_CHECK.md
- n8n Project：53MDS163k59LUR9V（个人项目）
- Task Folder：wYZdXjbmC4w2Iomg
- Codex Desktop探针：Mw6cEY362TkIzylH
- 探针版本：770a4576-eaec-4140-9e3f-eca0323e4f74
- 探针状态：active=false；activeVersionId=null

## 当前最终目标

建立一个可长期使用、可审计、Task隔离的全局交接中枢：Codex Desktop作为首个外部MCP调用方，通过Task专属只读MCP和独立OAuth身份安全访问GLOBAL-HANDOFF-OPS-001；后续再分别接入Mac调用方和写入型事件接口。

## 当前真实状态

VERIFIED：
- GitHub治理仓库可读写并已持续回读。
- n8n Codex Desktop专属只读探针已建立。
- Production protected-resource metadata与workflow-specific endpoint完全一致。
- n8n OAuth authorization metadata公布Authorization Code、Refresh Token、DCR、PKCE S256及issuer response iss支持。
- Users/roles/project现场只读检查完成。
- 当前n8n可访问项目：1个personal project；Team Projects数量0；teamProjectsEnabled=true。
- 角色页面明确提示Custom Roles需Enterprise。
- Billing直接URL检查返回404；Personal Profile可访问但未提供足够套餐证据。
- GitHub R14、阶段13及本R15、阶段14将分别保留，不覆盖历史。

UNVERIFIED：
- 当前精确Cloud订阅套餐。
- 普通非管理员邀请能力。
- Task级Project/Workflow execute最小权限是否可实现。
- OAuth resource参数透传、token aud、scope、iss/exp逐请求验证。
- DCR/PKCE与Codex Desktop端到端兼容。
- Codex Desktop工具发现和实际只读调用。

## 当前安全决策

权限决策门仍未通过。

禁止：
- 用Owner/Admin作为Codex长期身份；
- 通过实例级MCP向Codex开放全局工作流；
- 未经授权注册DCR；
- 未经授权OAuth登录或获取Token；
- 发布主事件Webhook或CAS工作流。

探针继续保持停用。

## 下一阶段

不再反复猜测Billing URL。下一阶段只做架构决策评估：
1. 评估当前n8n账户是否值得继续作为OAuth Resource Server；
2. 如果无法形成Task级最小权限身份，比较独立n8n实例与独立OAuth代理；
3. 选择方案后再取得相应明确授权进入真实DCR/OAuth测试。

## 新聊天接管指令

继续GLOBAL-HANDOFF-OPS-001。先读取GLOBAL_STANDARDS.md、PROJECT_REGISTRY.md、README.md、CHANGELOG.md、R15及阶段记录14。当前探针Mw6cEY362TkIzylH保持active=false、activeVersionId=null。当前n8n仅有个人项目、无Team Project；Custom Roles页面提示Enterprise；Billing直接URL返回404，精确套餐仍UNVERIFIED。不要重复寻找Billing URL。下一阶段直接做“当前n8n继续使用 vs 独立n8n实例 vs 独立OAuth代理”的安全与成本架构评估；在方案确定和用户明确授权前，不注册DCR、不OAuth登录、不获取Token、不发布探针。
