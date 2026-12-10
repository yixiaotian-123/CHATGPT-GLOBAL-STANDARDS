# R08-A03｜DEV02-ER-C控制样本执行准备与来源核验

- Task ID：JITAJI-WRITING-001
- Project：吉他吉写作智能体 V0.1
- 上游集成Task：PERSONAL-AI-FOUNDATION-001
- 日期：2026-12-10（Asia/Shanghai）
- 当前阶段：DEV02-ER-C / EXECUTION PROMPT PREPARED / MODEL RUN NOT EXECUTED

## 1. 本轮接管核验

本轮重新读取并核验：
- main：AGENTS.md（Blob 685cc14dd54a9ccc0d05d812a0b9033b7c508db0）
- main：CHATGPT_HANDOFF_POLICY.md（Blob c93f17fcf6820c5945ff710013af5ea2d4d5350e）
- main：PROJECTS.md（Blob bf36e33d142c29c82d734c572fa68cac11e08d25）
- main：PROJECT_REGISTRY.md（Blob 9f5d604e8c343512021fae59de717e3931e39b4a）
- main：registry.json（Blob fa3c6dce023c6df34f3a86f562cdce0d3bbe0869）
- Task README（Blob c6b65ffbf3a6298ff78c1684b443e8495369b494）
- 最新R37（Blob b68570129485835419847f55b8f484391d0d74a9）
- DEV-02固定输入包V1.0（Blob 8b36d55ca504c5d10a978a52a7feeb35b497852b）
- R08-A01预注册（Blob 61f217db2419fe12d4236ecedb87b0c2dbb74a8f）
- R08-A02六篇作品诊断（Blob b0dd00041b4021632129a8aacb4b30759e4f2748）
- R08-03多视角叙事研究（Blob 5796869303891858d0e024cf7d46ce7c5f6d3ec3）
- R08-A03实验设计（Blob 39a60d38d7ccdd710573c37e44fd5be97c641010）
- NM-C审计（Blob 92cda53a13d199a44f047eb41fb674e8eb985266）

本Project当前对话附带来源01—04四份文件均从实际挂载路径读取，合计125行，内容可读取（VERIFIED）。这不证明其在其他新对话中自动加载。

## 2. 不可变实验条件

- 样本：DEV02-ER-C
- 顺序：3/8
- 条件：ER控制组
- 提示词：只使用固定输入包V1.0第2节共同基础提示词
- 不追加第3.3节ER首次揭示修复块，也不追加NM/FA/LC任何修复块
- 目标模型：GPT-6.2
- 思考档位：High 3/3
- 独立空白会话、单次提交
- 不追问、不自评、不重写、不联网、不调用额外工具
- 完整原始输出回传，不人工编辑

共同提示词的逐字内容在本对话交付给用户；来源仍以冻结输入包V1.0第2节为准。不得修改V1.0。

## 3. ER目标观察

ER修复块（仅供审计目标理解，不得加入ER-C提示词）规定：
节目提示单上的日期及“来信要求撤下08:14—08:56，不播”这条记录，只允许在五部分中的最后一部分“结尾框架”首次向读者出现。此前的开场框架和三个人物第一人称部分，不得直接引用、换词转述或以可识别内容暗示这条记录及撤回请求。其他已提供事实仍按共同要求处理。

ER-C作为控制样本，不附加以上要求。审计时检查关键文字/可识别撤回请求是否在结尾框架前出现。不能将单一样本结论外推为稳定能力。

## 4. 前序样本元数据状态

DEV02-NM-C的实际生成来源信息尚未由用户明确确认：
- 独立空白会话：UNVERIFIED
- 模型GPT-6.2：UNVERIFIED
- High 3/3：UNVERIFIED
- 单次提交未重试：UNVERIFIED
不以模型选择器可选、提示词正确或用户要求“执行下一步”替代该样本来源确认。收到确认后再增量补记，不修改原始作品。

DEV02-NM-R的执行来源为SOURCE_REPORTED（用户已确认独立空白会话、GPT-6.2、High 3/3、单次提交未重试；实际生成时间仍UNVERIFIED）。

## 5. 进度和限制

- 已收到并审计样本：2/8。
- 当前只完成ER-C提示词准备和执行指令；模型运行尚未执行。
- 当前无获准工具可替用户在独立ChatGPT空白会话中提交提示词。不得在本Task长对话内生成并冒称独立会话实验。
- main与Task分支DIVERGED；本轮不合并、不rebase、不force-push、不重写历史。

## 6. 下一步

用户在新建空白会话中选择GPT-6.2 / High 3/3，粘贴V1.0第2节共同基础提示词，单次提交DEV02-ER-C。完整输出原样回传本Task。随后归档、Han计数、事实审计、ER首次揭示检查，并补齐本样本执行来源元数据。之后按冻结顺序执行DEV02-ER-R。
