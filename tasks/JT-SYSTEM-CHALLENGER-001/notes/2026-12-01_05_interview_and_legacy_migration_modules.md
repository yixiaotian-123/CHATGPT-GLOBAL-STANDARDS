# JT-SYSTEM-CHALLENGER-001｜2026-12-01｜采访执行与历史规范迁移补齐

- Task ID：JT-SYSTEM-CHALLENGER-001
- 状态：INTERVIEW_MODULE_DETAIL_ADDED / LEGACY_CROSSWALK_ADDED / PRIVATE_READBACK_VERIFIED / NOT_DEPLOYED / AB_TEST_NOT_RUN

## 1. 为什么补充

对照原始采访方法V0.2和JT_Master_Config V0.1.1后，发现仅在六大模块中概括采访职责，尚不足以确保GPT按原方法的具体层级和现场要求执行。因此新增两个专项文件，补足采访方法和旧Bot规范的迁移证据。

## 2. 新增文件

PRIVATE仓库：yixiaotian-123/jiangxintalk-grok-knowledge
分支：feat/jt-system-challenger-001-bootstrap-2026-12-01
当前HEAD：5b604ce347e718a2171eff0cb242270e220f45e4

- 10_采访策划与现场采集执行补充_V0.1.md
  - Blob：3cec585fd4e6aaf6e1f3075cec7e264af94f2cdd
  - 继承破冰、初始/最终匠心宣言、匠心时刻五维、问题层A/B/C、P0–P3、三条采访线、追问阶梯、策划版/现场手卡字段、现场视听采集、事实风险、拍后复盘和采访大纲验收。
  - 明确A/B/C采访问题层与A/B/C产品轨道不是一回事。
  - 保留采访方法V0.2的PROPOSED状态。

- 11_历史Bot专业规范向GPT模块迁移矩阵_V0.1.md
  - Blob：7eae54aa0b40d21dec05c775e61d38f491d79935
  - 将员工总控V0.7、共享Skill V0.9、素材筛选师V1.0、叙事架构师V1.0、跨部门交接V0.9的实际职责映射到GPT总控和M1–M6。
  - 保留原文档版本与冻结状态，不调用旧Bot。

- 07_ProjectSources来源索引与部署验收_V0.1-R2.md
  - Blob：6e66942ed980bfb42b0b210542f6561174eb136e
  - 将上述采访执行补充和迁移矩阵纳入P0系统Sources，并扩充新Project读取验收问题。

## 3. 索引更新

PRIVATE根README Blob：49bde36e2bb4900a4cf32a86b428a497d409d8e2
PRIVATE资料地图Blob：e8ff9edc052dc533492f0db6130b4fde112b4420
PRIVATE Task README Blob：dfaa1df1f23fd9aad7223961979a329e3e7d1d11

均通过精确路径回读。PRIVATE分支HEAD：5b604ce347e718a2171eff0cb242270e220f45e4。

## 4. 测试顺序

当前没有选择嘉宾测试样本，也没有冻结测试包。用户明确要求先搭系统再测试。后续必须先完成独立Project创建、Project Instructions保存、Project Sources添加与回读，以及建设验收；之后才讨论测试样本和A/B实战。
