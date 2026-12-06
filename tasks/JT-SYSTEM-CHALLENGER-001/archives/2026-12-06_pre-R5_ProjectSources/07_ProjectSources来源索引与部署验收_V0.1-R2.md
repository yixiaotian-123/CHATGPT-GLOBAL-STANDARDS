# 挑战者系统Project Sources来源索引与部署验收 V0.1-R2

- Task ID：JT-SYSTEM-CHALLENGER-001
- 版本：V0.1-R2
- 状态：PROPOSED / NOT_DEPLOYED
- 目标Project：《匠心Talk｜AI内容生产系统·挑战者版》
- 关系：保留V0.1与R1；本版补入采访执行补充和历史Bot迁移矩阵。

## 一、部署原则

1. 挑战者系统必须放入独立ChatGPT Project，不能把B系统规则混入A系统当前Project Instructions。
2. Project Instructions负责系统行为与路由；Project Sources负责提供可追溯的专业方法和原始来源。
3. 嘉宾原始资料、采访音视频、个人信息、未公开商业信息和专属交接，不放入全Project共享Sources；按对应嘉宾Task受控提供。
4. 原始专业文件保留原版本和状态；不能用AI整理摘要替代重要原始来源。
5. 所有来源注明Task ID、版本、状态、用途和禁止推导事项。

## 二、Project Instructions

建议新建独立Project：
《匠心Talk｜AI内容生产系统·挑战者版》。

使用文件：
- 06_ProjectInstructions_挑战者独立项目_V0.1.md

将文件正文复制到新Project Instructions。当前助手没有可验证的Project设置写入/回读工具；必须由用户在界面保存并检查。

## 三、Project Sources建议清单

### P0｜系统运行核心（建议全部添加）
1. 00_系统架构与部署蓝图_V0.2.md
2. 01_挑战者系统主控Skill_V0.2.md
3. 02_六大专业模块执行规范_V0.2.md
4. 03_统一数据合同与质量门禁_V0.2.md
5. 04_三类内容产品方法模块_V0.2-R1.md
6. 05_系统运行手册与标准模板_V0.1-R1.md
7. 08_系统建设验收清单_V0.1.md
8. 09_视觉导演与AI去AI感执行规程_V0.1.md
9. 10_采访策划与现场采集执行补充_V0.1.md
10. 11_历史Bot专业规范向GPT模块迁移矩阵_V0.1.md
11. 本文件（来源索引和部署验收）

### P1｜专业原始知识来源
1. JT_Master_Config_V0_1_1.md（完整整合文档，含五份核心历史规范全文；仅作为历史知识资产，不代表旧Bot运行）。
2. 匠心Talk人物故事策划与编剧方法_V0.1.2.md（READY_FOR_HANDOFF，不等于正式冻结）。
3. JT-METHOD-INTERVIEW-001_V0.2.md（PROPOSED）。
4. 匠心Talk三类内容产品定义与GPT专业制作方法_整合审查_V0.1.md（PROPOSED）。
5. 个人高端名片片创作方法_V1.0_完整审阅稿.md（READY_FOR_REVIEW / NOT_FROZEN；用户确认的2–3分钟时长规则可用）。
6. 程前朋友圈_原视频与创作方法补充研究_V1.2.md或已归档原文文本提取件（PROPOSED研究）。
7. 匠心Talk人物内容结构方法候选_V0.1（PROPOSED）。
8. 匠心Talk_Bot持续学习闭环SOP_V1.0_试行.md（PILOT_READY，不代表自动学习）。

### P2｜项目流程候选
1. 01_匠心Talk_栏目专业方法与嘉宾制作流程_V0.1_待审.md（PROPOSED，流程整理参考）。
2. 02_匠心Talk_项目Sources来源索引与部署验收_V0.1.md（PROPOSED，原Project的候选来源部署说明，不是挑战者已部署证据）。

### 不加入共享Sources
- JT-GUEST-ZCY-001、JT-GUEST-WXM-001、JT-GUEST-LX-001等嘉宾个人资料、采访音视频和专属交接；
- 未获授权的第三方资料、隐私、客户商业秘密；
- 历史AI生成的故事卡、脚本、路线图作为跨嘉宾通用方法；
- 密钥、Token、Cookie或任何凭证。

## 四、来源冲突处理

- 当前用户明确指令和已批准Project规则优先。
- 原始专业方法的原版本和状态优先于AI摘要。
- 候选方法只能按PROPOSED引用。
- 《野马》、程前及任何嘉宾案例中的具体人物事实和桥段不得迁移。
- 如Sources中同一方法存在多个版本，先读来源索引和最新Task状态，不以文件时间或文件名猜最终版本。
- 对个人高端名片片：两份旧原件的时长差异保留为历史记录；当前采用用户2026-12-01确认的2–3分钟弹性时长标准。

## 五、部署验收步骤

### A. 文件添加验收
- [ ] 新Project已创建；
- [ ] Project Instructions已保存；
- [ ] P0系统文件实际出现在Project Sources列表；
- [ ] P1专业原始来源按实际可用版本添加；
- [ ] P2候选来源有清楚状态标签；
- [ ] 嘉宾个人资料没有误入共享Sources。

### B. 新对话读取验收
在挑战者Project新建对话，要求GPT：
1. 说明十阶段流程；
2. 说明六个模块职责及适用阶段；
3. 区分产品A/B/C和采访问题层A/B/C；
4. 说明人物故事方法的【可迁移】【条件】【专属】；
5. 说明员工总控V0.7的workflow_status、approval_status、quality_verdict三者不能互推；
6. 说明READY_FOR_HANDOFF和READY_FOR_EDIT的区别及七字段；
7. 说明三类产品差异和个人名片片时长；
8. 明确哪些来源仍是PROPOSED/READY_FOR_REVIEW/PILOT_READY；
9. 说明R/E/G/D与AI去AI感五项成片检查；
10. 说明问题层A/B/C、P0–P3、三条采访线和匠心时刻五维。

核对回答是否引用正确文件名、版本和状态；不得把未部署文件说成已部署。

### C. 运行规则验收
- [ ] 输入只有逐字稿时，系统能标记TEXT_ONLY；
- [ ] 用户未批准故事方向时，系统不擅自写完整脚本；
- [ ] 三类产品分别建立Brief；
- [ ] 发现素材/事实/授权缺口时可局部阻断；
- [ ] 不会把GPT多视角检查说成多模型验证；
- [ ] 不会把旧Bot规范说成已安装Skill；
- [ ] 不会把G生成画面当作真实身份/客户/产品/成果证据。

### D. 状态记录
只有用户完成Sources列表核对和新对话读取测试后，才能把Project Sources部署标记为VERIFIED。仅复制文件、GitHub已同步或文件名存在均不够。

## 六、当前部署状态

- GitHub系统文件：写入及回读可核验后标记为GitHub文件VERIFIED（以Blob SHA为证）。
- Project Instructions：未由本助手直接写入或回读。
- Project Sources：未由本助手直接添加或回读。
- 新Project新对话运行验收：未执行。
- 系统真实内容生产能力：未通过真实项目测试。
