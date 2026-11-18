# GLOBAL-HANDOFF-OPS-001｜阶段记录16：独立 n8n Cloud 实例前置核验

- 日期：2026-11-18
- Task ID：GLOBAL-HANDOFF-OPS-001
- 所属Project：全领域专家
- 本阶段性质：只读核验；未创建实例、未付费、未升级、未修改现有n8n。

## 1. 当前实例现场

VERIFIED / OBSERVED_ONCE：
- 当前 n8n Cloud 地址为现有个人实例 jitaji.app.n8n.cloud。
- 当前工作区页面显示 Personal 项目；现有GLOBAL-HANDOFF工作流位于该Personal项目下。
- 当前实例没有在工作流首页正文中显示“新增独立Cloud实例”的入口。
- 现有实例继续保持不变。

## 2. n8n 官方资料核验

VERIFIED via official n8n sources：
- 当前Cloud Starter：20€/月（年付价格），2,500次/月执行，1个shared project。
- 当前Cloud Pro：50€/月（年付价格），10,000次/月执行，3个shared projects。
- 当前Cloud Enterprise：Contact Sales；提供Unlimited shared projects及更高级治理能力。
- 官方当前“如何创建新的Cloud实例”说明：如果需要创建新的Cloud instance，应从n8n.io进入Get Started注册，并使用与当前实例不同的邮箱地址；新实例使用独立的实例名/子域名。
- 因此，当前个人Cloud账号并不存在“在现有Starter/Pro账号内直接再开一个普通独立Cloud实例”的已验证路径。
- Enterprise页面中的“2 instances (dev, prod)”属于Enterprise的环境/实例能力，不应直接等同于普通Starter/Pro可以自由新增第二个独立Cloud账号。

## 3. 对本Task的实际影响

当前推荐的“独立n8n实例”方案仍成立，但需要修正为：

**独立 n8n Cloud 账户/实例**

而不是假定“在当前账号下新增第二个普通Cloud实例”。

最小落地条件：
1. 需要一个与当前n8n实例不同的邮箱地址；
2. 新建独立Cloud实例；
3. 选择合适的Cloud计划或先使用无需信用卡的试用；
4. 只在新实例建立GLOBAL-HANDOFF-OPS-001资源；
5. 再建立独立OAuth client和Task专属MCP；
6. 不迁移当前个人实例其他工作流。

官方资料显示Starter/Pro试用无需信用卡；当前正式Starter/Pro年付展示价格分别为20€/月、50€/月。正式购买/升级未执行。

## 4. 当前阻塞

BLOCKED / UNVERIFIED：
- 用户是否有可用于新n8n Cloud实例的第二邮箱。
- 新实例最终采用Starter还是Pro尚未决定。
- 当前账号是否已有其他未显示的订阅优惠/试用状态。
- 新实例创建后的具体子域名可用性。

## 5. 安全状态

- 现有个人n8n：不修改。
- Codex探针Mw6cEY362TkIzylH：active=false；activeVersionId=null。
- 未注册DCR。
- 未进行OAuth登录。
- 未获取Token。
- 未发布主事件Webhook/CAS。
- 未产生付费。

## 6. 下一执行条件

下一步不是继续猜测当前账户的隐藏“新增实例”按钮。

进入创建阶段前，需要具备：
- 一个不同于当前实例的邮箱；
- 用户明确授权创建新Cloud实例/开始试用（创建行为本身可能涉及新账户注册；付费之前必须再次确认具体价格）。

在具备条件后，创建独立实例；然后从零建立专属MCP探针，再做DCR/PKCE/OAuth端到端验证。
